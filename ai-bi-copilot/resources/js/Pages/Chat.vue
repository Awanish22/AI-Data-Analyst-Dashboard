<script setup>
import { ref, nextTick, watch } from "vue"
import axios from "axios"
import Chart from "chart.js/auto"

const file = ref(null)
const fileName = ref("")
const message = ref("")
const reply = ref("")
const uploaded = ref(false)
const loading = ref(false)

const selectedChart = ref("")

const chartCanvas = ref(null)
const chartData = ref(null)

let chartInstance = null


// Upload CSV
const uploadFile = async () => {

    if(!file.value) return

    loading.value = true

    try{

        let form = new FormData()
        form.append("file", file.value)

        await axios.post("/upload-file", form)

        uploaded.value = true
        fileName.value = file.value.name

    }catch(e){
        alert("Upload failed")
    }

    loading.value = false
}


// Ask AI
const send = async () => {

    if(!message.value) return

    loading.value = true

    try{

        const res = await axios.post("/ask-ai", {
            message: message.value
        })

        if(res.data.type === "chart"){

            chartData.value = res.data
            drawChart(chartData.value)

            reply.value = ""

        }else{

            reply.value = res.data.reply
        }

    }catch(e){

        reply.value = "Error processing request"

    }

    loading.value = false
}


// Draw chart
const drawChart = async (data) => {

    await nextTick()

    if(chartInstance){
        chartInstance.destroy()
    }

    chartInstance = new Chart(chartCanvas.value, {

        type: selectedChart.value || data.chart || "bar",

        data: {

            labels: data.labels,

            datasets: [{
                label: data.y || "Dataset Analysis",
                data: data.values,
                borderWidth: 2,
                backgroundColor: [
                    "#3b82f6","#22c55e","#f59e0b","#ef4444",
                    "#8b5cf6","#14b8a6","#ec4899","#f97316"
                ]
            }]

        },

        options: {

            responsive: true,
            maintainAspectRatio: false,

            plugins: {

                legend: {
                    display: true,
                    position: "top"
                }

            },

            animation: {
                duration: 800
            }

        }

    })
}


// Auto update chart when dropdown changes
watch(selectedChart, () => {

    if(chartData.value){
        drawChart(chartData.value)
    }

})
</script>


<template>

<div class="max-w-6xl mx-auto p-10 space-y-8">

<h1 class="text-3xl font-bold">
AI Data Analyst Dashboard
</h1>


<!-- Upload -->

<div class="bg-white shadow rounded p-6">

<h2 class="text-xl font-semibold mb-4">
Upload Dataset
</h2>

<div class="flex items-center gap-3">

<input
type="file"
class="border p-2 rounded"
@change="e => file = e.target.files[0]"
/>

<button
class="bg-blue-600 text-white px-4 py-2 rounded"
@click="uploadFile"
>

<span v-if="!loading">Upload</span>
<span v-if="loading">Uploading...</span>

</button>

</div>

<div v-if="uploaded" class="mt-4 text-green-600">

✅ Uploaded: <b>{{ fileName }}</b>

</div>

</div>


<!-- Chat -->

<div v-if="uploaded" class="bg-white shadow rounded p-6">

<h2 class="text-xl font-semibold mb-4">
Ask Questions
</h2>

<div class="flex gap-3">

<input
v-model="message"
placeholder="Ask: highest mpg, mpg by model, hp vs mpg"
class="border p-2 flex-1 rounded"
/>

<button
class="bg-green-600 text-white px-5 py-2 rounded"
@click="send"
>

<span v-if="!loading">Ask</span>
<span v-if="loading">Thinking...</span>

</button>

</div>

<p v-if="reply" class="mt-4 text-gray-700">
{{ reply }}
</p>

</div>


<!-- Chart Section -->

<div v-if="uploaded" class="bg-white shadow rounded p-6">

<h2 class="text-xl font-semibold mb-4">
Visualization
</h2>

<div class="flex gap-3 mb-4">

<select v-model="selectedChart" class="border p-2 rounded">

<option value="">AI Default</option>
<option value="bar">Bar</option>
<option value="line">Line</option>
<option value="pie">Pie</option>
<option value="doughnut">Doughnut</option>
<option value="polarArea">Polar Area</option>
<option value="radar">Radar</option>

</select>

</div>

<div class="h-[400px]">

<canvas ref="chartCanvas"></canvas>

</div>

</div>

</div>

</template>