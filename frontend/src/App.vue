<script setup>
import { ref } from 'vue'
import Auth from './Auth.vue'
import Booking from './Booking.vue'
import MyAppointments from './pages/MyAppointments.vue'
import ManagerDashboard from './pages/ManagerDashboard.vue'

const user = ref(null)

function handleAuthentication(data) {
  user.value = data.user
}

function logout() {
  localStorage.removeItem('token')
  user.value = null
}
</script>

<template>
  <div>
    <Auth
      v-if="!user"
      @authenticated="handleAuthentication"
    />

    <div v-else>
      <div class="container text-center pt-4">
        <h2>Welcome to Glow Like Moon Salon 🌙</h2>
        <p>Hello, {{ user.name }}!</p>

        <button
          class="btn btn-danger mb-3"
          @click="logout"
        >
          Logout
        </button>
      </div>

      <!-- Customer Dashboard -->
      <div v-if="user.role === 'customer'">
        <Booking />
        <MyAppointments />
      </div>

      <!-- Manager Dashboard -->
      <ManagerDashboard v-else />
    </div>
  </div>
</template>