"""
Serializers for the reservations API.
"""
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Machine, TimeSlot, Reservation, Waitlist


class UserSerializer(serializers.ModelSerializer):
    """Serializer for User model."""
    
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']
        read_only_fields = ['id']


class MachineSerializer(serializers.ModelSerializer):
    """Serializer for Machine model."""
    
    class Meta:
        model = Machine
        fields = ['id', 'name', 'machine_type', 'is_active', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class TimeSlotSerializer(serializers.ModelSerializer):
    """Serializer for TimeSlot model."""
    
    class Meta:
        model = TimeSlot
        fields = ['id', 'slot_range', 'start_time', 'end_time', 'is_active', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class ReservationSerializer(serializers.ModelSerializer):
    """Serializer for Reservation model."""
    user = UserSerializer(read_only=True)
    machine = MachineSerializer(read_only=True)
    time_slot = TimeSlotSerializer(read_only=True)
    machine_id = serializers.IntegerField(write_only=True)
    time_slot_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = Reservation
        fields = [
            'id', 'user', 'machine', 'time_slot', 'date', 'created_at', 'updated_at',
            'machine_id', 'time_slot_id'
        ]
        read_only_fields = ['id', 'user', 'created_at', 'updated_at']
    
    def create(self, validated_data):
        """Create a new reservation."""
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)


class WaitlistSerializer(serializers.ModelSerializer):
    """Serializer for Waitlist model."""
    user = UserSerializer(read_only=True)
    machine = MachineSerializer(read_only=True)
    time_slot = TimeSlotSerializer(read_only=True)
    machine_id = serializers.IntegerField(write_only=True)
    time_slot_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = Waitlist
        fields = [
            'id', 'user', 'machine', 'time_slot', 'date', 'created_at', 'notified',
            'machine_id', 'time_slot_id'
        ]
        read_only_fields = ['id', 'user', 'created_at', 'notified']
    
    def create(self, validated_data):
        """Create a new waitlist entry."""
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)


class CalendarSerializer(serializers.Serializer):
    """Serializer for calendar data."""
    date = serializers.DateField()
    machines = MachineSerializer(many=True)
    reservations = ReservationSerializer(many=True)
    time_slots = TimeSlotSerializer(many=True)
