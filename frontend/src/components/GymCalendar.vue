<template>
  <div class="gym-calendar-container">
    <!-- Calendar Header -->
    <div class="calendar-header mb-6">
      <div class="flex items-center justify-between">
        <h2 class="text-2xl font-bold text-gray-900">Gym Schedule</h2>
        <div class="flex items-center space-x-4">
          <!-- View Toggle -->
          <div class="flex bg-gray-100 rounded-lg p-1">
            <button
              @click="currentView = 'month'"
              :class="[
                'px-3 py-1 rounded-md text-sm font-medium transition-colors',
                currentView === 'month' 
                  ? 'bg-white text-gray-900 shadow-sm' 
                  : 'text-gray-600 hover:text-gray-900'
              ]"
            >
              Month
            </button>
            <button
              @click="currentView = 'week'"
              :class="[
                'px-3 py-1 rounded-md text-sm font-medium transition-colors',
                currentView === 'week' 
                  ? 'bg-white text-gray-900 shadow-sm' 
                  : 'text-gray-600 hover:text-gray-900'
              ]"
            >
              Week
            </button>
            <button
              @click="currentView = 'day'"
              :class="[
                'px-3 py-1 rounded-md text-sm font-medium transition-colors',
                currentView === 'day' 
                  ? 'bg-white text-gray-900 shadow-sm' 
                  : 'text-gray-600 hover:text-gray-900'
              ]"
            >
              Day
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Loading State -->
    <div v-if="isLoading" class="flex items-center justify-center py-12">
      <div class="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-600"></div>
      <span class="ml-3 text-gray-600">Loading calendar...</span>
    </div>

    <!-- Error State -->
    <div v-else-if="error" class="bg-red-50 border border-red-200 rounded-md p-4">
      <div class="flex">
        <div class="flex-shrink-0">
          <svg class="h-5 w-5 text-red-400" viewBox="0 0 20 20" fill="currentColor">
            <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clip-rule="evenodd" />
          </svg>
        </div>
        <div class="ml-3">
          <h3 class="text-sm font-medium text-red-800">Error</h3>
          <div class="mt-2 text-sm text-red-700">{{ error }}</div>
        </div>
      </div>
    </div>

    <!-- Calendar Content -->
    <div v-else class="bg-white rounded-lg shadow-sm border border-gray-200 overflow-hidden">
      <!-- Month View -->
      <div v-if="currentView === 'month'" class="p-6">
        <!-- Month Header -->
        <div class="flex items-center justify-between mb-6">
          <button @click="previousMonth" class="p-2 hover:bg-gray-100 rounded-md">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7" />
            </svg>
          </button>
          <div class="flex items-center space-x-4">
            <h3 class="text-xl font-semibold text-gray-900">{{ format(selectedDate, 'MMMM yyyy') }}</h3>
            <button @click="goToToday" class="px-3 py-1 text-sm bg-primary-600 text-white rounded-md hover:bg-primary-700 transition-colors">
              Today
            </button>
          </div>
          <button @click="nextMonth" class="p-2 hover:bg-gray-100 rounded-md">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
            </svg>
          </button>
        </div>

        <!-- Week Days Header -->
        <div class="grid grid-cols-7 gap-1 mb-4">
          <div v-for="day in weekDays" :key="day" class="text-center text-sm font-medium text-gray-500 py-2">
            {{ day }}
          </div>
        </div>

        <!-- Calendar Grid -->
        <div class="grid grid-cols-7 gap-1">
          <div
            v-for="date in monthDates"
            :key="date.toISOString()"
            class="min-h-[120px] border border-gray-200 p-2 hover:bg-gray-50 cursor-pointer relative"
            :class="{ 'bg-gray-50': !isCurrentMonth(date) }"
            @click="handleDateClick(date)"
          >
            <div class="text-sm font-medium text-gray-900 mb-2">
              {{ format(date, 'd') }}
            </div>
            <div class="space-y-1">
              <div
                v-for="reservation in getReservationsForDate(date)"
                :key="reservation.id"
                :class="getReservationClass(reservation)"
                class="text-xs p-1 rounded truncate cursor-pointer hover:opacity-80"
                @click.stop="handleReservationClick(reservation)"
              >
                {{ reservation.machine.name }} - {{ reservation.user.first_name }}
              </div>
              <!-- Show available indicator if no reservations -->
              <div
                v-if="getReservationsForDate(date).length === 0"
                class="text-xs text-green-600 bg-green-50 border border-green-200 rounded p-1 text-center"
              >
                Available
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Week View - Tabs per Machine -->
      <div v-else-if="currentView === 'week'" class="p-6">
        <!-- Week Header -->
        <div class="flex items-center justify-between mb-6">
          <button @click="previousWeek" class="p-2 hover:bg-gray-100 rounded-md">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7" />
            </svg>
          </button>
          <div class="flex items-center space-x-4">
            <h3 class="text-xl font-semibold text-gray-900">{{ formatWeekRange() }}</h3>
            <button @click="goToToday" class="px-3 py-1 text-sm bg-primary-600 text-white rounded-md hover:bg-primary-700 transition-colors">
              Today
            </button>
          </div>
          <button @click="nextWeek" class="p-2 hover:bg-gray-100 rounded-md">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
            </svg>
          </button>
        </div>

        <!-- Machine Tabs -->
        <div class="mb-6">
          <div class="flex space-x-1 bg-gray-100 rounded-lg p-1">
            <button
              v-for="machine in machines"
              :key="machine.id"
              @click="selectedMachine = machine"
              :class="[
                'px-4 py-2 rounded-md text-sm font-medium transition-colors',
                selectedMachine?.id === machine.id 
                  ? 'bg-white text-gray-900 shadow-sm' 
                  : 'text-gray-600 hover:text-gray-900'
              ]"
            >
              {{ machine.name }}
            </button>
          </div>
        </div>

        <!-- Selected Machine Week View -->
        <div v-if="selectedMachine" class="border border-gray-200 rounded-lg">
          <!-- Machine header -->
          <div class="bg-gray-50 px-4 py-3 border-b border-gray-200">
            <h4 class="text-lg font-semibold text-gray-900">{{ selectedMachine.name }} - Week Schedule</h4>
            <p class="text-sm text-gray-600">{{ selectedMachine.machine_type }}</p>
          </div>
          
          <!-- Week Grid for selected machine -->
          <div class="grid grid-cols-8 gap-1">
            <!-- Time column -->
            <div class="text-sm font-medium text-gray-500 py-2 border-r border-gray-200">
              <div class="h-8 flex items-center">Time</div>
              <div v-for="timeSlot in timeSlots" :key="timeSlot.id" class="h-12 flex items-center text-xs border-b border-gray-100">
                {{ formatTimeSlot(timeSlot) }}
              </div>
            </div>
            
            <!-- Days columns -->
            <div
              v-for="date in weekDates"
              :key="date.toISOString()"
              class="border-l border-gray-200"
            >
              <!-- Day header -->
              <div class="text-center text-sm font-medium text-gray-500 py-2 border-b border-gray-200">
                {{ format(date, 'EEE d') }}
              </div>
              
              <!-- Time slots for this day -->
              <div
                v-for="timeSlot in timeSlots"
                :key="timeSlot.id"
                class="h-12 border-b border-gray-100 flex items-center justify-center cursor-pointer hover:bg-gray-50 relative"
                @click="handleMachineSlotClick(date, timeSlot, selectedMachine)"
              >
                <!-- Check if this specific machine is booked for this date and time slot -->
                <div
                  v-if="getReservationForMachineDateAndTimeSlot(selectedMachine, date, timeSlot)"
                  :class="getReservationClass(getReservationForMachineDateAndTimeSlot(selectedMachine, date, timeSlot))"
                  class="text-xs p-1 rounded truncate w-full cursor-pointer hover:opacity-80"
                  @click.stop="handleReservationClick(getReservationForMachineDateAndTimeSlot(selectedMachine, date, timeSlot))"
                >
                  {{ getReservationForMachineDateAndTimeSlot(selectedMachine, date, timeSlot).user.first_name }}
                </div>
                <!-- Show user's own reservation for this time slot (different machine) -->
                <div
                  v-else-if="getUserReservationForDateAndTimeSlot(date, timeSlot)"
                  class="text-xs text-blue-600 bg-blue-50 border border-blue-200 rounded p-1 w-full text-center"
                >
                  Your booking
                </div>
                <!-- Show available if no conflicts -->
                <div
                  v-else
                  class="text-xs text-green-600 bg-green-50 border border-green-200 rounded p-1 w-full text-center"
                >
                  Available
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Day View - Columns per Machine -->
      <div v-else-if="currentView === 'day'" class="p-6">
        <!-- Day Header -->
        <div class="flex items-center justify-between mb-6">
          <button @click="previousDay" class="p-2 hover:bg-gray-100 rounded-md">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7" />
            </svg>
          </button>
          <div class="flex items-center space-x-4">
            <h3 class="text-xl font-semibold text-gray-900">{{ format(selectedDate, 'EEEE, MMMM d, yyyy') }}</h3>
            <button @click="goToToday" class="px-3 py-1 text-sm bg-primary-600 text-white rounded-md hover:bg-primary-700 transition-colors">
              Today
            </button>
          </div>
          <button @click="nextDay" class="p-2 hover:bg-gray-100 rounded-md">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
            </svg>
          </button>
        </div>

        <!-- Day Grid - Machine Columns -->
        <div class="grid grid-cols-5 gap-4">
          <!-- Time slots column -->
          <div class="text-xs text-gray-500">
            <div class="h-8 flex items-center font-medium text-gray-700 mb-2">Time</div>
            <div v-for="timeSlot in timeSlots" :key="timeSlot.id" class="h-12 flex items-center border-b border-gray-100">
              {{ formatTimeSlot(timeSlot) }}
            </div>
          </div>
          
          <!-- Machine columns -->
          <div
            v-for="machine in machines"
            :key="machine.id"
            class="border border-gray-200 rounded-lg p-2"
          >
            <!-- Machine header -->
            <div class="text-sm font-medium text-gray-700 mb-2 text-center border-b border-gray-100 pb-2">
              {{ machine.name }}
            </div>
            
            <!-- Time slots for this machine -->
            <div class="space-y-1">
              <div
                v-for="timeSlot in timeSlots"
                :key="timeSlot.id"
                class="h-12 border border-gray-200 rounded p-2 cursor-pointer hover:bg-gray-50"
                @click="handleMachineSlotClick(selectedDate, timeSlot, machine)"
              >
                <!-- Check if this specific machine is booked for this time slot -->
                <div
                  v-if="getReservationForMachineDateAndTimeSlot(machine, selectedDate, timeSlot)"
                  :class="getReservationClass(getReservationForMachineDateAndTimeSlot(machine, selectedDate, timeSlot))"
                  class="text-xs p-1 rounded truncate cursor-pointer hover:opacity-80 h-full flex items-center justify-center"
                  @click.stop="handleReservationClick(getReservationForMachineDateAndTimeSlot(machine, selectedDate, timeSlot))"
                >
                  {{ getReservationForMachineDateAndTimeSlot(machine, selectedDate, timeSlot).user.first_name }}
                </div>
                <!-- Show user's own reservation for this time slot (different machine) -->
                <div
                  v-else-if="getUserReservationForDateAndTimeSlot(selectedDate, timeSlot)"
                  class="text-xs text-blue-600 bg-blue-50 border border-blue-200 rounded p-1 text-center h-full flex items-center justify-center"
                >
                  Your booking
                </div>
                <!-- Show available if no conflicts -->
                <div
                  v-else
                  class="text-xs text-green-600 bg-green-50 border border-green-200 rounded p-1 text-center h-full flex items-center justify-center"
                >
                  Available
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Legend -->
    <div class="mt-6 flex flex-wrap items-center justify-center space-x-6">
      <div class="flex items-center">
        <div class="w-4 h-4 bg-green-200 border border-green-300 rounded mr-2"></div>
        <span class="text-sm text-gray-600">Available</span>
      </div>
      <div class="flex items-center">
        <div class="w-4 h-4 bg-red-200 border border-red-300 rounded mr-2"></div>
        <span class="text-sm text-gray-600">Booked by Others</span>
      </div>
      <div class="flex items-center">
        <div class="w-4 h-4 bg-yellow-200 border border-yellow-300 rounded mr-2"></div>
        <span class="text-sm text-gray-600">Your Reservation</span>
      </div>
      <div class="flex items-center">
        <div class="w-4 h-4 bg-blue-200 border border-blue-300 rounded mr-2"></div>
        <span class="text-sm text-gray-600">You have another booking</span>
      </div>
    </div>

    <!-- Booking Modal -->
    <div v-if="showBookingModal" class="fixed inset-0 bg-gray-600 bg-opacity-50 overflow-y-auto h-full w-full z-50">
      <div class="relative top-20 mx-auto p-5 border w-96 shadow-lg rounded-md bg-white">
        <div class="mt-3">
          <h3 class="text-lg font-medium text-gray-900 mb-4">Book Gym Slot</h3>
          
          <div class="mb-4">
            <p class="text-sm text-gray-600">
              <strong>Date:</strong> {{ format(bookingDate, 'EEEE, MMMM d, yyyy') }}
            </p>
            <p class="text-sm text-gray-600" v-if="bookingTimeSlot">
              <strong>Time Slot:</strong> {{ formatTimeSlot(bookingTimeSlot) }} (45 minutes)
            </p>
            <p class="text-sm text-gray-600" v-else>
              <strong>Time Slot:</strong> Please select a specific 45-minute slot
            </p>
          </div>

          <div class="mb-4">
            <label class="block text-sm font-medium text-gray-700 mb-2">Select Machine:</label>
            <select 
              v-model="selectedMachineId" 
              :disabled="selectedMachineId !== null"
              class="w-full border border-gray-300 rounded-md px-3 py-2 focus:outline-none focus:ring-2 focus:ring-primary-500 disabled:bg-gray-100 disabled:cursor-not-allowed"
            >
              <option value="">Choose a machine...</option>
              <option v-for="machine in availableMachines" :key="machine.id" :value="machine.id">
                {{ machine.name }} ({{ machine.machine_type }})
              </option>
            </select>
            <p v-if="selectedMachineId" class="text-xs text-gray-500 mt-1">
              Machine pre-selected from calendar
            </p>
          </div>

          <div class="flex justify-end space-x-3">
            <button
              @click="closeBookingModal"
              class="px-4 py-2 text-sm font-medium text-gray-700 bg-gray-100 border border-gray-300 rounded-md hover:bg-gray-200 focus:outline-none focus:ring-2 focus:ring-gray-500"
            >
              Cancel
            </button>
            <button
              @click="confirmBooking"
              :disabled="!selectedMachineId || isBooking"
              class="px-4 py-2 text-sm font-medium text-white bg-primary-600 border border-transparent rounded-md hover:bg-primary-700 focus:outline-none focus:ring-2 focus:ring-primary-500 disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {{ isBooking ? 'Booking...' : 'Book Slot' }}
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, watch } from 'vue'
import { useReservationsStore } from '@/stores/reservations'
import { useAuthStore } from '@/stores/auth'
import { format, startOfWeek, endOfWeek, startOfMonth, endOfMonth, eachDayOfInterval, addDays, isSameDay, isSameMonth } from 'date-fns'

