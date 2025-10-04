import { createApp } from 'vue';
import { createPinia } from 'pinia';
import { createRouter, createWebHistory } from 'vue-router';
import App from './App.vue';
import routes from './routes';
import './index.css';

// Crear la aplicación Vue
const app = createApp(App);

// Registrar Pinia para estado global
const pinia = createPinia();
app.use(pinia);

// Configurar el router
const router = createRouter({
  history: createWebHistory(),
  routes,
});
app.use(router);

// Montar la aplicación en el elemento #app
app.mount('#app');