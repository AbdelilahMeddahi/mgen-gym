"""
Tests for the reservations app.
"""
from django.test import TestCase
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import date, time
from .models import Machine, TimeSlot, Reservation


class ReservationModelTest(TestCase):
    """Test cases for the Reservation model."""
    
    def setUp(self):
        """Set up test data."""
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        
        self.machine = Machine.objects.create(
            name='Test Bicycle',
            machine_type='bicycle'
        )
        
        self.time_slot = TimeSlot.objects.create(
            slot_range='morning',
            start_time=time(7, 0),
            end_time=time(9, 15)
        )
    
    def test_create_reservation(self):
        """Test creating a reservation."""
        reservation = Reservation.objects.create(
            user=self.user,
            machine=self.machine,
            date=date.today(),
            time_slot=self.time_slot
        )
        
        self.assertEqual(reservation.user, self.user)
        self.assertEqual(reservation.machine, self.machine)
        self.assertEqual(reservation.time_slot, self.time_slot)
    
    def test_reservation_unique_constraint(self):
        """Test that reservations are unique per machine, date, and time slot."""
        # Create first reservation
        Reservation.objects.create(
            user=self.user,
            machine=self.machine,
            date=date.today(),
            time_slot=self.time_slot
        )
        
        # Try to create duplicate reservation
        with self.assertRaises(Exception):
            Reservation.objects.create(
                user=self.user,
                machine=self.machine,
                date=date.today(),
                time_slot=self.time_slot
            )


class MachineModelTest(TestCase):
    """Test cases for the Machine model."""
    
    def test_create_machine(self):
        """Test creating a machine."""
        machine = Machine.objects.create(
            name='Test Treadmill',
            machine_type='treadmill'
        )
        
        self.assertEqual(machine.name, 'Test Treadmill')
        self.assertEqual(machine.machine_type, 'treadmill')
        self.assertTrue(machine.is_active)


class TimeSlotModelTest(TestCase):
    """Test cases for the TimeSlot model."""
    
    def test_create_time_slot(self):
        """Test creating a time slot."""
        time_slot = TimeSlot.objects.create(
            slot_range='evening',
            start_time=time(17, 0),
            end_time=time(19, 15)
        )
        
        self.assertEqual(time_slot.slot_range, 'evening')
        self.assertEqual(time_slot.start_time, time(17, 0))
        self.assertEqual(time_slot.end_time, time(19, 15))
        self.assertTrue(time_slot.is_active)
