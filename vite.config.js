import { defineConfig } from 'vite'

export default defineConfig({
  base: './',
  server: {
    fs: {
      deny: [
        '.env',
        '.env.*',
        '*.{crt,pem,key}',
        '**/.git/**',
        '**/.private/**',
        '**/references/private/**',
        '**/buildings/**/field-photos/**',
        '**/buildings/inbox/**',
      ],
    },
  },
  build: {
    rollupOptions: {
      output: {
        // Keep the immutable 3D engine separate from our loader and scene code.
        manualChunks(id) {
          if (id.includes('/three/build/three.core.js')) return 'math'
          if (id.includes('/three/build/three.module.js')) return 'webgl'
        },
      },
    },
  },
})
