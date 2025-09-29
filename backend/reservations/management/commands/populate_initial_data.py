"""
Management command to populate initial data for the gym reservation system.
"""
from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import time, timedelta
from reservations.models import Machine, TimeSlot


class Command(BaseCommand):
    help = 'Populate initial data for the gym reservation system'

    def handle(self, *args, **options):
        self.stdout.write('Creating initial data...')
        
        # Create machines
        machines_data = [
            {'name': 'Bicycle 1', 'machine_type': 'bicycle'},
            {'name': 'Elliptical 1', 'machine_type': 'elliptical'},
            {'name': 'Rowing Machine 1', 'machine_type': 'rowing'},
            {'name': 'Treadmill 1', 'machine_type': 'treadmill'},
        ]
        
        for machine_data in machines_data:
            machine, created = Machine.objects.get_or_create(
                name=machine_data['name'],
                defaults=machine_data
            )
            if created:
                self.stdout.write(f'Created machine: {machine.name}')
            else:
                self.stdout.write(f'Machine already exists: {machine.name}')
        
        # Clear existing time slots to recreate them properly
        TimeSlot.objects.all().delete()
        self.stdout.write('Cleared existing time slots')
        
        # Create 45-minute time slots for each range
        time_ranges = [
            {
                'range_name': 'morning',
                'start': time(7, 0),
                'end': time(9, 15),
                'display_name': 'Morning'
            },
            {
                'range_name': 'midday', 
                'start': time(11, 30),
                'end': time(14, 30),
                'display_name': 'Midday'
            },
            {
                'range_name': 'evening',
                'start': time(17, 0),
                'end': time(19, 15),
                'display_name': 'Evening'
            }
        ]
        
        for time_range in time_ranges:
            self.stdout.write(f'Creating {time_range["display_name"]} slots...')
            
            current_time = time_range['start']
            slot_number = 1
            
            while current_time < time_range['end']:
                # Calculate end time (45 minutes later)
                end_time = self.add_minutes_to_time(current_time, 45)
                
                # Don't create slot if it would exceed the range
                if end_time > time_range['end']:
                    break
                
                # Create the time slot
                slot_name = f"{time_range['range_name']}_{slot_number}"
                time_slot, created = TimeSlot.objects.get_or_create(
                    slot_range=slot_name,
                    defaults={
                        'start_time': current_time,
                        'end_time': end_time,
                        'is_active': True
                    }
                )
                
                if created:
                    self.stdout.write(f'  Created slot: {slot_name} ({current_time} - {end_time})')
                else:
                    self.stdout.write(f'  Slot already exists: {slot_name}')
                
                # Move to next slot
                current_time = end_time
                slot_number += 1
        
        self.stdout.write(
            self.style.SUCCESS('Successfully populated initial data with 45-minute slots!')
        )
    
    def add_minutes_to_time(self, time_obj, minutes):
        """Add minutes to a time object and return a new time object"""
        # Convert time to datetime for calculation
        dt = timezone.datetime.combine(timezone.now().date(), time_obj)
        # Add minutes
        dt += timedelta(minutes=minutes)
        # Return as time object
        return dt.time()