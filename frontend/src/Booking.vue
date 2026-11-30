
<script setup>
import { ref, onMounted } from 'vue'
import api from './api'

const emit = defineEmits(['salon-selected'])

const salons = ref([])
const services = ref([])
const stylists = ref([])

const salonId = ref('')
const selectedSalonName = ref('')
const serviceId = ref('')
const stylistId = ref('')
const date = ref('')
const time = ref('')

const message = ref('')
const error = ref('')

onMounted(async () => {
  try {
    const response = await api.get('/salons')
    salons.value = response.data
  } catch (err) {
    error.value = 'Unable to load salons.'
  }
})

async function loadSalonDetails() {
  serviceId.value = ''
  stylistId.value = ''

  services.value = []
  stylists.value = []

  message.value = ''
  error.value = ''

  const selectedSalon = salons.value.find(
    salon => String(salon.id ?? salon._id) === String(salonId.value)
  )

  selectedSalonName.value = selectedSalon?.name || ''
  emit('salon-selected', selectedSalonName.value)

  if (!salonId.value) return

  try {
    const [serviceResponse, stylistResponse] = await Promise.all([
      api.get(`/salons/${salonId.value}/services`),
      api.get(`/salons/${salonId.value}/stylists`)
    ])

    services.value = serviceResponse.data
    stylists.value = stylistResponse.data
  } catch (err) {
    error.value = 'Unable to load services and stylists.'
  }
}

async function bookAppointment() {
  message.value = ''
  error.value = ''

  try {
    const response = await api.post(
      '/appointments',
      {
        salon_id: salonId.value,
        service_id: serviceId.value,
        stylist_id: stylistId.value,
        date: date.value,
        time: time.value
      },
      {
        headers: {
          Authorization: `Bearer ${localStorage.getItem('token')}`
        }
      }
    )

    message.value = response.data.message
  } catch (err) {
    error.value = err.response?.data?.error || 'Booking failed.'
  }
}
</script>

<template>
  <div class="container py-5">
    <div class="card shadow p-4 mx-auto" style="max-width: 600px;">
      <h2 class="text-center mb-2">Book Your Appointment 🌙</h2>

      <p class="text-center text-muted">
        {{ selectedSalonName || 'Select your preferred salon' }}
      </p>

      <form @submit.prevent="bookAppointment">
        <div class="mb-3">
          <label class="form-label">Select Salon</label>
          <select
            v-model="salonId"
            class="form-select"
            @change="loadSalonDetails"
            required
          >
            <option value="">Choose a salon</option>
            <option
              v-for="salon in salons"
              :key="salon.id ?? salon._id"
              :value="salon.id ?? salon._id"
            >
              {{ salon.name }}
            </option>
          </select>
        </div>

        <div class="mb-3">
          <label class="form-label">Select Service</label>
          <select v-model="serviceId" class="form-select" required>
            <option value="">Choose a service</option>
            <option
              v-for="service in services"
              :key="service.id"
              :value="service.id"
            >
              {{ service.name }} - ₹{{ service.price }} ({{ service.duration }} min)
            </option>
          </select>
        </div>

        <div class="mb-3">
          <label class="form-label">Select Stylist</label>
          <select v-model="stylistId" class="form-select" required>
            <option value="">Choose a stylist</option>
            <option
              v-for="stylist in stylists"
              :key="stylist.id"
              :value="stylist.id"
            >
              {{ stylist.name }}
            </option>
          </select>
        </div>

        <div class="mb-3">
          <label class="form-label">Appointment Date</label>
          <input v-model="date" type="date" class="form-control" required />
        </div>

        <div class="mb-3">
          <label class="form-label">Appointment Time</label>
          <input v-model="time" type="time" class="form-control" required />
        </div>

        <p v-if="message" class="text-success">{{ message }}</p>
        <p v-if="error" class="text-danger">{{ error }}</p>

        <button type="submit" class="btn btn-primary w-100">
          Book Appointment
        </button>
      </form>
    </div>
  </div>
</template>
