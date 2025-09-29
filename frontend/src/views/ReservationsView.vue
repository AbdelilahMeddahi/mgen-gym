<template>
  <div class="min-h-screen bg-gray-50">
    <!-- Header -->
    <header class="bg-white shadow-sm border-b border-gray-200">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex justify-between items-center h-16">
          <div class="flex items-center space-x-4">
            <img 
              src="https://www.mgen.fr/themes/custom/mgen_bootstrap_theme/logo.png" 
              alt="MGEN Logo" 
              class="h-10 w-auto"
            />
            <router-link to="/" class="text-2xl font-bold text-gray-900">
              Gym Reservations
            </router-link>
          </div>
          <div class="flex items-center space-x-4">
            <router-link
              to="/calendar"
              class="text-gray-600 hover:text-gray-900 px-3 py-2 rounded-md text-sm font-medium"
            >
              View Calendar
            </router-link>
            <router-link
              to="/profile"
              class="text-gray-600 hover:text-gray-900 px-3 py-2 rounded-md text-sm font-medium"
            >
              Profile
            </router-link>
            <button
              @click="authStore.logout"
              class="text-gray-600 hover:text-gray-900 px-3 py-2 rounded-md text-sm font-medium"
            >
              {{ $t('nav.logout') }}
            </button>
            <LanguageSwitcher />
          </div>
        </div>
      </div>
    </header>

    <!-- Main Content -->
    <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div class="mb-8">
        <h1 class="text-3xl font-bold text-gray-900 mb-4">My Reservations</h1>
        <p class="text-gray-600">
          Manage your gym machine reservations
        </p>
      </div>

      <!-- Loading State -->
      <div v-if="reservationsStore.isLoading" class="text-center py-8">
        <div class="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-600 mx-auto"></div>
        <p class="mt-2 text-gray-600">Loading your reservations...</p>
      </div>

      <!-- Error State -->
      <div v-else-if="reservationsStore.error" class="bg-danger-50 border border-danger-200 rounded-md p-4">
        <div class="flex">
          <div class="flex-shrink-0">
            <svg class="h-5 w-5 text-danger-400" viewBox="0 0 20 20" fill="currentColor">
              <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clip-rule="evenodd" />
            </svg>
          </div>
          <div class="ml-3">
            <h3 class="text-sm font-medium text-danger-800">Error</h3>
            <div class="mt-2 text-sm text-danger-700">
              {{ reservationsStore.error }}
            </div>
          </div>
        </div>
      </div>

      <!-- Empty State -->
      <div v-else-if="reservationsStore.userReservations.length === 0" class="text-center py-12">
        <svg class="mx-auto h-12 w-12 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
        </svg>
        <h3 class="mt-2 text-sm font-medium text-gray-900">No reservations</h3>
        <p class="mt-1 text-sm text-gray-500">Get started by making your first reservation.</p>
        <div class="mt-6">
          <router-link
            to="/calendar"
            class="btn-primary"
          >
            View Available Slots
          </router-link>
        </div>
      </div>

      <!-- Reservations List -->
      <div v-else class="space-y-4">
        <div
          v-for="reservation in reservationsStore.userReservations"
          :key="reservation.id"
          class="card"
        >
          <div class="flex items-center justify-between">
            <div class="flex-1">
              <div class="flex items-center">
                <h3 class="text-lg font-medium text-gray-900">
                  {{ reservation.machine.name }}
                </h3>
                <span class="ml-2 inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-primary-100 text-primary-800">
                  {{ reservation.machine.machine_type }}
                </span>
              </div>
              <div class="mt-2 flex items-center text-sm text-gray-500">
                <svg class="flex-shrink-0 mr-1.5 h-4 w-4 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
                </svg>
                {{ formatDate(reservation.date) }}
              </div>
              <div class="mt-1 flex items-center text-sm text-gray-500">
                <svg class="flex-shrink-0 mr-1.5 h-4 w-4 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
                {{ formatTimeSlot(reservation.time_slot) }}
              </div>
            </div>
            <div class="flex items-center space-x-2">
              <button
                @click="editReservation(reservation)"
                class="btn-secondary text-sm"
              >
                Edit
              </button>
              <button
                @click="deleteReservation(reservation.id)"
                class="btn-danger text-sm"
              >
                Cancel
              </button>
            </div>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { onMounted } from 'vue'
import { useReservationsStore } from '@/stores/reservations'
import { useAuthStore } from '@/stores/auth'
import { format } from 'date-fns'
import LanguageSwitcher from '@/components/LanguageSwitcher.vue'

const reservationsStore = useReservationsStore()
const authStore = useAuthStore()

function formatDate(dateString: string) {
  return format(new Date(dateString), 'EEEE, MMMM d, yyyy')
}

function formatTimeSlot(timeSlot: any) {
  return `${timeSlot.start_time} - ${timeSlot.end_time}`
}

function editReservation(reservation: any) {
  // TODO: Implement edit functionality
  console.log('Edit reservation:', reservation)
}

async function deleteReservation(id: number) {
  if (confirm('Are you sure you want to cancel this reservation?')) {
    try {
      await reservationsStore.deleteReservation(id)
    } catch (error) {
      console.error('Failed to delete reservation:', error)
    }
  }
}

onMounted(async () => {
  try {
    await reservationsStore.fetchUserReservations()
  } catch (error) {
    console.error('Failed to load reservations:', error)
  }
})
</script>
