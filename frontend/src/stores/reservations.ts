import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { api } from '@/services/api'
import type { Reservation, Machine, TimeSlot, CalendarData } from '@/types/reservation'

export const useReservationsStore = defineStore('reservations', () => {
  const reservations = ref<Reservation[]>([])
  const machines = ref<Machine[]>([])
  const timeSlots = ref<TimeSlot[]>([])
  const calendarData = ref<CalendarData | null>(null)
  const isLoading = ref(false)
  const error = ref<string | null>(null)

  const userReservations = computed(() => reservations.value)

  async function fetchMachines() {
    try {
      const response = await api.get('/machines/')
      // Handle paginated response - use results array if it exists, otherwise use data directly
      machines.value = response.data.results || response.data
      console.log('Machines fetched:', machines.value.length)
    } catch (err: any) {
      error.value = err.response?.data?.message || 'Failed to fetch machines'
      throw err
    }
  }

  async function fetchTimeSlots() {
    try {
      const response = await api.get('/time-slots/')
      // Handle paginated response - use results array if it exists, otherwise use data directly
      timeSlots.value = response.data.results || response.data
      console.log('Time slots fetched:', timeSlots.value.length)
    } catch (err: any) {
      error.value = err.response?.data?.message || 'Failed to fetch time slots'
      throw err
    }
  }

  async function fetchUserReservations() {
    isLoading.value = true
    try {
      const response = await api.get('/reservations/')
      // Handle paginated response - use results array if it exists, otherwise use data directly
      reservations.value = response.data.results || response.data
      console.log('User reservations fetched:', reservations.value.length)
    } catch (err: any) {
      error.value = err.response?.data?.message || 'Failed to fetch reservations'
      throw err
    } finally {
      isLoading.value = false
    }
  }

  async function fetchCalendarData(startDate?: string, endDate?: string) {
    isLoading.value = true
    try {
      const params = new URLSearchParams()
      if (startDate) params.append('start_date', startDate)
      if (endDate) params.append('end_date', endDate)
      
      console.log('Fetching calendar data for:', startDate, 'to', endDate)
      const response = await api.get(`/calendar/?${params.toString()}`)
      calendarData.value = response.data
      console.log('Calendar data fetched:', calendarData.value)
    } catch (err: any) {
      error.value = err.response?.data?.message || 'Failed to fetch calendar data'
      throw err
    } finally {
      isLoading.value = false
    }
  }

  async function createReservation(machineId: number, timeSlotId: number, date: string) {
    try {
      const response = await api.post('/reservations/', {
        machine_id: machineId,
        time_slot_id: timeSlotId,
        date,
      })
      reservations.value.push(response.data)
      return response.data
    } catch (err: any) {
      error.value = err.response?.data?.message || 'Failed to create reservation'
      throw err
    }
  }

  async function updateReservation(id: number, machineId: number, timeSlotId: number, date: string) {
    try {
      const response = await api.put(`/reservations/${id}/`, {
        machine_id: machineId,
        time_slot_id: timeSlotId,
        date,
      })
      const index = reservations.value.findIndex(r => r.id === id)
      if (index !== -1) {
        reservations.value[index] = response.data
      }
      return response.data
    } catch (err: any) {
      error.value = err.response?.data?.message || 'Failed to update reservation'
      throw err
    }
  }

  async function deleteReservation(id: number) {
    try {
      await api.delete(`/reservations/${id}/`)
      reservations.value = reservations.value.filter(r => r.id !== id)
    } catch (err: any) {
      error.value = err.response?.data?.message || 'Failed to delete reservation'
      throw err
    }
  }

  async function addToWaitlist(machineId: number, timeSlotId: number, date: string) {
    try {
      const response = await api.post('/waitlist/', {
        machine_id: machineId,
        time_slot_id: timeSlotId,
        date,
      })
      return response.data
    } catch (err: any) {
      error.value = err.response?.data?.message || 'Failed to add to waitlist'
      throw err
    }
  }

  return {
    reservations,
    machines,
    timeSlots,
    calendarData,
    isLoading,
    error,
    userReservations,
    fetchMachines,
    fetchTimeSlots,
    fetchUserReservations,
    fetchCalendarData,
    createReservation,
    updateReservation,
    deleteReservation,
    addToWaitlist,
  }
})