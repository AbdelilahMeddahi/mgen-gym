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
            <h1 class="text-2xl font-bold text-gray-900">Gym Reservations</h1>
          </div>
          <div class="flex items-center space-x-4">
            <router-link
              to="/calendar"
              class="text-gray-600 hover:text-gray-900 px-3 py-2 rounded-md text-sm font-medium"
            >
              {{ $t('nav.calendar') }}
            </router-link>
            <router-link
              to="/reglement"
              class="text-gray-600 hover:text-gray-900 px-3 py-2 rounded-md text-sm font-medium"
            >
              {{ $t('nav.reglement') }}
            </router-link>
            <template v-if="authStore.isAuthenticated">
              <router-link
                to="/reservations"
                class="text-gray-600 hover:text-gray-900 px-3 py-2 rounded-md text-sm font-medium"
              >
                {{ $t('nav.reservations') }}
              </router-link>
              <router-link
                to="/profile"
                class="text-gray-600 hover:text-gray-900 px-3 py-2 rounded-md text-sm font-medium"
              >
                {{ $t('nav.profile') }}
              </router-link>
              <button
                @click="authStore.logout"
                class="text-gray-600 hover:text-gray-900 px-3 py-2 rounded-md text-sm font-medium"
              >
                {{ $t('nav.logout') }}
              </button>
            </template>
            <template v-else>
              <router-link
                to="/login"
                class="text-gray-600 hover:text-gray-900 px-3 py-2 rounded-md text-sm font-medium"
              >
                {{ $t('nav.login') }}
              </router-link>
              <router-link
                to="/register"
                class="btn-primary"
              >
                {{ $t('nav.signup') }}
              </router-link>
            </template>
            <LanguageSwitcher />
          </div>
        </div>
      </div>
    </header>

    <!-- Main Content -->
    <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div class="text-center">
        <h2 class="text-4xl font-bold text-gray-900 mb-4">
          {{ $t('home.welcome') }}
        </h2>
        <p class="text-xl text-gray-600 mb-8">
          {{ $t('home.subtitle') }}
        </p>
      </div>

      <!-- Features Grid -->
      <div class="grid grid-cols-1 md:grid-cols-3 gap-8 mt-12">
        <div class="card text-center">
          <div class="w-12 h-12 bg-primary-100 rounded-lg flex items-center justify-center mx-auto mb-4">
            <svg class="w-6 h-6 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
            </svg>
          </div>
          <h3 class="text-lg font-semibold text-gray-900 mb-2">{{ $t('home.features.easy_booking.title') }}</h3>
          <p class="text-gray-600">
            {{ $t('home.features.easy_booking.description') }}
          </p>
        </div>

        <div class="card text-center">
          <div class="w-12 h-12 bg-success-100 rounded-lg flex items-center justify-center mx-auto mb-4">
            <svg class="w-6 h-6 text-success-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
          </div>
          <h3 class="text-lg font-semibold text-gray-900 mb-2">{{ $t('home.features.flexible_scheduling.title') }}</h3>
          <p class="text-gray-600">
            {{ $t('home.features.flexible_scheduling.description') }}
          </p>
        </div>

        <div class="card text-center">
          <div class="w-12 h-12 bg-warning-100 rounded-lg flex items-center justify-center mx-auto mb-4">
            <svg class="w-6 h-6 text-warning-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 17h5l-5 5-5-5h5v-5a7.5 7.5 0 00-15 0v5h5l-5 5-5-5h5v-5a7.5 7.5 0 0115 0v5z" />
            </svg>
          </div>
          <h3 class="text-lg font-semibold text-gray-900 mb-2">{{ $t('home.features.waitlist.title') }}</h3>
          <p class="text-gray-600">
            {{ $t('home.features.waitlist.description') }}
          </p>
        </div>
      </div>

      <!-- Call to Action -->
      <div class="text-center mt-12">
        <div v-if="!authStore.isAuthenticated" class="space-x-4">
          <router-link
            to="/register"
            class="btn-primary text-lg px-8 py-3"
          >
            {{ $t('home.cta.get_started') }}
          </router-link>
          <router-link
            to="/calendar"
            class="btn-secondary text-lg px-8 py-3"
          >
            {{ $t('home.cta.view_slots') }}
          </router-link>
        </div>
        <div v-else>
          <router-link
            to="/calendar"
            class="btn-primary text-lg px-8 py-3"
          >
            {{ $t('home.cta.view_slots') }}
          </router-link>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { useAuthStore } from '@/stores/auth'
import LanguageSwitcher from '@/components/LanguageSwitcher.vue'

const authStore = useAuthStore()
</script>