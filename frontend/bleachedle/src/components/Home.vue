<script setup lang="ts">
import { useRouter } from 'vue-router';

const router = useRouter();
</script>

<template>
    <div class="dles">
        <span @click="router.push('/character')">Character</span>
        <span @click="router.push('/')">Home</span>
    </div>
</template>