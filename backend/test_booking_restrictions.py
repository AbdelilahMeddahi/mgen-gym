#!/usr/bin/env python
"""
Test script for booking restrictions
"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gym_backend.settings')
django.setup()

from reservations.models import Reservation, Machine, TimeSlot, User
from datetime import date
from django.core.exceptions import ValidationError

def test_booking_restrictions():
    print("Testing user booking restrictions...")
    
    # Get test data
    user = User.objects.get(username='john_doe')
    machine1 = Machine.objects.get(name='Bicycle 1')
    machine2 = Machine.objects.get(name='Treadmill 1')
    time_slot = TimeSlot.objects.get(slot_range='morning_1')
    test_date = date(2025, 10, 2)
    
    print(f"User: {user.username}")
    print(f"Date: {test_date}")
    print(f"Time slot: {time_slot.start_time}-{time_slot.end_time}")
    
    # Clean up any existing reservations for this test
    Reservation.objects.filter(user=user, date=test_date, time_slot=time_slot).delete()
    print("Cleaned up existing reservations")
    
    # Create first reservation
    print("Creating first reservation...")
    reservation1 = Reservation.objects.create(
        user=user, 
        machine=machine1, 
        date=test_date, 
        time_slot=time_slot
    )
    print(f"First reservation created: {reservation1}")
    
    # Try to create second reservation for same user, same time slot, different machine
    print("Trying to create second reservation for same user, same time slot, different machine...")
    try:
        reservation2 = Reservation.objects.create(
            user=user, 
            machine=machine2, 
            date=test_date, 
            time_slot=time_slot
        )
        print(f"ERROR: Second reservation created: {reservation2}")
    except ValidationError as e:
        print(f"SUCCESS: Validation prevented duplicate booking: {e}")
    except Exception as e:
        print(f"ERROR: Unexpected error: {e}")
    
    # Test that different users can book different machines for same time slot
    print("\nTesting that different users can book different machines for same time slot...")
    user2 = User.objects.get(username='jane_smith')
    try:
        reservation3 = Reservation.objects.create(
            user=user2, 
            machine=machine2, 
            date=test_date, 
            time_slot=time_slot
        )
        print(f"SUCCESS: Different user can book different machine: {reservation3}")
    except Exception as e:
        print(f"ERROR: Different user booking failed: {e}")

if __name__ == "__main__":
    test_booking_restrictions()
