/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        background: "#0b0f17",
        surface: "#111827",
        "surface-raised": "#1a2234",
        "surface-border": "#283548",
        primary: {
          50: '#ecfeff',
          100: '#cffafe',
          500: '#06b6d4',
          600: '#0891b2',
          700: '#0e7490',
        },
        severity: {
          low: '#10b981',      // Green = normal / low
          medium: '#f59e0b',   // Yellow = warning / medium
          high: '#f97316',     // Orange = high
          critical: '#ef4444', // Red = critical
          info: '#3b82f6'      // Blue = informational
        }
      },
      fontFamily: {
        mono: ['JetBrains Mono', 'Fira Code', 'monospace'],
        sans: ['Inter', 'system-ui', '-apple-system', 'sans-serif']
      }
    },
  },
  plugins: [],
}
