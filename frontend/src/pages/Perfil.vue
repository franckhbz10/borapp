<template>
  <div class="max-w-md mx-auto bg-white p-6 rounded shadow">
    <h1 class="text-xl font-bold mb-4">Perfil</h1>
    <div v-if="user">
      <p class="mb-2"><strong>Correo:</strong> {{ user.email }}</p>
      <p class="mb-2"><strong>Activo:</strong> {{ user.is_active ? 'Sí' : 'No' }}</p>
      <p class="mb-4"><strong>Administrador:</strong> {{ user.is_admin ? 'Sí' : 'No' }}</p>
      <form @submit.prevent="updateEmail">
        <label class="block mb-1 text-sm font-medium">Actualizar correo</label>
        <input v-model="newEmail" type="email" class="w-full border rounded p-2 mb-2" />
        <button type="submit" class="w-full bg-blue-600 text-white p-2 rounded hover:bg-blue-700">Actualizar</button>
        <p v-if="error" class="text-red-600 mt-2">{{ error }}</p>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useAuthStore } from '../store';

const auth = useAuthStore();
const user = ref(null);
const newEmail = ref('');
const error = ref('');

async function fetchUser() {
  if (!auth.accessToken) return;
  const resp = await fetch('http://localhost:8000/me', {
    headers: { Authorization: `Bearer ${auth.accessToken}` },
  });
  if (resp.ok) {
    user.value = await resp.json();
    newEmail.value = user.value.email;
  }
}

async function updateEmail() {
  error.value = '';
  const resp = await fetch('http://localhost:8000/me', {
    method: 'PUT',
    headers: {
      Authorization: `Bearer ${auth.accessToken}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ email: newEmail.value }),
  });
  if (resp.ok) {
    const data = await resp.json();
    user.value = data;
    auth.setCredentials(auth.accessToken, data.email, data.is_admin);
  } else {
    const data = await resp.json();
    error.value = data.detail || 'Error al actualizar el perfil';
  }
}

onMounted(fetchUser);
</script>