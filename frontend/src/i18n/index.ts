import { createI18n } from 'vue-i18n'
import fr from './locales/fr.json'
import en from './locales/en.json'

// Get saved language from localStorage or default to French
const savedLanguage = localStorage.getItem('gym-language') || 'fr'

export const i18n = createI18n({
  legacy: false,
  locale: savedLanguage,
  fallbackLocale: 'fr',
  globalInjection: true,
  messages: {
    fr,
    en
  }
})

export default i18n
