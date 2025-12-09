from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.conf import settings
import json

from .models import Route, Note, UserPreference
from .forms import RouteForm, NoteForm
from .services.weather import get_weather, get_weather_advice
from .services.routing import calculate_route, get_route_suggestions
from .services.quotes import get_daily_quote, get_travel_tip

# Create your views here.

def index(request):
    # Get or create user preferences
    preferences, _ = UserPreference.objects.get_or_create(id=1)
    
    # Get weather for default location (Nairobi)
    weather_data = get_weather(settings.DEFAULT_LATITUDE, settings.DEFAULT_LONGITUDE)
    
    # Get daily quote
    quote = get_daily_quote()
    
    # Get travel tip
    tip = get_travel_tip()
    
    # Get routes (if any)
    routes = Route.objects.all().order_by('-created_at')[:5]
    
    # Get notes (if any)
    notes = Note.objects.filter(is_important=True).order_by('-updated_at')[:3]
    
    context = {
        'weather': weather_data,
        'quote': quote,
        'tip': tip,
        'routes': routes,
        'notes': notes,
        'preferences': preferences,
    }
    
    return render(request, 'dashboard/index.html', context)

def routes(request):
    routes = Route.objects.all().order_by('-created_at')
    return render(request, 'dashboard/routes.html', {'routes': routes})

def add_route(request):
    if request.method == 'POST':
        form = RouteForm(request.POST)
        if form.is_valid():
            route = form.save(commit=False)
            
            # Calculate route details
            start = form.cleaned_data['start_point']
            end = form.cleaned_data['end_point']
            
            # Get preferred transport mode
            preferences = UserPreference.objects.first()
            mode = preferences.preferred_transport if preferences else 'driving'
            
            # Calculate route
            result = calculate_route(start, end, mode)
            if result:
                distance_km, minutes, mode_used, start_coords, end_coords = result
                route.distance = distance_km
                route.estimated_time = f"{minutes} min"
                route.save()
                return redirect('dashboard:route_detail', route_id=route.id)
            else:
                # Save without calculations if geocoding fails
                route.save()
                return redirect('dashboard:route_detail', route_id=route.id)
    else:
        form = RouteForm()
    
    return render(request, 'dashboard/route_form.html', {'form': form})

def route_detail(request, route_id):
    route = get_object_or_404(Route, id=route_id)
    
    # Get weather for the start location
    weather = None
    start_coords = geocode_address(route.start_point)
    if start_coords:
        weather = get_weather(start_coords[0], start_coords[1])
    
    # Get route suggestions
    suggestions = []
    if weather and route.distance:
        suggestions = get_route_suggestions(weather['weather_condition'], route.distance)
    
    # Get notes for this route
    notes = route.notes.all().order_by('-updated_at')
    
    context = {
        'route': route,
        'weather': weather,
        'suggestions': suggestions,
        'notes': notes,
    }
    
    return render(request, 'dashboard/route_detail.html', context)

def toggle_favorite(request, route_id):
    if request.method == 'POST':
        route = get_object_or_404(Route, id=route_id)
        route.is_favorite = not route.is_favorite
        route.save()
        return JsonResponse({'status': 'success', 'is_favorite': route.is_favorite})
    return JsonResponse({'status': 'error'}, status=400)

def notes(request):
    notes = Note.objects.all().order_by('-updated_at')
    return render(request, 'dashboard/notes.html', {'notes': notes})

def add_note(request, route_id=None):
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        is_important = request.POST.get('is_important') == 'on'

        note = Note(
            title=title,
            content=content,
            is_important=is_important,
        )

        if route_id:
            route = get_object_or_404(Route, id=route_id)
            note.route = route

        note.save()

        if route_id:
            # use namespaced URL
            return redirect('dashboard:route_detail', route_id=route_id)
        return redirect('dashboard:notes')

    # GET (show empty form)
    form = NoteForm()
    context = {
        'form': form,
        'route_id': route_id,
    }
    return render(request, 'dashboard/note_form.html', context)

