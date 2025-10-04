<template>
  <span>{{ seconds }}</span>
</template>

<script setup>
import { ref, onMounted } from 'vue';

const props = defineProps({ duration: Number });
const seconds = ref(props.duration || 0);

onMounted(() => {
  const interval = setInterval(() => {
    if (seconds.value > 0) {
      seconds.value--;
    } else {
      clearInterval(interval);
    }
  }, 1000);
});
</script>