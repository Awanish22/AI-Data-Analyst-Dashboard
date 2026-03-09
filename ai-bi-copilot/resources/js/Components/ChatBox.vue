<script setup>
import { ref } from "vue";
import axios from "axios";

const message = ref("");
const messages = ref([]);

const sendMessage = async () => {
  messages.value.push({ role: "user", content: message.value });

  const res = await axios.post("/api/chat", {
    message: message.value,
  });

  messages.value.push({ role: "ai", content: res.data.reply });
  message.value = "";
};
</script>

<template>
  <div class="p-4 border rounded-xl">
    <div class="h-80 overflow-y-auto mb-2">
      <div v-for="msg in messages" :key="msg.content">
        <b>{{ msg.role }}:</b> {{ msg.content }}
      </div>
    </div>

    <input v-model="message" placeholder="Ask about your data..." />
    <button @click="sendMessage">Send</button>
  </div>
</template>