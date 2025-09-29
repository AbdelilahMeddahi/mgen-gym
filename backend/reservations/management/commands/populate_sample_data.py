"""
Management command to populate sample data for the gym reservation system.
"""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import date, time, timedelta
from reservations.models import Machine, TimeSlot, Reservation, Waitlist
import random


class Command(BaseCommand):
    help = 'Populate sample data for the gym reservation system'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample data...')
        
        # Create sample users
        users_data = [
            {'username': 'john_doe', 'email': 'john@company.com', 'first_name': 'John', 'last_name': 'Doe'},
            {'username': 'jane_smith', 'email': 'jane@company.com', 'first_name': 'Jane', 'last_name': 'Smith'},
            {'username': 'mike_wilson', 'email': 'mike@company.com', 'first_name': 'Mike', 'last_name': 'Wilson'},
            {'username': 'sarah_jones', 'email': 'sarah@company.com', 'first_name': 'Sarah', 'last_name': 'Jones'},
            {'username': 'alex_brown', 'email': 'alex@company.com', 'first_name': 'Alex', 'last_name': 'Brown'},
        ]
        
        created_users = []
        for user_data in users_data:
            user, created = User.objects.get_or_create(
                username=user_data['username'],
                defaults={
                    'email': user_data['email'],
                    'first_name': user_data['first_name'],
                    'last_name': user_data['last_name'],
                }
            )
            if created:
                user.set_password('password123')  # Default password for all users
                user.save()
                self.stdout.write(f'Created user: {user.username}')
            else:
                self.stdout.write(f'User already exists: {user.username}')
            created_users.append(user)
        
        # Get or create machines
        machines = Machine.objects.all()
        if not machines.exists():
            self.stdout.write('No machines found. Please run populate_initial_data first.')
            return
        
        # Get time slots (should be 10 slots total: 3 morning + 4 midday + 3 evening)
        time_slots = TimeSlot.objects.all().order_by('start_time')
        if not time_slots.exists():
            self.stdout.write('No time slots found. Please run populate_initial_data first.')
            return
        
        self.stdout.write(f'Found {time_slots.count()} time slots:')
        for slot in time_slots:
            self.stdout.write(f'  - {slot.slot_range}: {slot.start_time} - {slot.end_time}')
        
        # Create sample reservations for the next 7 days
        today = date.today()
        reservations_created = 0
        
        for day_offset in range(7):
            current_date = today + timedelta(days=day_offset)
            
            # Skip weekends for more realistic data
            if current_date.weekday() >= 5:  # Saturday = 5, Sunday = 6
                continue
            
            # Create 3-5 reservations per day (more realistic with 45-min slots)
            num_reservations = random.randint(3, 5)
            
            # Get available slots for this day
            available_slots = list(time_slots)
            random.shuffle(available_slots)
            
            for i in range(min(num_reservations, len(available_slots))):
                # Select a random machine and time slot
                machine = random.choice(machines)
                time_slot = available_slots[i]
                user = random.choice(created_users)
                
                # Check if reservation already exists
                existing_reservation = Reservation.objects.filter(
                    machine=machine,
                    date=current_date,
                    time_slot=time_slot
                ).exists()
                
                if not existing_reservation:
                    reservation = Reservation.objects.create(
                        user=user,
                        machine=machine,
                        date=current_date,
                        time_slot=time_slot
                    )
                    reservations_created += 1
                    self.stdout.write(f'Created reservation: {user.first_name} {user.last_name} - {machine.name} on {current_date} at {time_slot.start_time}-{time_slot.end_time}')
        
        # Create some waitlist entries for popular slots
        waitlist_created = 0
        popular_slots = time_slots[:3]  # First 3 slots are usually most popular
        
        for i in range(5):  # Create 5 waitlist entries
            machine = random.choice(machines)
            time_slot = random.choice(popular_slots)
            user = random.choice(created_users)
            waitlist_date = today + timedelta(days=random.randint(1, 3))
            
            # Only create waitlist if there's already a reservation for that slot
            existing_reservation = Reservation.objects.filter(
                machine=machine,
                date=waitlist_date,
                time_slot=time_slot
            ).exists()
            
            if existing_reservation:
                waitlist_entry, created = Waitlist.objects.get_or_create(
                    user=user,
                    machine=machine,
                    date=waitlist_date,
                    time_slot=time_slot
                )
                if created:
                    waitlist_created += 1
                    self.stdout.write(f'Created waitlist entry: {user.first_name} {user.last_name} - {machine.name} on {waitlist_date} at {time_slot.start_time}-{time_slot.end_time}')
        
        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully created sample data!\n'
                f'- Users: {len(created_users)}\n'
                f'- Time slots: {time_slots.count()} (45-minute slots)\n'
                f'- Reservations: {reservations_created}\n'
                f'- Waitlist entries: {waitlist_created}\n\n'
                f'You can now login with any of these users:\n'
                f'- Username: john_doe, jane_smith, mike_wilson, sarah_jones, alex_brown\n'
                f'- Password: password123\n\n'
                f'Time slot breakdown:\n'
                f'- Morning: 3 slots (7:00-7:45, 7:45-8:30, 8:30-9:15)\n'
                f'- Midday: 4 slots (11:30-12:15, 12:15-13:00, 13:00-13:45, 13:45-14:30)\n'
                f'- Evening: 3 slots (17:00-17:45, 17:45-18:30, 18:30-19:15)'
            )
        )