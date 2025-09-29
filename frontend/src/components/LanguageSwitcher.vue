<template>
  <div class="relative">
    <button
      @click="toggleDropdown"
      class="flex items-center space-x-2 px-3 py-2 text-sm font-medium text-gray-600 hover:text-gray-900 rounded-md hover:bg-gray-50"
    >
      <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 5h12M9 3v2m0 14v2m-6-4h12M9 3h6M9 21h6" />
      </svg>
      <span>{{ currentLanguage }}</span>
      <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7" />
      </svg>
    </button>

    <!-- Dropdown -->
    <div
      v-if="isOpen"
      class="absolute right-0 mt-2 w-48 bg-white rounded-md shadow-lg border border-gray-200 z-50"
    >
      <div class="py-1">
        <button
          @click="changeLanguage('fr')"
          :class="[
            'w-full text-left px-4 py-2 text-sm hover:bg-gray-100 flex items-center space-x-2',
            currentLocale === 'fr' ? 'bg-blue-50 text-blue-700' : 'text-gray-700'
          ]"
        >
          <span class="text-lg">🇫🇷</span>
          <span>Français</span>
          <svg v-if="currentLocale === 'fr'" class="w-4 h-4 ml-auto" fill="currentColor" viewBox="0 0 20 20">
            <path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd" />
          </svg>
        </button>
        <button
          @click="changeLanguage('en')"
          :class="[
            'w-full text-left px-4 py-2 text-sm hover:bg-gray-100 flex items-center space-x-2',
            currentLocale === 'en' ? 'bg-blue-50 text-blue-700' : 'text-gray-700'
          ]"
        >
          <span class="text-lg">🇬🇧</span>
          <span>English</span>
          <svg v-if="currentLocale === 'en'" class="w-4 h-4 ml-auto" fill="currentColor" viewBox="0 0 20 20">
            <path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd" />
          </svg>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useI18n } from 'vue-i18n'

const { locale } = useI18n()
const isOpen = ref(false)

const currentLocale = computed(() => locale.value)
const currentLanguage = computed(() => {
  return currentLocale.value === 'fr' ? 'Français' : 'English'
})

function toggleDropdown() {
  isOpen.value = !isOpen.value
}

function changeLanguage(lang: string) {
  locale.value = lang
  localStorage.setItem('gym-language', lang)
  isOpen.value = false
}

// Close dropdown when clicking outside
function handleClickOutside(event: Event) {
  const target = event.target as HTMLElement
  if (!target.closest('.relative')) {
    isOpen.value = false
  }
}

onMounted(() => {
  document.addEventListener('click', handleClickOutside)
})

onUnmounted(() => {
  document.removeEventListener('click', handleClickOutside)
})
</script>
