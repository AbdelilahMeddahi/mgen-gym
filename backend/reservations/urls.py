"""
URL configuration for the reservations app.
"""
from django.urls import path
from . import views, authentication

urlpatterns = [
    # Authentication endpoints
    path('auth/register/', authentication.register_view, name='register'),
    path('profile/', views.user_profile_view, name='user-profile'),
    path('auth/login/', authentication.login_view, name='login'),
    path('auth/logout/', authentication.logout_view, name='logout'),
    path('auth/me/', authentication.me_view, name='me'),
    
    # Public endpoints
    path('machines/', views.MachineListView.as_view(), name='machine-list'),
    path('time-slots/', views.TimeSlotListView.as_view(), name='time-slot-list'),
    path('calendar/', views.calendar_view, name='calendar'),
    path('availability/', views.availability_view, name='availability'),
    
    # Authenticated endpoints
    path('reservations/', views.ReservationListCreateView.as_view(), name='reservation-list-create'),
    path('reservations/<int:pk>/', views.ReservationDetailView.as_view(), name='reservation-detail'),
    path('waitlist/', views.WaitlistListCreateView.as_view(), name='waitlist-list-create'),
    path('waitlist/<int:pk>/', views.WaitlistDetailView.as_view(), name='waitlist-detail'),
]