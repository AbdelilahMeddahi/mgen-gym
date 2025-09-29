"""
Admin configuration for the reservations app.
"""
from django.contrib import admin
from django.utils.html import format_html
from .models import Machine, TimeSlot, Reservation, Waitlist


@admin.register(Machine)
class MachineAdmin(admin.ModelAdmin):
    list_display = ['name', 'machine_type', 'is_active', 'created_at']
    list_filter = ['machine_type', 'is_active', 'created_at']
    search_fields = ['name']
    list_editable = ['is_active']


@admin.register(TimeSlot)
class TimeSlotAdmin(admin.ModelAdmin):
    list_display = ['slot_range', 'start_time', 'end_time', 'is_active', 'created_at']
    list_filter = ['slot_range', 'is_active', 'created_at']
    list_editable = ['is_active']


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ['user', 'machine', 'date', 'time_slot', 'created_at']
    list_filter = ['date', 'machine', 'time_slot', 'created_at']
    search_fields = ['user__username', 'user__email', 'machine__name']
    date_hierarchy = 'date'
    readonly_fields = ['created_at', 'updated_at']
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user', 'machine', 'time_slot')


@admin.register(Waitlist)
class WaitlistAdmin(admin.ModelAdmin):
    list_display = ['user', 'machine', 'date', 'time_slot', 'created_at', 'notified']
    list_filter = ['date', 'machine', 'time_slot', 'notified', 'created_at']
    search_fields = ['user__username', 'user__email', 'machine__name']
    date_hierarchy = 'date'
    readonly_fields = ['created_at']
