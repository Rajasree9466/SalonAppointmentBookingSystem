
<script setup>
import { ref, computed, onMounted } from 'vue'
import api from '../api'

const appointments = ref([])
const loading = ref(true)
const error = ref('')
const message = ref('')

const searchText = ref('')
const selectedDate = ref('')
const selectedStylist = ref('')
const activeTab = ref('All')

const today = new Date().toISOString().split('T')[0]

onMounted(async () => {
  await loadAppointments()
})

async function loadAppointments() {
  loading.value = true
  error.value = ''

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
}

const todayCount = computed(() =>
  appointments.value.filter(a => a.date === today).length
)

const upcomingCount = computed(() =>
  appointments.value.filter(a =>
    a.date >= today && a.status === 'Confirmed'
  ).length
)

const completedCount = computed(() =>
  appointments.value.filter(a => a.status === 'Completed').length
)

const cancelledCount = computed(() =>
  appointments.value.filter(a => a.status === 'Cancelled').length
)

const stylistOptions = computed(() => {
  return [...new Set(
    appointments.value
      .map(a => a.stylist_name)
      .filter(name => name && name !== 'N/A')
  )]
})

const filteredAppointments = computed(() => {
  return appointments.value.filter(appointment => {
    const search = searchText.value.toLowerCase()

    const matchesSearch =
      !search ||
      String(appointment.customer_name || '').toLowerCase().includes(search) ||
      String(appointment.service_name || '').toLowerCase().includes(search) ||
      String(appointment.stylist_name || '').toLowerCase().includes(search) ||
      String(appointment.date || '').toLowerCase().includes(search) ||
      String(appointment.time || '').toLowerCase().includes(search) ||
      String(appointment.status || '').toLowerCase().includes(search)

    const matchesDate =
      !selectedDate.value ||
      appointment.date === selectedDate.value

    const matchesStylist =
      !selectedStylist.value ||
      appointment.stylist_name === selectedStylist.value

    const matchesTab =
      activeTab.value === 'All' ||
      appointment.status === activeTab.value

    return matchesSearch &&
      matchesDate &&
      matchesStylist &&
      matchesTab
  })
})

async function updateStatus(appointment) {
  error.value = ''
  message.value = ''

  try {
    const response = await api.patch(
      `/appointments/${appointment.id}/status`,
      { status: appointment.status },
      {
        headers: {
          Authorization: `Bearer ${localStorage.getItem('token')}`
        }
      }
    )

    message.value = response.data.message
    await loadAppointments()
  } catch (err) {
    error.value = err.response?.data?.error ||
      'Unable to update appointment status.'

    await loadAppointments()
  }
}
</script>

<template>
  <div class="container py-4">

    <h2 class="text-center mb-4">
      Manager Dashboard 🌙
    </h2>

    <!-- Summary Cards -->
    <div class="row g-3 mb-4">

      <div class="col-12 col-sm-6 col-lg-3">
        <div class="card shadow-sm p-3 h-100">
          <h6>Today's Appointments</h6>
          <h2 class="text-primary">{{ todayCount }}</h2>
        </div>
      </div>

      <div class="col-12 col-sm-6 col-lg-3">
        <div class="card shadow-sm p-3 h-100">
          <h6>Upcoming</h6>
          <h2 class="text-info">{{ upcomingCount }}</h2>
        </div>
      </div>

      <div class="col-12 col-sm-6 col-lg-3">
        <div class="card shadow-sm p-3 h-100">
          <h6>Completed</h6>
          <h2 class="text-success">{{ completedCount }}</h2>
        </div>
      </div>

      <div class="col-12 col-sm-6 col-lg-3">
        <div class="card shadow-sm p-3 h-100">
          <h6>Cancelled</h6>
          <h2 class="text-danger">{{ cancelledCount }}</h2>
        </div>
      </div>

    </div>

    <!-- Messages -->
    <div v-if="error" class="alert alert-danger">
      {{ error }}
    </div>

    <div v-if="message" class="alert alert-success">
      {{ message }}
    </div>

    <!-- Search and Filters -->
    <div class="card shadow-sm p-3 mb-4">

      <h5 class="mb-3">Search and Filters</h5>

      <div class="row g-3">

        <div class="col-12 col-md-4">
          <input
            v-model="searchText"
            type="text"
            class="form-control"
            placeholder="Search appointments..."
          >
        </div>

        <div class="col-12 col-md-4">
          <input
            v-model="selectedDate"
            type="date"
            class="form-control"
          >
        </div>

        <div class="col-12 col-md-4">
          <select
            v-model="selectedStylist"
            class="form-select"
          >
            <option value="">All Stylists</option>
            <option
              v-for="stylist in stylistOptions"
              :key="stylist"
              :value="stylist"
            >
              {{ stylist }}
            </option>
          </select>
        </div>

      </div>

      <button
        class="btn btn-outline-secondary btn-sm mt-3"
        @click="searchText = ''; selectedDate = ''; selectedStylist = ''; activeTab = 'All'"
      >
        Clear Filters
      </button>

    </div>

    <!-- Appointment Tabs -->
    <div class="card shadow-sm p-3">

      <h5 class="mb-3">All Appointments</h5>

      <div class="d-flex flex-wrap gap-2 mb-3">

        <button
          v-for="tab in ['All', 'Confirmed', 'Completed', 'Cancelled']"
          :key="tab"
          class="btn btn-sm"
          :class="activeTab === tab ? 'btn-primary' : 'btn-outline-primary'"
          @click="activeTab = tab"
        >
          {{ tab }}
        </button>

      </div>

      <p v-if="loading" class="text-center">
        Loading appointments...
      </p>

      <div
        v-else-if="filteredAppointments.length === 0"
        class="text-center py-4"
      >
        No appointments found.
      </div>

      <!-- Appointment Table -->
      <div v-else class="table-responsive">

        <table class="table table-bordered table-striped align-middle">

          <thead>
            <tr>
              <th>Appointment ID</th>
              <th>Customer Name</th>
              <th>Service</th>
              <th>Stylist Name</th>
              <th>Date</th>
              <th>Time</th>
              <th>Status</th>
              <th>Action</th>
            </tr>
          </thead>

          <tbody>
            <tr
              v-for="appointment in filteredAppointments"
              :key="appointment.id"
            >
              <td>{{ appointment.id }}</td>
              <td>{{ appointment.customer_name || 'N/A' }}</td>
              <td>{{ appointment.service_name || 'N/A' }}</td>
              <td>{{ appointment.stylist_name || 'N/A' }}</td>
              <td>{{ appointment.date }}</td>
              <td>{{ appointment.time }}</td>

              <td>
                <select
                  v-model="appointment.status"
                  class="form-select"
                >
                  <option value="Confirmed">Confirmed</option>
                  <option value="Completed">Completed</option>
                  <option value="Cancelled">Cancelled</option>
                </select>
              </td>

              <td>
                <button
                  class="btn btn-primary btn-sm"
                  @click="updateStatus(appointment)"
                >
                  Update
                </button>
              </td>

            </tr>
          </tbody>

        </table>

      </div>
    </div>

  </div>
</template>
