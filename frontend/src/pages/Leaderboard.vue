<template>
  <div class="bg-white p-6 rounded shadow max-w-xl mx-auto">
    <h1 class="text-xl font-bold mb-4">Leaderboard Top 10</h1>
    <div v-if="entries.length === 0">No hay datos de leaderboard.</div>
    <div class="space-y-2 sm:hidden">
      <div
        v-for="entry in entries"
        :key="entry.user_id"
        class="border rounded p-3 flex justify-between"
      >
        <span>{{ entry.email }}</span>
        <span class="font-bold">{{ entry.total_score }}</span>
      </div>
    </div>
    <table v-if="entries.length > 0" class="hidden sm:table w-full text-left">
      <thead>
        <tr>
          <th class="py-2">Usuario</th>
          <th class="py-2">Puntos</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="entry in entries" :key="entry.user_id" class="border-t">
          <td class="py-2">{{ entry.email }}</td>
          <td class="py-2 font-bold">{{ entry.total_score }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';

const entries = ref([]);

async function fetchLeaderboard() {
  const resp = await fetch('http://localhost:8000/leaderboard/top10');
  if (resp.ok) {
    entries.value = await resp.json();
  }
}

onMounted(fetchLeaderboard);
</script>