const reservationsStore = useReservationsStore()
const authStore = useAuthStore()

// Reactive state
const isLoading = ref(false)
const error = ref<string | null>(null)
const currentView = ref('week')
const selectedDate = ref(new Date())
const selectedMachine = ref<any>(null)

// Booking modal state
const showBookingModal = ref(false)
const bookingDate = ref<Date>(new Date())
const bookingTimeSlot = ref<any>(null)
const selectedMachineId = ref<number | null>(null)
const isBooking = ref(false)

// Week days
const weekDays = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

// Computed properties
const timeSlots = computed(() => reservationsStore.timeSlots)
const machines = computed(() => reservationsStore.machines)
const reservations = computed(() => reservationsStore.calendarData?.reservations || [])

const monthDates = computed(() => {
  const start = startOfMonth(selectedDate.value)
  const end = endOfMonth(selectedDate.value)
  const startOfWeekDate = startOfWeek(start, { weekStartsOn: 1 })
  const endOfWeekDate = endOfWeek(end, { weekStartsOn: 1 })
  return eachDayOfInterval({ start: startOfWeekDate, end: endOfWeekDate })
})

const weekDates = computed(() => {
  const start = startOfWeek(selectedDate.value, { weekStartsOn: 1 })
  return Array.from({ length: 7 }, (_, i) => addDays(start, i))
})

