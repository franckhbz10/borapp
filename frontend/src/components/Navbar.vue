<template>
  <nav class="bg-white border-b shadow">
    <div class="max-w-screen-lg mx-auto flex justify-between items-center p-4">
      <div class="flex items-center">
        <router-link to="/" class="font-bold text-xl">Borapp</router-link>
      </div>
      <button
        class="sm:hidden focus:outline-none"
        @click="open = !open"
        aria-label="Toggle menu"
      >
        <svg
          v-if="!open"
          xmlns="http://www.w3.org/2000/svg"
          class="h-6 w-6"
          fill="none"
          viewBox="0 0 24 24"
          stroke="currentColor"
        >
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16" />
        </svg>
        <svg
          v-else
          xmlns="http://www.w3.org/2000/svg"
          class="h-6 w-6"
          fill="none"
          viewBox="0 0 24 24"
          stroke="currentColor"
        >
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
        </svg>
      </button>
      <div
        :class="[
          'sm:flex sm:items-center sm:space-x-4',
          open ? 'block' : 'hidden',
        ]"
        class="mt-4 sm:mt-0 space-y-2 sm:space-y-0"
      >
        <router-link
          v-if="!auth.accessToken"
          to="/login"
          class="block py-1 px-2 hover:text-blue-600"
          @click="open = false"
        >
          Ingresar
        </router-link>
        <router-link
          v-if="!auth.accessToken"
          to="/register"
          class="block py-1 px-2 hover:text-blue-600"
          @click="open = false"
        >
          Registro
        </router-link>
        <router-link
          v-if="auth.accessToken"
          to="/perfil"
          class="block py-1 px-2 hover:text-blue-600"
          @click="open = false"
        >
          Perfil
        </router-link>
        <router-link
          v-if="auth.accessToken"
          to="/leaderboard"
          class="block py-1 px-2 hover:text-blue-600"
          @click="open = false"
        >
          Leaderboard
        </router-link>
        <router-link
          v-if="auth.accessToken"
          to="/mentor"
          class="block py-1 px-2 hover:text-blue-600"
          @click="open = false"
        >
          Mentor
        </router-link>
        <router-link
          v-if="auth.accessToken"
          to="/feedback"
          class="block py-1 px-2 hover:text-blue-600"
          @click="open = false"
        >
          Feedback
        </router-link>
        <router-link
          v-if="auth.accessToken && auth.isAdmin"
          to="/admin/users"
          class="block py-1 px-2 hover:text-blue-600"
          @click="open = false"
        >
          Admin
        </router-link>
        <button
          v-if="auth.accessToken"
          @click="logout"
          class="block py-1 px-2 text-red-600 hover:text-red-800"
        >
          Salir
        </button>
      </div>
    </div>
  </nav>
</template>

<script setup>
import { ref } from 'vue';
import { useAuthStore } from '../store';
import { useRouter } from 'vue-router';

const auth = useAuthStore();
const router = useRouter();
const open = ref(false);

function logout() {
  auth.clear();
  open.value = false;
  router.push('/login');
}
</script>