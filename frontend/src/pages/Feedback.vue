<template>
  <div class="max-w-md mx-auto bg-white p-6 rounded shadow">
    <h1 class="text-xl font-bold mb-4">Enviar feedback</h1>
    <form @submit.prevent="submit">
      <div class="mb-4">
        <label class="block mb-1 text-sm font-medium">Juego</label>
        <select v-model="game" class="w-full border rounded p-2">
          <option value="mini1">Mini 1 (es→bora)</option>
          <option value="mini2">Mini 2 (bora→es)</option>
        </select>
      </div>
      <div class="mb-4">
        <label class="block mb-1 text-sm font-medium">Valoración</label>
        <select v-model.number="rating" class="w-full border rounded p-2">
          <option v-for="n in 5" :key="n" :value="n">{{ n }}</option>
        </select>
      </div>
      <div class="mb-4">
        <label class="block mb-1 text-sm font-medium">Comentario</label>
        <textarea v-model="comment" class="w-full border rounded p-2" rows="3" placeholder="Opcional"></textarea>
      </div>
      <button type="submit" class="w-full bg-blue-600 text-white p-2 rounded hover:bg-blue-700">
        Enviar
      </button>
      <p v-if="message" class="text-green-600 mt-2">{{ message }}</p>
      <p v-if="error" class="text-red-600 mt-2">{{ error }}</p>
    </form>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import { useAuthStore } from '../store';

const auth = useAuthStore();
const game = ref('mini1');
const rating = ref(5);
const comment = ref('');
const message = ref('');
const error = ref('');

async function submit() {
  error.value = '';
  message.value = '';
  const resp = await fetch('http://localhost:8000/feedback', {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${auth.accessToken}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ game_slug: game.value, rating: rating.value, comment: comment.value }),
  });
  if (resp.ok) {
    message.value = 'Gracias por tu feedback';
    comment.value = '';
  } else {
    const data = await resp.json();
    error.value = data.detail || 'Error al enviar feedback';
  }
}
</script>