const availableMachines = computed(() => {
  return machines.value.filter(machine => machine.is_active)
})

// Helper functions
function formatTimeSlot(timeSlot: any) {
  // Format time to show 45-minute slots more clearly
  const startTime = timeSlot.start_time.substring(0, 5) // Remove seconds
  const endTime = timeSlot.end_time.substring(0, 5) // Remove seconds
  return `${startTime} - ${endTime}`
}

function isCurrentMonth(date: Date) {
  return isSameMonth(date, selectedDate.value)
}

function formatWeekRange() {
  const start = startOfWeek(selectedDate.value, { weekStartsOn: 1 })
  const end = endOfWeek(selectedDate.value, { weekStartsOn: 1 })
  return `${format(start, 'MMM d')} - ${format(end, 'MMM d, yyyy')}`
}

function getReservationsForDate(date: Date) {
  return reservations.value.filter((reservation: any) => 
    isSameDay(new Date(reservation.date), date)
  )
}

function getReservationsForDateAndTimeSlot(date: Date, timeSlot: any) {
  return reservations.value.filter((reservation: any) => 
    isSameDay(new Date(reservation.date), date) && 
    reservation.time_slot.id === timeSlot.id
  )
}

function getReservationForMachineDateAndTimeSlot(machine: any, date: Date, timeSlot: any) {
  return reservations.value.find((reservation: any) => 
    isSameDay(new Date(reservation.date), date) && 
    reservation.time_slot.id === timeSlot.id &&
    reservation.machine.id === machine.id
  )
}

