/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,jsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: '#3c3d9e',
        success: '#2c9673',
        warning: '#F59E0B',
        danger: '#F43F5E',
      },
    },
  },
  plugins: [],
}
