import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// Vite configuration
// WHY: Vite is a modern build tool - much faster than traditional webpack
// HOW: It bundles React code and provides hot-reload during development

export default defineConfig({
  plugins: [react()],
  server: {
    port: 3000, // Run frontend on port 3000
    proxy: {
      // Proxy API requests to backend
      // WHY: Avoids CORS issues during development
      "/api": {
        target: "http://localhost:5000",
        changeOrigin: true,
      },
    },
  },
});