function getUserReservationForDateAndTimeSlot(date: Date, timeSlot: any) {
  if (!authStore.isAuthenticated || !authStore.user) return null
  
  return reservations.value.find((reservation: any) => 
    isSameDay(new Date(reservation.date), date) && 
    reservation.time_slot.id === timeSlot.id &&
    reservation.user.id === authStore.user.id
  )
}

function isMachineAvailableForUser(machine: any, date: Date, timeSlot: any) {
  // Check if this specific machine is already booked
  const machineReservation = getReservationForMachineDateAndTimeSlot(machine, date, timeSlot)
  if (machineReservation) return false
  
  // Check if user already has a reservation for this time slot (any machine)
  const userReservation = getUserReservationForDateAndTimeSlot(date, timeSlot)
  if (userReservation) return false
  
  return true
}

function getReservationClass(reservation: any) {
  const isUserReservation = authStore.isAuthenticated && 
    reservation.user.id === authStore.user?.id
  
  if (isUserReservation) {
    return 'bg-yellow-200 border border-yellow-300 text-yellow-800'
  } else {
    return 'bg-red-200 border border-red-300 text-red-800'
  }
}

// Navigation functions
function previousMonth() {
  selectedDate.value = addDays(selectedDate.value, -30)
}

function nextMonth() {
  selectedDate.value = addDays(selectedDate.value, 30)
}

