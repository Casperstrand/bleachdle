import Character from './components/Character.vue'
import Home from './components/Home.vue'
import { createMemoryHistory, createRouter } from 'vue-router'

const routes = [
    {path: '/', component: Home},
    {path: '/character', component: Character},
]

export const router = createRouter({
  history: createMemoryHistory(),
  routes,
})