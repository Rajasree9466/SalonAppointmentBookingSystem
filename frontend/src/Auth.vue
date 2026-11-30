
<script setup>
import { ref } from 'vue'
import api from './api'

const isLogin = ref(false)
const name = ref('')
const email = ref('')
const password = ref('')
const role = ref('customer')
const salonName = ref('')
const message = ref('')
const error = ref('')
const loading = ref(false)

const emit = defineEmits(['authenticated'])

async function submitForm() {
  message.value = ''
  error.value = ''
  loading.value = true

  try {
    if (isLogin.value) {
      const response = await api.post('/auth/login', {
        email: email.value,
        password: password.value
      })

      localStorage.setItem('token', response.data.token)
      emit('authenticated', response.data)
    } else {
      await api.post('/auth/signup', {
        name: name.value,
        email: email.value,
        password: password.value,
        role: role.value,
        salon_name: salonName.value
      })

      message.value = 'Registration successful! Please log in.'
      isLogin.value = true
    }
  } catch (err) {
    error.value = err.response?.data?.error || 'Something went wrong.'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="container py-5">
    <div class="card shadow mx-auto p-4" style="max-width: 450px;">
      <h2 class="text-center mb-2">Welcome to Our Salon 💇‍♀️</h2>

      <p class="text-center text-muted">
        {{ isLogin ? 'Welcome Back!' : 'Create Your Account' }}
      </p>

      <form @submit.prevent="submitForm">
        <div v-if="!isLogin" class="mb-3">
          <label class="form-label">Full Name</label>
          <input v-model="name" class="form-control" required />
        </div>

        <div class="mb-3">
          <label class="form-label">Email</label>
          <input v-model="email" type="email" class="form-control" required />
        </div>

        <div class="mb-3">
          <label class="form-label">Password</label>
          <input
            v-model="password"
            type="password"
            class="form-control"
            minlength="8"
            required
          />
        </div>

        <div v-if="!isLogin" class="mb-3">
          <label class="form-label">Account Type</label>
          <select v-model="role" class="form-select">
            <option value="customer">Customer</option>
            <option value="manager">Salon Manager</option>
          </select>
        </div>

        <div v-if="!isLogin && role === 'manager'" class="mb-3">
          <label class="form-label">Salon Name</label>
          <input v-model="salonName" class="form-control" required />
        </div>

        <p v-if="message" class="text-success">{{ message }}</p>
        <p v-if="error" class="text-danger">{{ error }}</p>

        <button
          class="btn btn-primary w-100"
          type="submit"
          :disabled="loading"
        >
          {{ loading ? 'Please wait...' : (isLogin ? 'Login' : 'Register') }}
        </button>
      </form>

      <p class="text-center mt-3 mb-0">
        {{ isLogin ? "Don't have an account?" : 'Already have an account?' }}

        <a
          href="#"
          @click.prevent="isLogin = !isLogin; message = ''; error = ''"
        >
          {{ isLogin ? 'Register' : 'Login' }}
        </a>
      </p>
    </div>
  </div>
</template>
