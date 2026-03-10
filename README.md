# AI Data Analyst Dashboard

An AI-powered analytics platform that allows users to upload datasets
and analyze them using natural language queries. The system
automatically generates charts, insights, dashboards, SQL queries, and
anomaly detection using AI.

------------------------------------------------------------------------

## 🚀 Features

-   Upload CSV / Excel datasets
-   Dataset preview
-   Natural language data analysis
-   AI-powered chart generation
-   Dynamic chart switching (Bar, Line, Pie, Radar)
-   AI chart recommendations
-   Automatic dashboard generation
-   Natural language SQL queries
-   Anomaly detection using machine learning
-   Interactive visualization

------------------------------------------------------------------------

## 🧠 Tech Stack

### Frontend

-   Vue.js
-   Axios
-   Chart.js
-   TailwindCSS

### Backend

-   Laravel (API layer)
-   FastAPI (AI engine)

### AI & Data Processing

-   Grok (xAI LLM)
-   Pandas
-   PandasQL
-   Scikit-learn

------------------------------------------------------------------------

## 🏗 Architecture

User (Browser) ↓ Vue Dashboard ↓ Laravel API ↓ FastAPI AI Engine ↓ Grok
LLM ↓ Data Processing (Pandas / SQL / ML) ↓ Charts / Insights /
Dashboard

------------------------------------------------------------------------

## 📊 Example Queries

Users can ask questions like:

-   "Show salary distribution"
-   "Highest salary"
-   "Average salary by department"
-   "Sales vs profit"
-   "Find anomalies in revenue data"

The AI engine interprets the request and returns:

-   charts
-   insights
-   SQL analysis
-   dashboards

------------------------------------------------------------------------

## ⚙️ Setup Guide

### 1 Clone Repository

    git clone <your-repository-url>
    cd ai-data-analyst-dashboard

### 2 Laravel Backend

    composer install
    cp .env.example .env
    php artisan key:generate
    php artisan serve

### 3 Frontend

    npm install
    npm run dev

### 4 AI Engine

    cd ai-engine
    pip install fastapi uvicorn pandas pandasql scikit-learn openai

### 5 Run AI Engine

    uvicorn main:app --reload

------------------------------------------------------------------------

## 🤖 AI Capabilities

### AI Data Analysis

The AI model analyzes dataset samples and determines the best way to
respond.

### Chart Recommendations

Automatically suggests the best charts based on dataset structure.

### Natural Language SQL

Converts user queries into SQL executed on Pandas DataFrames.

### Anomaly Detection

Uses Isolation Forest (Scikit-learn) to detect unusual data points.

------------------------------------------------------------------------

## 🔮 Future Improvements

-   AI generated reports (PDF)
-   Predictive analytics
-   Real-time dashboards
-   Data cleaning automation
-   Multi-user dataset storage

------------------------------------------------------------------------

## 📌 Project Goal

Build an AI Business Intelligence Copilot that allows non-technical
users to analyze datasets using natural language.
