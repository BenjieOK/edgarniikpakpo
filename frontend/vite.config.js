import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  // Built asset URLs are emitted as /static/... so Django's STATIC_URL
  // serves them directly out of frontend/dist once STATICFILES_DIRS picks
  // the build up (see config/settings.py).
  base: '/static/',
  server: {
    // Lets `npm run dev` hit the Django API on :8000 without CORS setup.
    proxy: {
      '/api': 'http://127.0.0.1:8000',
      '/media': 'http://127.0.0.1:8000',
    },
  },
})