def edit_note(request, note_id):
    note = get_object_or_404(Note, id=note_id)
    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect('dashboard:notes')
    else:
        form = NoteForm(instance=note)
    
    return render(request, 'dashboard/note_form.html', {'form': form, 'editing': True})

def delete_note(request, note_id):
    note = get_object_or_404(Note, id=note_id)
    if request.method == 'POST':
        note.delete()
        return redirect('dashboard:notes')
    return render(request, 'dashboard/confirm_delete.html', {'item': note})

def update_route(request, route_id):
    route = get_object_or_404(Route, id=route_id)
    
    if request.method == 'POST':
        form = RouteForm(request.POST, instance=route)
        if form.is_valid():
            route = form.save(commit=False)
            
            # Get coordinates for start and end points
            start_coords = geocode_address(route.start_point)
            end_coords = geocode_address(route.end_point)
            
            if start_coords and end_coords:
                route.start_lat, route.start_lng = start_coords
                route.end_lat, route.end_lng = end_coords
                
                # Calculate route details
                route_data = calculate_route(
                    start_coords, 
                    end_coords,
                    mode=request.POST.get('travel_mode', 'driving')
                )
                
                if route_data:
                    route.distance = route_data['distance']
                    route.duration = route_data['duration']
                    route.route_coordinates = json.dumps(route_data['coordinates'])
                    
                    # Calculate fuel consumption and cost (simplified)
                    fuel_efficiency = 10  # km per liter
                    fuel_price = 150  # KES per liter
                    route.fuel_consumption = route.distance / fuel_efficiency
                    route.cost = route.fuel_consumption * fuel_price
                    
                    route.save()
                    return redirect('dashboard:route_detail', route_id=route.id)
    else:
        form = RouteForm(instance=route)
    
    return render(request, 'dashboard/route_form.html', {
        'form': form,
        'edit_mode': True,
        'route': route
    })

def delete_route(request, route_id):
    route = get_object_or_404(Route, id=route_id)
    if request.method == 'POST':
        route.delete()
        return redirect('dashboard:index')
    # If not a POST request, redirect to the route detail page
    return redirect('dashboard:route_detail', route_id=route_id)

def update_preferences(request):
    if request.method == 'POST':
        preferences, _ = UserPreference.objects.get_or_create(id=1)
        preferences.theme = request.POST.get('theme', 'light')
        preferences.preferred_transport = request.POST.get('preferred_transport', 'driving')
        preferences.save()
        return redirect('dashboard:index')
    return redirect('dashboard:index')

# API Views
@require_http_methods(['GET'])
def get_weather_data(request):
    lat = request.GET.get('lat')
    lng = request.GET.get('lng')
    
    if not lat or not lng:
        return JsonResponse({'error': 'Latitude and longitude are required'}, status=400)
    
    try:
        weather = get_weather(float(lat), float(lng))
        if weather:
            return JsonResponse(weather)
        return JsonResponse({'error': 'Could not fetch weather data'}, status=500)
    except ValueError:
        return JsonResponse({'error': 'Invalid coordinates'}, status=400)

@require_http_methods(['POST'])
def save_route(request):
    try:
        data = json.loads(request.body)
        route = Route(
            name=data.get('name', ''),
            start_point=data.get('start_point', ''),
            end_point=data.get('end_point', ''),
            distance=data.get('distance'),
            estimated_time=data.get('estimated_time')
        )
        route.save()
        return JsonResponse({'status': 'success', 'id': route.id})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)

# Helper function
def geocode_address(address):
    from geopy.geocoders import Nominatim
    geolocator = Nominatim(user_agent="smart_transport")
    try:
        location = geolocator.geocode(address)
        if location:
            return (location.latitude, location.longitude)
        return None
    except Exception as e:
        print(f"Geocoding error: {e}")
        return None