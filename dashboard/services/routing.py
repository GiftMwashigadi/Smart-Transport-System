import requests
from geopy.geocoders import Nominatim
from geopy.distance import geodesic

def geocode_address(address):
    """
    Convert address to coordinates using Nominatim
    """
    geolocator = Nominatim(user_agent="smart_transport")
    try:
        location = geolocator.geocode(address)
        if location:
            return (location.latitude, location.longitude)
        return None
    except Exception as e:
        print(f"Geocoding error: {e}")
        return None

def calculate_route(start_address, end_address, mode='driving'):
    """
    Calculate route between two addresses
    Returns distance in km and estimated time in minutes
    """
    # First, geocode the addresses
    start_coords = geocode_address(start_address)
    end_coords = geocode_address(end_address)
    
    if not start_coords or not end_coords:
        return None, None, None, None, None
    
    # Calculate straight-line distance (as fallback)
    distance_km = round(geodesic(start_coords, end_coords).kilometers, 2)
    
    # Estimate time based on mode (simplified)
    avg_speeds = {
        'driving': 50,  # km/h
        'walking': 5,   # km/h
        'bicycling': 15, # km/h
        'transit': 30    # km/h
    }
    
    speed = avg_speeds.get(mode, 30)  # Default to driving speed
    estimated_minutes = int(round((distance_km / speed) * 60))  # Convert hours to minutes
    
    # Add some buffer time
    estimated_minutes = int(estimated_minutes * 1.2)
    
    return distance_km, estimated_minutes, mode, start_coords, end_coords

def get_route_suggestions(weather_condition, distance_km):
    """
    Get travel suggestions based on weather and distance
    """
    suggestions = []
    
    if weather_condition in ['Thunderstorm', 'Heavy Rain']:
        suggestions.append({
            'suggestion': 'Consider taking public transport or driving',
            'icon': '🚗',
            'reason': 'Bad weather conditions'
        })
    elif weather_condition == 'Clear sky' and distance_km < 5:
        suggestions.append({
            'suggestion': 'Perfect weather for walking or biking!',
            'icon': '🚶',
            'reason': 'Great weather and short distance'
        })
    elif distance_km > 50:
        suggestions.append({
            'suggestion': 'Consider breaking up your journey',
            'icon': '⏸️',
            'reason': 'Long distance travel'
        })
    
    return suggestions