function previousWeek() {
  selectedDate.value = addDays(selectedDate.value, -7)
}

function nextWeek() {
  selectedDate.value = addDays(selectedDate.value, 7)
}

function previousDay() {
  selectedDate.value = addDays(selectedDate.value, -1)
}

function nextDay() {
  selectedDate.value = addDays(selectedDate.value, 1)
}

function goToToday() {
  selectedDate.value = new Date()
}

// Event handlers
function handleDateClick(date: Date) {
  if (!authStore.isAuthenticated) {
    window.location.href = '/login'
    return
  }
  
  // For date clicks, we'll show a general booking modal
  // User can select time slot and machine
  openBookingModal(date, null)
}

function handleSlotClick(date: Date, timeSlot: any) {
  if (!authStore.isAuthenticated) {
    window.location.href = '/login'
    return
  }
  
  // Check if slot is already booked
  const existingReservations = getReservationsForDateAndTimeSlot(date, timeSlot)
  if (existingReservations.length > 0) {
    // Slot is booked, show reservation details
    console.log('Slot is already booked:', existingReservations)
    return
  }
  
  // Slot is available, show booking modal
  openBookingModal(date, timeSlot)
}

function handleMachineSlotClick(date: Date, timeSlot: any, machine: any) {
  if (!authStore.isAuthenticated) {
    window.location.href = '/login'
    return
  }
  
  // Check if this specific machine is already booked for this slot
  const existingReservation = getReservationForMachineDateAndTimeSlot(machine, date, timeSlot)
  if (existingReservation) {
    // This specific machine is booked, show reservation details
    console.log('This machine is already booked:', existingReservation)
    return
  }
  
  // Check if user already has a reservation for this time slot
  const userReservation = getUserReservationForDateAndTimeSlot(date, timeSlot)
  if (userReservation) {
    // User already has a reservation for this time slot
    console.log('You already have a reservation for this time slot:', userReservation)
    return
  }
  
  // This specific machine is available for this user, show booking modal with machine pre-selected
  openBookingModal(date, timeSlot, machine)
}

