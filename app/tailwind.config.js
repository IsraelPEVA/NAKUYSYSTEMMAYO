/** @type {import('tailwindcss').Config} */
module.exports = {
  presets: [require('nativewind/preset')],
  content: ["./app/**/*.{js,jsx,ts,tsx}", "./global.css"],
  theme: {
    extend: {
      colors: {
        fondo: '#0d0d0d',
        surface: '#1a1a1a',
        primary: '#00e5ff',
        secondary: '#3730a3',
        verde: '#00e676',
        rojo: '#ff3d57',
        card: 'rgba(26, 26, 26, 0.8)',
      },
    },
  },
  plugins: [],
  darkMode: 'class',
};
