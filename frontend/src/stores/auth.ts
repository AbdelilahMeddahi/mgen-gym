import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { api } from '@/services/api'
import type { User } from '@/types/user'

export const useAuthStore = defineStore('auth', () => {
  const user = ref<User | null>(null)
  const isLoading = ref(false)
  const error = ref<string | null>(null)

  const isAuthenticated = computed(() => !!user.value)
  const isAdmin = computed(() => user.value?.is_staff || false)

  async function register(username: string, email: string, password: string, first_name: string = '', last_name: string = '') {
    isLoading.value = true
    error.value = null
    
    try {
      const response = await api.post('/auth/register/', { 
        username, 
        email, 
        password, 
        first_name, 
        last_name 
      })
      user.value = response.data.user
      localStorage.setItem('auth_token', response.data.token)
      api.defaults.headers.common['Authorization'] = `Token ${response.data.token}`
    } catch (err: any) {
      error.value = err.response?.data?.message || 'Registration failed'
      throw err
    } finally {
      isLoading.value = false
    }
  }

  async function login(username: string, password: string) {
    isLoading.value = true
    error.value = null
    
    try {
      const response = await api.post('/auth/login/', { username, password })
      user.value = response.data.user
      localStorage.setItem('auth_token', response.data.token)
      api.defaults.headers.common['Authorization'] = `Token ${response.data.token}`
    } catch (err: any) {
      error.value = err.response?.data?.message || 'Login failed'
      throw err
    } finally {
      isLoading.value = false
    }
  }

  async function logout() {
    try {
      await api.post('/auth/logout/')
    } catch (err) {
      // Ignore logout errors
    } finally {
      user.value = null
      localStorage.removeItem('auth_token')
      delete api.defaults.headers.common['Authorization']
    }
  }

  async function initializeAuth() {
    const token = localStorage.getItem('auth_token')
    if (token) {
      api.defaults.headers.common['Authorization'] = `Token ${token}`
      try {
        const response = await api.get('/auth/me/')
        user.value = response.data
      } catch (err) {
        // Token is invalid, clear it
        localStorage.removeItem('auth_token')
        delete api.defaults.headers.common['Authorization']
      }
    }
  }

  return {
    user,
    isLoading,
    error,
    isAuthenticated,
    isAdmin,
    register,
    login,
    logout,
    initializeAuth,
  }
})