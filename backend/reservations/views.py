"""
Views for the reservations API.
"""
from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from django.db.models import Q
from django.utils import timezone
from datetime import date, timedelta
from .models import Machine, TimeSlot, Reservation, Waitlist
from .serializers import (
    MachineSerializer, TimeSlotSerializer, ReservationSerializer,
    WaitlistSerializer, CalendarSerializer
)


class MachineListView(generics.ListAPIView):
    """List all active machines."""
    queryset = Machine.objects.filter(is_active=True)
    serializer_class = MachineSerializer
    permission_classes = [AllowAny]


class TimeSlotListView(generics.ListAPIView):
    """List all active time slots."""
    queryset = TimeSlot.objects.filter(is_active=True)
    serializer_class = TimeSlotSerializer
    permission_classes = [AllowAny]


class ReservationListCreateView(generics.ListCreateAPIView):
    """List user's reservations and create new ones."""
    serializer_class = ReservationSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """Return reservations for the authenticated user."""
        return Reservation.objects.filter(user=self.request.user).select_related(
            'machine', 'time_slot'
        ).order_by('date', 'time_slot__start_time')


class ReservationDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update, or delete a reservation."""
    serializer_class = ReservationSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """Return reservations for the authenticated user."""
        return Reservation.objects.filter(user=self.request.user)


class WaitlistListCreateView(generics.ListCreateAPIView):
    """List user's waitlist entries and create new ones."""
    serializer_class = WaitlistSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """Return waitlist entries for the authenticated user."""
        return Waitlist.objects.filter(user=self.request.user).select_related(
            'machine', 'time_slot'
        ).order_by('date', 'time_slot__start_time')


class WaitlistDetailView(generics.RetrieveDestroyAPIView):
    """Retrieve or delete a waitlist entry."""
    serializer_class = WaitlistSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """Return waitlist entries for the authenticated user."""
        return Waitlist.objects.filter(user=self.request.user)


@api_view(['GET'])
@permission_classes([AllowAny])
def calendar_view(request):
    """Get calendar data for a specific date range."""
    start_date = request.GET.get('start_date', timezone.now().date())
    end_date = request.GET.get('end_date', timezone.now().date() + timedelta(days=7))
    
    try:
        start_date = date.fromisoformat(start_date) if isinstance(start_date, str) else start_date
        end_date = date.fromisoformat(end_date) if isinstance(end_date, str) else end_date
    except ValueError:
        return Response(
            {'error': 'Invalid date format. Use YYYY-MM-DD.'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # Get all active machines and time slots
    machines = Machine.objects.filter(is_active=True)
    time_slots = TimeSlot.objects.filter(is_active=True)
    
    # Get reservations for the date range
    reservations = Reservation.objects.filter(
        date__range=[start_date, end_date]
    ).select_related('user', 'machine', 'time_slot')
    
    # Get waitlist entries for the date range
    waitlist_entries = Waitlist.objects.filter(
        date__range=[start_date, end_date]
    ).select_related('user', 'machine', 'time_slot')
    
    calendar_data = {
        'start_date': start_date,
        'end_date': end_date,
        'machines': MachineSerializer(machines, many=True).data,
        'time_slots': TimeSlotSerializer(time_slots, many=True).data,
        'reservations': ReservationSerializer(reservations, many=True).data,
        'waitlist_entries': WaitlistSerializer(waitlist_entries, many=True).data,
    }
    
    return Response(calendar_data)


@api_view(['GET'])
@permission_classes([AllowAny])
def availability_view(request):
    """Get availability for a specific date and machine."""
    target_date = request.GET.get('date')
    machine_id = request.GET.get('machine_id')
    
    if not target_date or not machine_id:
        return Response(
            {'error': 'Both date and machine_id are required.'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    try:
        target_date = date.fromisoformat(target_date)
        machine = Machine.objects.get(id=machine_id, is_active=True)
    except (ValueError, Machine.DoesNotExist):
        return Response(
            {'error': 'Invalid date format or machine not found.'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # Get all time slots
    time_slots = TimeSlot.objects.filter(is_active=True)
    
    # Get existing reservations for this date and machine
    existing_reservations = Reservation.objects.filter(
        machine=machine,
        date=target_date
    ).values_list('time_slot_id', flat=True)
    
    # Get waitlist entries for this date and machine
    waitlist_entries = Waitlist.objects.filter(
        machine=machine,
        date=target_date
    ).select_related('user', 'time_slot')
    
    availability_data = {
        'date': target_date,
        'machine': MachineSerializer(machine).data,
        'time_slots': [],
        'waitlist_count': waitlist_entries.count()
    }
    
    for time_slot in time_slots:
        is_available = time_slot.id not in existing_reservations
        availability_data['time_slots'].append({
            'time_slot': TimeSlotSerializer(time_slot).data,
            'is_available': is_available,
            'waitlist_entries': WaitlistSerializer(
                waitlist_entries.filter(time_slot=time_slot), many=True
            ).data if not is_available else []
        })
    
    return Response(availability_data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_profile_view(request):
    """Get user profile statistics."""
    user = request.user
    
    # Get user's reservations
    reservations = Reservation.objects.filter(user=user)
    
    # Calculate statistics
    total_sessions = reservations.count()
    
    # Sessions by machine type
    machine_stats = {}
    for reservation in reservations:
        machine_type = reservation.machine.machine_type
        machine_stats[machine_type] = machine_stats.get(machine_type, 0) + 1
    
    # Sessions by time slot
    time_slot_stats = {}
    for reservation in reservations:
        slot_range = reservation.time_slot.slot_range
        time_slot_stats[slot_range] = time_slot_stats.get(slot_range, 0) + 1
    
    # Recent activity (last 30 days)
    from datetime import datetime, timedelta
    thirty_days_ago = datetime.now().date() - timedelta(days=30)
    recent_sessions = reservations.filter(date__gte=thirty_days_ago).count()
    
    # Most used machine
    most_used_machine = None
    if machine_stats:
        most_used_machine = max(machine_stats.items(), key=lambda x: x[1])
    
    # Favorite time slot
    favorite_time_slot = None
    if time_slot_stats:
        favorite_time_slot = max(time_slot_stats.items(), key=lambda x: x[1])
    
    # Sessions this month
    from datetime import datetime
    current_month = datetime.now().month
    current_year = datetime.now().year
    monthly_sessions = reservations.filter(
        date__year=current_year,
        date__month=current_month
    ).count()
    
    # Upcoming reservations
    from datetime import date
    upcoming_reservations = reservations.filter(date__gte=date.today()).count()
    
    profile_data = {
        'user': {
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'first_name': user.first_name,
            'last_name': user.last_name,
            'date_joined': user.date_joined
        },
        'statistics': {
            'total_sessions': total_sessions,
            'recent_sessions': recent_sessions,
            'monthly_sessions': monthly_sessions,
            'upcoming_reservations': upcoming_reservations,
            'machine_stats': machine_stats,
            'time_slot_stats': time_slot_stats,
            'most_used_machine': most_used_machine,
            'favorite_time_slot': favorite_time_slot
        }
    }
    
    return Response(profile_data)
