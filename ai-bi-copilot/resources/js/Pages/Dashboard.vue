<script setup>
const openChat = () => {
    window.location.href = "/chat"
}
</script>

<template>

<h1>Dashboard</h1>

<button @click="openChat">
Open AI Chat
</button>

</template>