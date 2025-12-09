from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.index, name='index'),
    path('routes/', views.routes, name='routes'),
    path('route/add/', views.add_route, name='add_route'),
    path('route/<int:route_id>/', views.route_detail, name='route_detail'),
    path('route/<int:route_id>/edit/', views.update_route, name='route_update'),
    path('route/<int:route_id>/delete/', views.delete_route, name='route_delete'),
    path('route/<int:route_id>/toggle-favorite/', views.toggle_favorite, name='toggle_favorite'),
    
    path('notes/', views.notes, name='notes'),
    path('notes/add/', views.add_note, name='add_note'),
    path('notes/<int:note_id>/edit/', views.edit_note, name='edit_note'),
    path('notes/<int:note_id>/delete/', views.delete_note, name='delete_note'),
    path('route/<int:route_id>/add-note/', views.add_note, name='add_route_note'),
    
    path('preferences/', views.update_preferences, name='update_preferences'),
    
    # API Endpoints
    path('api/weather/', views.get_weather_data, name='api_weather'),
    path('api/routes/', views.save_route, name='api_save_route'),
]