function handleReservationClick(reservation: any) {
  console.log('Reservation clicked:', reservation)
  // TODO: Show reservation details modal
}

// Booking modal functions
function openBookingModal(date: Date, timeSlot: any, preSelectedMachine?: any) {
  bookingDate.value = date
  bookingTimeSlot.value = timeSlot
  selectedMachineId.value = preSelectedMachine ? preSelectedMachine.id : null
  showBookingModal.value = true
}

function closeBookingModal() {
  showBookingModal.value = false
  bookingDate.value = new Date()
  bookingTimeSlot.value = null
  selectedMachineId.value = null
  isBooking.value = false
}

async function confirmBooking() {
  if (!selectedMachineId.value || !bookingTimeSlot.value) {
    return
  }
  
  isBooking.value = true
  
  try {
    await reservationsStore.createReservation(
      selectedMachineId.value,
      bookingTimeSlot.value.id,
      format(bookingDate.value, 'yyyy-MM-dd')
    )
    
    // Refresh calendar data
    await loadCalendarData()
    
    // Close modal
    closeBookingModal()
    
    console.log('Reservation created successfully!')
  } catch (err: any) {
    console.error('Failed to create reservation:', err)
    error.value = err.response?.data?.message || 'Failed to create reservation'
  } finally {
    isBooking.value = false
  }
}

// Load calendar data
async function loadCalendarData() {
  isLoading.value = true
  error.value = null
  
  try {
    console.log('Loading calendar data...')
    await reservationsStore.fetchMachines()
    await reservationsStore.fetchTimeSlots()
    
    // Get current week for initial load
    const now = new Date()
    const startOfCurrentWeek = startOfWeek(now, { weekStartsOn: 1 })
    const endOfCurrentWeek = endOfWeek(now, { weekStartsOn: 1 })
    
    await reservationsStore.fetchCalendarData(
      format(startOfCurrentWeek, 'yyyy-MM-dd'),
      format(endOfCurrentWeek, 'yyyy-MM-dd')
    )
    
    console.log('Calendar data loaded:', reservationsStore.calendarData)
  } catch (err: any) {
    console.error('Failed to load calendar data:', err)
    error.value = err.response?.data?.message || 'Failed to load calendar data'
  } finally {
    isLoading.value = false
  }
}

// Watch for authentication changes
watch(() => authStore.isAuthenticated, () => {
  // Refresh data when authentication changes
  loadCalendarData()
})

onMounted(async () => {
  await loadCalendarData()
  // Set first machine as selected for week view
  if (machines.value.length > 0) {
    selectedMachine.value = machines.value[0]
  }
})

// Watch for machines changes to set default selected machine
watch(machines, (newMachines) => {
  if (newMachines.length > 0 && !selectedMachine.value) {
    selectedMachine.value = newMachines[0]
  }
})
</script>

<style scoped>
.gym-calendar-container {
  @apply w-full;
}

/* Custom styles for the calendar */
.min-h-\[120px\] {
  min-height: 120px;
}

.h-8 {
  height: 2rem;
}

.h-12 {
  height: 3rem;
}
</style>