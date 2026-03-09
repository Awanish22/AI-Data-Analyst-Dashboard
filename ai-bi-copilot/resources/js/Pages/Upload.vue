<script setup>
import { ref } from "vue"
import axios from "axios"

const file = ref(null)

const uploadFile = async () => {

    let form = new FormData()
    form.append("file", file.value)

    await axios.post("/upload-file", form)

    window.location.href = "/chat"
}
</script>

<template>

<h2>Upload CSV</h2>

<input type="file" @change="e => file.value = e.target.files[0]" />

<button @click="uploadFile">
Upload
</button>

</template>