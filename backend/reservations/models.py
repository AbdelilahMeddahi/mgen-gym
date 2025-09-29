"""
Models for the gym reservation system.
"""
from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import datetime, time, timedelta


class Machine(models.Model):
    """Represents a gym machine."""
    MACHINE_TYPES = [
        ('bicycle', 'Bicycle'),
        ('elliptical', 'Elliptical'),
        ('rowing', 'Rowing Machine'),
        ('treadmill', 'Treadmill'),
        ('dumbbells', 'Dumbbells'),
    ]
    
    name = models.CharField(max_length=100, unique=True)
    machine_type = models.CharField(max_length=20, choices=MACHINE_TYPES)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} ({self.get_machine_type_display()})"


class TimeSlot(models.Model):
    """Represents available time slots for reservations."""
    SLOT_RANGES = [
        ('morning', 'Morning (7:00 - 9:15)'),
        ('midday', 'Midday (11:30 - 14:30)'),
        ('evening', 'Evening (17:00 - 19:15)'),
    ]
    
    slot_range = models.CharField(max_length=10, choices=SLOT_RANGES)
    start_time = models.TimeField()
    end_time = models.TimeField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['start_time']
    
    def __str__(self):
        return f"{self.get_slot_range_display()} ({self.start_time} - {self.end_time})"
    
    def clean(self):
        """Validate time slot ranges."""
        if self.start_time >= self.end_time:
            raise ValidationError("Start time must be before end time.")
        
        # Validate against predefined ranges
        expected_ranges = {
            'morning': (time(7, 0), time(9, 15)),
            'midday': (time(11, 30), time(14, 30)),
            'evening': (time(17, 0), time(19, 15)),
        }
        
        if self.slot_range in expected_ranges:
            expected_start, expected_end = expected_ranges[self.slot_range]
            if self.start_time != expected_start or self.end_time != expected_end:
                raise ValidationError(
                    f"Time slot for {self.slot_range} must be {expected_start} - {expected_end}"
                )


class Reservation(models.Model):
    """Represents a gym machine reservation."""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reservations')
    machine = models.ForeignKey(Machine, on_delete=models.CASCADE, related_name='reservations')
    date = models.DateField()
    time_slot = models.ForeignKey(TimeSlot, on_delete=models.CASCADE, related_name='reservations')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['machine', 'date', 'time_slot']
        ordering = ['date', 'time_slot__start_time']
    
    def __str__(self):
        return f"{self.user.username} - {self.machine.name} on {self.date} at {self.time_slot}"
    
    def clean(self):
        """Validate reservation constraints."""
        # Check if the reservation is in the past
        if self.date < timezone.now().date():
            raise ValidationError("Cannot make reservations for past dates.")
        
        # Check if machine is active
        if not self.machine.is_active:
            raise ValidationError("Cannot reserve inactive machines.")
        
        # Check if time slot is active
        if not self.time_slot.is_active:
            raise ValidationError("Cannot reserve inactive time slots.")
        
        # Check for machine conflicts (same machine, date, time slot)
        existing_machine_reservation = Reservation.objects.filter(
            machine=self.machine,
            date=self.date,
            time_slot=self.time_slot
        ).exclude(pk=self.pk)
        
        if existing_machine_reservation.exists():
            raise ValidationError("This time slot is already reserved for this machine.")
        
        # Check for user conflicts (same user, date, time slot, different machine)
        existing_user_reservation = Reservation.objects.filter(
            user=self.user,
            date=self.date,
            time_slot=self.time_slot
        ).exclude(pk=self.pk)
        
        if existing_user_reservation.exists():
            raise ValidationError("You already have a reservation for this time slot. You cannot book multiple machines for the same time period.")
    
    def save(self, *args, **kwargs):
        """Override save to run validation."""
        self.full_clean()
        super().save(*args, **kwargs)


class Waitlist(models.Model):
    """Represents users waiting for a specific time slot."""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='waitlist_entries')
    machine = models.ForeignKey(Machine, on_delete=models.CASCADE, related_name='waitlist_entries')
    date = models.DateField()
    time_slot = models.ForeignKey(TimeSlot, on_delete=models.CASCADE, related_name='waitlist_entries')
    created_at = models.DateTimeField(auto_now_add=True)
    notified = models.BooleanField(default=False)
    
    class Meta:
        unique_together = ['user', 'machine', 'date', 'time_slot']
        ordering = ['created_at']
    
    def __str__(self):
        return f"{self.user.username} waiting for {self.machine.name} on {self.date} at {self.time_slot}"
