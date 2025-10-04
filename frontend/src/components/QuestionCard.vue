<template>
  <div class="bg-white shadow rounded p-4">
    <p class="mb-4 font-semibold">{{ question }}</p>
    <div class="flex space-x-2">
      <input
        v-model="answer"
        type="text"
        class="flex-1 border rounded p-2"
        placeholder="Tu respuesta"
      />
      <button
        @click="emitAnswer"
        class="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
      >
        Enviar
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
const props = defineProps({ question: String });
const emit = defineEmits(['answer']);
const answer = ref('');
function emitAnswer() {
  emit('answer', answer.value);
  answer.value = '';
}
</script>