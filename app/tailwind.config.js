/** @type {import('tailwindcss').Config} */
module.exports = {
  presets: [require('nativewind/preset')],
  content: ["./app/**/*.{js,jsx,ts,tsx}", "./global.css"],
  theme: {
    extend: {
      colors: {
        fondo: '#0d0d0d',
        azul: '#29b6f6',
        verde: '#00e676',
        rojo: '#ff3d57',
        // Add more from theme.py
      },
    },
  },
  plugins: [],
  darkMode: 'class',
};
