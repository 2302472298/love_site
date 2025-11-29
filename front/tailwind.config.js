/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        'primary': '#ff007f',
        'secondary': '#00f0ff',
        'accent': '#ffaa00',
        'dark': '#121212',
        'space-black': '#0a0a16',
        'space-gradient': 'linear-gradient(135deg, #0a0a16 0%, #1a1a2e 100%)',
        'space-purple': '#8a2be2',
        'light': '#f8f9fa'
      },
      fontFamily: {
        'orbitron': ['Orbitron', 'sans-serif'],
        'inter': ['Inter', 'sans-serif']
      },
      animation: {
        'pulse-slow': 'pulse 3s cubic-bezier(0.4, 0, 0.6, 1) infinite',
        'float': 'float 6s ease-in-out infinite',
        'glow': 'glow 2s ease-in-out infinite alternate'
      },
      keyframes: {
        float: {
          '0%, 100%': { transform: 'translateY(0)' },
          '50%': { transform: 'translateY(-10px)' }
        },
        glow: {
          '0%': { boxShadow: '0 0 5px rgba(255, 0, 127, 0.5)' },
          '100%': { boxShadow: '0 0 20px rgba(255, 0, 127, 0.8), 0 0 30px rgba(255, 0, 127, 0.6)' }
        }
      }
    },
  },
  plugins: [],
}