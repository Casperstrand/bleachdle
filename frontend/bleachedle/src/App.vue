<script setup lang="ts">
import { useRouter } from 'vue-router';

const router = useRouter();
</script>

<template>
<div class="hello">
  <span @click="router.push({path: '/character'})">Character</span>
  <span>Quote</span>
  <span>Zanpakutō</span>
  <span>Avatar</span>
</div>
</template>

<style scoped>
.hello {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 100vh;
  font-size: 2em;
  color: #42b983;
}
</style>  
