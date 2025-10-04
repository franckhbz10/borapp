// Definición de rutas para el router de Vue
import Login from './pages/Login.vue';
import Register from './pages/Register.vue';
import Perfil from './pages/Perfil.vue';
import Leaderboard from './pages/Leaderboard.vue';
import Mentor from './pages/Mentor.vue';
import Feedback from './pages/Feedback.vue';
import AdminUsers from './pages/AdminUsers.vue';

export default [
  { path: '/', redirect: '/login' },
  { path: '/login', component: Login },
  { path: '/register', component: Register },
  { path: '/perfil', component: Perfil },
  { path: '/leaderboard', component: Leaderboard },
  { path: '/mentor', component: Mentor },
  { path: '/feedback', component: Feedback },
  { path: '/admin/users', component: AdminUsers },
];