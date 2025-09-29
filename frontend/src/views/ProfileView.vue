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
              {{ $t('home.title') }}
            </router-link>
          </div>
          <div class="flex items-center space-x-4">
            <router-link
              to="/calendar"
              class="text-gray-600 hover:text-gray-900 px-3 py-2 rounded-md text-sm font-medium"
            >
              {{ $t('nav.calendar') }}
            </router-link>
            <router-link
              to="/reservations"
              class="text-gray-600 hover:text-gray-900 px-3 py-2 rounded-md text-sm font-medium"
            >
              {{ $t('nav.reservations') }}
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
      <!-- Profile Header -->
      <div class="bg-white rounded-lg shadow-sm border border-gray-200 p-6 mb-8">
        <div class="flex items-center space-x-4">
          <div class="w-16 h-16 bg-primary-100 rounded-full flex items-center justify-center">
            <span class="text-2xl font-bold text-primary-600">
              {{ userInitials }}
            </span>
          </div>
          <div>
            <h1 class="text-2xl font-bold text-gray-900">
              {{ profileData?.user?.first_name }} {{ profileData?.user?.last_name }}
            </h1>
            <p class="text-gray-600">{{ profileData?.user?.email }}</p>
            <p class="text-sm text-gray-500">
              {{ $t('profile.member_since') }} {{ formatDate(profileData?.user?.date_joined) }}
            </p>
          </div>
        </div>
      </div>

      <!-- Loading State -->
      <div v-if="isLoading" class="flex items-center justify-center py-12">
        <div class="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-600"></div>
      </div>

      <!-- Error State -->
      <div v-else-if="error" class="bg-red-50 border border-red-200 rounded-md p-4 mb-8">
        <p class="text-red-800">{{ error }}</p>
      </div>

      <!-- Profile Content -->
      <div v-else-if="profileData" class="space-y-8">
        <!-- Statistics Overview -->
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          <div class="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
            <div class="flex items-center">
              <div class="w-12 h-12 bg-primary-100 rounded-lg flex items-center justify-center">
                <svg class="w-6 h-6 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v10a2 2 0 002 2h8a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
                </svg>
              </div>
              <div class="ml-4">
                <p class='text-sm font-medium text-gray-600'>{{ $t('profile.statistics.total_sessions') }}</p>
                <p class="text-2xl font-bold text-gray-900">{{ profileData.statistics.total_sessions }}</p>
              </div>
            </div>
          </div>

          <div class="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
            <div class="flex items-center">
              <div class="w-12 h-12 bg-green-100 rounded-lg flex items-center justify-center">
                <svg class="w-6 h-6 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
              </div>
              <div class="ml-4">
                <p class='text-sm font-medium text-gray-600'>{{ $t('profile.statistics.this_month') }}</p>
                <p class="text-2xl font-bold text-gray-900">{{ profileData.statistics.monthly_sessions }}</p>
              </div>
            </div>
          </div>

          <div class="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
            <div class="flex items-center">
              <div class="w-12 h-12 bg-blue-100 rounded-lg flex items-center justify-center">
                <svg class="w-6 h-6 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
                </svg>
              </div>
              <div class="ml-4">
                <p class='text-sm font-medium text-gray-600'>{{ $t('profile.statistics.upcoming') }}</p>
                <p class="text-2xl font-bold text-gray-900">{{ profileData.statistics.upcoming_reservations }}</p>
              </div>
            </div>
          </div>

          <div class="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
            <div class="flex items-center">
              <div class="w-12 h-12 bg-yellow-100 rounded-lg flex items-center justify-center">
                <svg class="w-6 h-6 text-yellow-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6" />
                </svg>
              </div>
              <div class="ml-4">
                <p class='text-sm font-medium text-gray-600'>{{ $t('profile.statistics.recent') }}</p>
                <p class="text-2xl font-bold text-gray-900">{{ profileData.statistics.recent_sessions }}</p>
              </div>
            </div>
          </div>
        </div>

        <!-- Machine Usage -->
        <div class="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
          <h2 class="text-xl font-bold text-gray-900 mb-6">{{ $t('profile.machine_usage.title') }}</h2>
          <div v-if="Object.keys(profileData.statistics.machine_stats).length === 0" class="text-center py-8">
            <p class="text-gray-500">{{ $t('profile.machine_usage.no_data') }}</p>
          </div>
          <div v-else class="space-y-4">
            <div
              v-for="(count, machineType) in profileData.statistics.machine_stats"
              :key="machineType"
              class="flex items-center justify-between p-4 bg-gray-50 rounded-lg"
            >
              <div class="flex items-center space-x-3">
                <div class="w-8 h-8 bg-primary-100 rounded-lg flex items-center justify-center">
                  <span class="text-sm font-bold text-primary-600">{{ getMachineIcon(machineType) }}</span>
                </div>
                <span class="font-medium text-gray-900 capitalize">{{ machineType }}</span>
              </div>
              <span class="text-lg font-bold text-gray-900">{{ count }} sessions</span>
            </div>
          </div>
        </div>

        <!-- Time Slot Preferences -->
        <div class="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
          <h2 class="text-xl font-bold text-gray-900 mb-6">Time Slot Preferences</h2>
          <div v-if="Object.keys(profileData.statistics.time_slot_stats).length === 0" class="text-center py-8">
            <p class="text-gray-500">No time slot data available</p>
          </div>
          <div v-else class="space-y-4">
            <div
              v-for="(count, timeSlot) in profileData.statistics.time_slot_stats"
              :key="timeSlot"
              class="flex items-center justify-between p-4 bg-gray-50 rounded-lg"
            >
              <div class="flex items-center space-x-3">
                <div class="w-8 h-8 bg-green-100 rounded-lg flex items-center justify-center">
                  <svg class="w-4 h-4 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                  </svg>
                </div>
                <span class="font-medium text-gray-900">{{ formatTimeSlotName(timeSlot) }}</span>
              </div>
              <span class="text-lg font-bold text-gray-900">{{ count }} sessions</span>
            </div>
          </div>
        </div>

        <!-- Insights -->
        <div class="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
          <h2 class="text-xl font-bold text-gray-900 mb-6">Your Fitness Insights</h2>
          <div class="space-y-4">
            <div v-if="profileData.statistics.most_used_machine" class="p-4 bg-blue-50 rounded-lg">
              <h3 class="font-semibold text-blue-900 mb-2">Favorite Machine</h3>
              <p class="text-blue-800">
                You love the <strong>{{ profileData.statistics.most_used_machine[0] }}</strong> 
                with {{ profileData.statistics.most_used_machine[1] }} sessions!
              </p>
            </div>
            
            <div v-if="profileData.statistics.favorite_time_slot" class="p-4 bg-green-50 rounded-lg">
              <h3 class="font-semibold text-green-900 mb-2">Preferred Time</h3>
              <p class="text-green-800">
                You prefer <strong>{{ formatTimeSlotName(profileData.statistics.favorite_time_slot[0]) }}</strong> 
                with {{ profileData.statistics.favorite_time_slot[1] }} sessions!
              </p>
            </div>

            <div v-if="profileData.statistics.total_sessions === 0" class="p-4 bg-yellow-50 rounded-lg">
              <h3 class="font-semibold text-yellow-900 mb-2">Get Started!</h3>
              <p class="text-yellow-800">
                You haven't made any reservations yet. 
                <router-link to="/calendar" class="underline font-medium">Book your first session</router-link> 
                to start your fitness journey!
              </p>
            </div>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { api } from '@/services/api'
