<script setup>
import { ref } from "vue";
import axios from "axios";

const file = ref(null);

const uploadFile = async () => {
  const formData = new FormData();
  formData.append("file", file.value);

  await axios.post("/api/upload", formData);
  alert("Uploaded!");
};
</script>

<template>
  <div class="p-4 border rounded-xl">
    <input type="file" @change="e => file.value = e.target.files[0]" />
    <button @click="uploadFile" class="mt-2">Upload</button>
  </div>
</template>