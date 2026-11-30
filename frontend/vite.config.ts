
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  preview: {
    allowedHosts: [
      'delightful-bravery-production-f152cf93.up.railway.app',
      '.up.railway.app'
    ]
  }
})
