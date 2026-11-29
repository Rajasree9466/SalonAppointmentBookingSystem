
<script setup>
import { ref, onMounted } from 'vue'
import api from '../api'

const appointments = ref([])
const error = ref('')
const loading = ref(true)

onMounted(async () => {
  try {
    const response = await api.get('/appointments', {
      headers: {
        Authorization: `Bearer ${localStorage.getItem('token')}`
      }
    })

    appointments.value = response.data
  } catch (err) {
    error.value = err.response?.data?.error ||
      'Unable to load appointments.'
  } finally {
    loading.value = false
  }
})
</script>

<template>
  <div class="container py-4">
    <div class="card shadow p-4">
      <h2 class="text-center mb-4">
        My Appointments 🌙
      </h2>

      <p v-if="loading" class="text-center">
        Loading appointments...
      </p>

      <p v-else-if="error" class="text-danger text-center">
        {{ error }}
      </p>

      <div v-else-if="appointments.length === 0"
           class="text-center">
        No appointments found.
      </div>

      <div v-else class="table-responsive">
        <table class="table table-bordered">
          <thead>
            <tr>
              <th>Date</th>
              <th>Time</th>
              <th>Status</th>
            </tr>
          </thead>

          <tbody>
            <tr v-for="appointment in appointments"
                :key="appointment.id">
              <td>{{ appointment.date }}</td>
              <td>{{ appointment.time }}</td>
              <td>{{ appointment.status }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>
