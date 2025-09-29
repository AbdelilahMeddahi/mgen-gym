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
            <template v-if="authStore.isAuthenticated">
              <router-link
                to="/reservations"
                class="text-gray-600 hover:text-gray-900 px-3 py-2 rounded-md text-sm font-medium"
              >
                My Reservations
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
                Logout
              </button>
            </template>
            <template v-else>
              <router-link
                to="/login"
                class="btn-primary"
              >
                {{ $t('nav.login') }}
              </router-link>
            </template>
            <LanguageSwitcher />
          </div>
        </div>
      </div>
    </header>

    <!-- Main Content -->
    <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <!-- Gym Calendar Component -->
      <GymCalendar />
    </main>
  </div>
</template>

<script setup lang="ts">
import { useAuthStore } from '@/stores/auth'
import GymCalendar from '@/components/GymCalendar.vue'
import LanguageSwitcher from '@/components/LanguageSwitcher.vue'

const authStore = useAuthStore()
</script>