<template>
  <div class="max-w-xl mx-auto bg-white p-6 rounded shadow">
    <h1 class="text-xl font-bold mb-4">Administración de usuarios</h1>
    <table v-if="users.length > 0" class="w-full text-left">
      <thead>
        <tr>
          <th class="py-2">ID</th>
          <th class="py-2">Email</th>
          <th class="py-2">Activo</th>
          <th class="py-2">Admin</th>
          <th class="py-2">Acciones</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="u in users" :key="u.id" class="border-t">
          <td class="py-2">{{ u.id }}</td>
          <td class="py-2">{{ u.email }}</td>
          <td class="py-2">{{ u.is_active ? 'Sí' : 'No' }}</td>
          <td class="py-2">{{ u.is_admin ? 'Sí' : 'No' }}</td>
          <td class="py-2 space-x-2">
            <button @click="toggleActive(u)" class="text-sm text-blue-600 hover:underline">
              {{ u.is_active ? 'Desactivar' : 'Activar' }}
            </button>
            <button @click="toggleAdmin(u)" class="text-sm text-green-600 hover:underline">
              {{ u.is_admin ? 'Quitar admin' : 'Hacer admin' }}
            </button>
            <button @click="deleteUser(u)" class="text-sm text-red-600 hover:underline">Borrar</button>
          </td>
        </tr>
      </tbody>
    </table>
    <div v-else>No hay usuarios.</div>
    <p v-if="error" class="text-red-600 mt-4">{{ error }}</p>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useAuthStore } from '../store';

const auth = useAuthStore();
const users = ref([]);
const error = ref('');

async function fetchUsers() {
  const resp = await fetch('http://localhost:8000/admin/users', {
    headers: { Authorization: `Bearer ${auth.accessToken}` },
  });
  if (resp.ok) {
    users.value = await resp.json();
  } else {
    const data = await resp.json();
    error.value = data.detail || 'Error al obtener usuarios';
  }
}

async function toggleActive(u) {
  const payload = { is_active: !u.is_active };
  const resp = await fetch(`http://localhost:8000/admin/users/${u.id}`, {
    method: 'PUT',
    headers: {
      Authorization: `Bearer ${auth.accessToken}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(payload),
  });
  if (resp.ok) {
    await fetchUsers();
  }
}

async function toggleAdmin(u) {
  const payload = { is_admin: !u.is_admin };
  const resp = await fetch(`http://localhost:8000/admin/users/${u.id}`, {
    method: 'PUT',
    headers: {
      Authorization: `Bearer ${auth.accessToken}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(payload),
  });
  if (resp.ok) {
    await fetchUsers();
  }
}

async function deleteUser(u) {
  const resp = await fetch(`http://localhost:8000/admin/users/${u.id}`, {
    method: 'DELETE',
    headers: { Authorization: `Bearer ${auth.accessToken}` },
  });
  if (resp.ok) {
    await fetchUsers();
  }
}

onMounted(fetchUsers);
</script>