import { createApp } from 'vue'
import App from './App.vue'
import Character from './components/Character.vue'
import { createMemoryHistory, createRouter } from 'vue-router'

const routes = [
    {path: '/', component: App},
    {path: '/character', component: Character},
]

const router = createRouter({
  history: createMemoryHistory(),
  routes,
})

createApp(App).use(router).mount('#app')
