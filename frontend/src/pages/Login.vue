<template>
  <div class="max-w-md mx-auto bg-white p-6 rounded shadow">
    <h1 class="text-xl font-bold mb-4">Iniciar sesión</h1>
    <form @submit.prevent="submit">
      <div class="mb-4">
        <label class="block mb-1 text-sm font-medium">Correo electrónico</label>
        <input v-model="email" type="email" class="w-full border rounded p-2" required />
      </div>
      <div class="mb-4">
        <label class="block mb-1 text-sm font-medium">Contraseña</label>
        <input v-model="password" type="password" class="w-full border rounded p-2" required />
      </div>
      <button type="submit" class="w-full bg-blue-600 text-white p-2 rounded hover:bg-blue-700">
        Ingresar
      </button>
      <p v-if="error" class="text-red-600 mt-2">{{ error }}</p>
    </form>
    <p class="mt-4 text-sm">
      ¿No tienes cuenta?
      <router-link to="/register" class="text-blue-600 hover:underline">Regístrate</router-link>
    </p>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import { useAuthStore } from '../store';

const email = ref('');
const password = ref('');
const error = ref('');
const router = useRouter();
const auth = useAuthStore();

async function submit() {
  error.value = '';
  try {
    const resp = await fetch('http://localhost:8000/auth/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email: email.value, password: password.value }),
    });
    if (!resp.ok) {
      const data = await resp.json();
      error.value = data.detail || 'Error al iniciar sesión';
      return;
    }
    const data = await resp.json();
    const token = data.access_token;
    // Consultar /me para obtener información del usuario
    const meResp = await fetch('http://localhost:8000/me', {
      headers: { Authorization: `Bearer ${token}` },
    });
    const me = meResp.ok ? await meResp.json() : null;
    auth.setCredentials(token, me?.email, me?.is_admin);
    router.push('/perfil');
  } catch (e) {
    error.value = 'Error de red';
  }
}
</script>