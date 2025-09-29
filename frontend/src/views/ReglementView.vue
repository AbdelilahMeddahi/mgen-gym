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
    <main class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <!-- Page Header -->
      <div class="text-center mb-8">
        <h1 class="text-4xl font-bold text-gray-900 mb-4">
          {{ $t('reglement.title') }}
        </h1>
        <p class="text-lg text-gray-600">
          {{ $t('reglement.subtitle') }}
        </p>
      </div>

      <!-- Regulations Content -->
      <div class="bg-white rounded-lg shadow-sm border border-gray-200 p-8">
        <div class="prose prose-lg max-w-none">
          <p class="text-gray-700 mb-8">
            {{ $t('reglement.intro') }}
          </p>

          <!-- Section 1: Tenue et hygiène -->
          <div class="mb-8">
            <h2 class="text-2xl font-bold text-gray-900 mb-4 flex items-center">
              <span class="bg-primary-100 text-primary-600 rounded-full w-8 h-8 flex items-center justify-center text-sm font-bold mr-3">1</span>
              {{ $t('reglement.section1.title') }}
            </h2>
            <ul class="space-y-3 text-gray-700">
              <li class="flex items-start">
                <span class="text-primary-600 mr-2">•</span>
                <span>{{ $t('reglement.section1.rule1') }}</span>
              </li>
              <li class="flex items-start">
                <span class="text-primary-600 mr-2">•</span>
                <span>{{ $t('reglement.section1.rule2') }}</span>
              </li>
              <li class="flex items-start">
                <span class="text-primary-600 mr-2">•</span>
                <span>{{ $t('reglement.section1.rule3') }}</span>
              </li>
              <li class="flex items-start">
                <span class="text-primary-600 mr-2">•</span>
                <span>{{ $t('reglement.section1.rule4') }}</span>
              </li>
            </ul>
          </div>

          <!-- Section 2: Utilisation du matériel -->
          <div class="mb-8">
            <h2 class="text-2xl font-bold text-gray-900 mb-4 flex items-center">
              <span class="bg-primary-100 text-primary-600 rounded-full w-8 h-8 flex items-center justify-center text-sm font-bold mr-3">2</span>
              {{ $t('reglement.section2.title') }}
            </h2>
            <ul class="space-y-3 text-gray-700">
              <li class="flex items-start">
                <span class="text-primary-600 mr-2">•</span>
                <span>{{ $t('reglement.section2.rule1') }}</span>
              </li>
              <li class="flex items-start">
                <span class="text-primary-600 mr-2">•</span>
                <span>{{ $t('reglement.section2.rule2') }}</span>
              </li>
              <li class="flex items-start">
                <span class="text-primary-600 mr-2">•</span>
                <span>{{ $t('reglement.section2.rule3') }}</span>
              </li>
              <li class="flex items-start">
                <span class="text-primary-600 mr-2">•</span>
                <span>{{ $t('reglement.section2.rule4') }}</span>
              </li>
            </ul>
          </div>

          <!-- Section 3: Comportement -->
          <div class="mb-8">
            <h2 class="text-2xl font-bold text-gray-900 mb-4 flex items-center">
              <span class="bg-primary-100 text-primary-600 rounded-full w-8 h-8 flex items-center justify-center text-sm font-bold mr-3">3</span>
              {{ $t('reglement.section3.title') }}
            </h2>
            <ul class="space-y-3 text-gray-700">
              <li class="flex items-start">
                <span class="text-primary-600 mr-2">•</span>
                <span>{{ $t('reglement.section3.rule1') }}</span>
              </li>
              <li class="flex items-start">
                <span class="text-primary-600 mr-2">•</span>
                <span>{{ $t('reglement.section3.rule2') }}</span>
              </li>
            </ul>
          </div>

          <!-- Section 4: Sécurité -->
          <div class="mb-8">
            <h2 class="text-2xl font-bold text-gray-900 mb-4 flex items-center">
              <span class="bg-primary-100 text-primary-600 rounded-full w-8 h-8 flex items-center justify-center text-sm font-bold mr-3">4</span>
              {{ $t('reglement.section4.title') }}
            </h2>
            <ul class="space-y-3 text-gray-700">
              <li class="flex items-start">
                <span class="text-primary-600 mr-2">•</span>
                <span>{{ $t('reglement.section4.rule1') }}</span>
              </li>
              <li class="flex items-start">
                <span class="text-primary-600 mr-2">•</span>
                <span>{{ $t('reglement.section4.rule2') }}</span>
              </li>
              <li class="flex items-start">
                <span class="text-primary-600 mr-2">•</span>
                <span>{{ $t('reglement.section4.rule3') }}</span>
              </li>
            </ul>
          </div>

          <!-- Section 5: Horaires -->
          <div class="mb-8">
            <h2 class="text-2xl font-bold text-gray-900 mb-4 flex items-center">
              <span class="bg-primary-100 text-primary-600 rounded-full w-8 h-8 flex items-center justify-center text-sm font-bold mr-3">5</span>
              {{ $t('reglement.section5.title') }}
            </h2>
            <p class="text-gray-700">
              {{ $t('reglement.section5.content') }}
            </p>
          </div>

          <!-- Section 6: Sanctions -->
          <div class="mb-8">
            <h2 class="text-2xl font-bold text-gray-900 mb-4 flex items-center">
              <span class="bg-primary-100 text-primary-600 rounded-full w-8 h-8 flex items-center justify-center text-sm font-bold mr-3">6</span>
              {{ $t('reglement.section6.title') }}
            </h2>
            <p class="text-gray-700 mb-4">
              {{ $t('reglement.section6.intro') }}
            </p>
            <ul class="space-y-3 text-gray-700">
              <li class="flex items-start">
                <span class="text-primary-600 mr-2">•</span>
                <span>{{ $t('reglement.section6.sanction1') }}</span>
              </li>
              <li class="flex items-start">
                <span class="text-primary-600 mr-2">•</span>
                <span>{{ $t('reglement.section6.sanction2') }}</span>
              </li>
            </ul>
          </div>

          <!-- Footer -->
          <div class="mt-12 p-6 bg-gray-50 rounded-lg">
            <p class="text-sm text-gray-600 text-center">
              {{ $t('reglement.footer') }}
            </p>
          </div>
        </div>
      </div>

      <!-- Back to Home -->
      <div class="text-center mt-8">
        <router-link
          to="/"
          class="btn-primary text-lg px-8 py-3"
        >
          {{ $t('common.back') }} {{ $t('nav.home') }}
        </router-link>
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { useAuthStore } from '@/stores/auth'
import LanguageSwitcher from '@/components/LanguageSwitcher.vue'

const authStore = useAuthStore()
</script>

<style scoped>
/* Custom styles for the regulations page */
.prose ul {
  list-style: none;
  padding-left: 0;
}

.prose li {
  margin-bottom: 0.75rem;
}
</style>
