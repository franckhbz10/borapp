<template>
  <div class="bg-white shadow rounded p-4 flex items-center justify-between">
    <span class="font-semibold text-gray-700">Puntuación:</span>
    <span class="text-xl font-bold text-blue-600">{{ score }}</span>
  </div>
</template>

<script setup>
const props = defineProps({ score: { type: Number, default: 0 } });
</script>