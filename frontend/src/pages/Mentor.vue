<template>
  <div class="max-w-xl mx-auto bg-white p-6 rounded shadow">
    <h1 class="text-xl font-bold mb-4">Mentor RAG</h1>
    <form @submit.prevent="submit">
      <div class="mb-4">
        <label class="block mb-1 text-sm font-medium">Consulta</label>
        <input v-model="query" type="text" class="w-full border rounded p-2" required />
      </div>
      <div class="mb-4">
        <label class="block mb-1 text-sm font-medium">Dirección</label>
        <select v-model="direction" class="w-full border rounded p-2">
          <option value="es→bora">es → bora</option>
          <option value="bora→es">bora → es</option>
        </select>
      </div>
      <button type="submit" class="w-full bg-blue-600 text-white p-2 rounded hover:bg-blue-700">
        Consultar
      </button>
      <p v-if="error" class="text-red-600 mt-2">{{ error }}</p>
    </form>
    <div v-if="answer" class="mt-4">
      <h2 class="font-bold mb-2">Respuesta</h2>
      <p class="mb-2">{{ answer }}</p>
      <h3 class="font-semibold mb-1">Contexto</h3>
      <pre class="bg-gray-100 p-2 overflow-x-auto text-sm whitespace-pre-wrap">{{ context }}</pre>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import { useAuthStore } from '../store';

const auth = useAuthStore();
const query = ref('');
const direction = ref('es→bora');
const answer = ref('');
const context = ref('');
const error = ref('');

async function submit() {
  error.value = '';
  answer.value = '';
  context.value = '';
  try {
    const resp = await fetch('http://localhost:8000/rag/query', {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${auth.accessToken}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ query: query.value, direction: direction.value }),
    });
    if (!resp.ok) {
      const data = await resp.json();
      error.value = data.detail || 'Error en la consulta';
      return;
    }
    const data = await resp.json();
    answer.value = data.answer;
    context.value = data.context;
  } catch (e) {
    error.value = 'Error de red';
  }
}
</script>