import LanguageSwitcher from '@/components/LanguageSwitcher.vue'

const authStore = useAuthStore()

// Reactive state
const profileData = ref(null)
const isLoading = ref(false)
const error = ref<string | null>(null)

// Computed properties
const userInitials = computed(() => {
  if (!profileData.value?.user) return 'U'
  const firstName = profileData.value.user.first_name || ''
  const lastName = profileData.value.user.last_name || ''
  return (firstName.charAt(0) + lastName.charAt(0)).toUpperCase()
})

// Methods
async function fetchProfileData() {
  isLoading.value = true
  error.value = null
  
  try {
    const response = await api.get('/profile/')
    profileData.value = response.data
  } catch (err: any) {
    error.value = err.response?.data?.error || 'Failed to load profile data'
    console.error('Error fetching profile:', err)
  } finally {
    isLoading.value = false
  }
}

function formatDate(dateString: string) {
  if (!dateString) return ''
  return new Date(dateString).toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'long',
    day: 'numeric'
  })
}

function getMachineIcon(machineType: string) {
  const icons: { [key: string]: string } = {
    bicycle: '🚴',
    elliptical: '🏃',
    rowing: '🚣',
    treadmill: '🏃'
  }
  return icons[machineType] || '💪'
}

function formatTimeSlotName(timeSlot: string) {
  const names: { [key: string]: string } = {
    morning_1: 'Morning (7:00-7:45)',
    morning_2: 'Morning (7:45-8:30)',
    morning_3: 'Morning (8:30-9:15)',
    midday_1: 'Midday (11:30-12:15)',
    midday_2: 'Midday (12:15-13:00)',
    midday_3: 'Midday (13:00-13:45)',
    midday_4: 'Midday (13:45-14:30)',
    evening_1: 'Evening (17:00-17:45)',
    evening_2: 'Evening (17:45-18:30)',
    evening_3: 'Evening (18:30-19:15)'
  }
  return names[timeSlot] || timeSlot
}

// Lifecycle
onMounted(() => {
  fetchProfileData()
})
</script>

<style scoped>
/* Add any custom styles here if needed */
</style>
