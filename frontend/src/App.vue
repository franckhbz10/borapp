<template>
  <Navbar />
  <main class="max-w-screen-lg mx-auto p-4">
    <router-view />
  </main>
</template>

<script setup>
import Navbar from './components/Navbar.vue';
</script>