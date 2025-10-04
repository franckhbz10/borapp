// Pinia store para la autenticación básica en Borapp
import { defineStore } from 'pinia';

export const useAuthStore = defineStore('auth', {
  state: () => ({
    accessToken: null,
    userEmail: null,
    isAdmin: false,
  }),
  actions: {
    setCredentials(token, email, isAdmin = false) {
      this.accessToken = token;
      this.userEmail = email;
      this.isAdmin = isAdmin;
    },
    clear() {
      this.accessToken = null;
      this.userEmail = null;
      this.isAdmin = false;
    },
  },
});