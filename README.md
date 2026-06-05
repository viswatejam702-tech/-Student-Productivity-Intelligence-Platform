# 🎓 Student Productivity Intelligence Platform

## Overview

Student Productivity Intelligence Platform is a Machine Learning-powered analytics application designed to evaluate and predict student productivity using behavioral, academic, and digital lifestyle indicators.

The system leverages Random Forest Regression to identify patterns between study habits, screen usage, sleep quality, focus levels, notification frequency, and productivity outcomes.

Built with Streamlit, the platform provides real-time predictions, interactive visualizations, productivity intelligence, and actionable recommendations.

---

## Key Features

### 📊 Interactive Analytics Dashboard
- Student productivity overview
- KPI monitoring
- Productivity distribution analysis
- Dataset intelligence visualization

### 🎯 Productivity Prediction Engine
Predict productivity scores using:

- Age
- Daily Screen Time
- Social Media Usage
- Study Hours
- Sleep Hours
- Notification Frequency
- Focus Score
- Coffee Consumption
- Break Frequency
- Night Phone Usage
- Distraction Score
- Addiction Level

### ⚠ Risk Assessment System
Automatically categorizes users into:

- Low Risk
- Moderate Risk
- High Risk
- Critical Risk

based on digital behavior and distraction patterns.

### ❤️ Productivity Health Score
Generates an overall productivity health indicator using:

- Focus Level
- Sleep Quality
- Distraction Score

### 🤖 AI Productivity Coach
Provides personalized recommendations for improving:

- Sleep habits
- Screen time management
- Social media usage
- Focus sessions
- Notification control

### 📈 Feature Importance Analysis
Visualizes the most influential features affecting productivity predictions using Random Forest feature importance.

### 🔍 Correlation Explorer
Interactive heatmap for identifying relationships between behavioral and productivity variables.

### 👤 Student Persona Engine

Automatically classifies students into:

| Productivity Score | Persona |
|-------------------|----------|
| 85+ | 🚀 Deep Focus Achiever |
| 70–84 | 📚 Consistent Learner |
| 55–69 | ⚡ Balanced Performer |
| 40–54 | 📱 Distracted Student |
| <40 | ⚠ Productivity Risk |

---

## Machine Learning Pipeline

### Data Processing

- Missing Value Imputation
- Feature Cleaning
- Categorical Encoding
- Dataset Validation

### Model

Random Forest Regressor

### Evaluation Metrics

- R² Score
- MAE
- RMSE
- Training Performance
- Testing Performance

### Explainability

- Feature Importance
- Correlation Analysis

---

## Project Structure

student-productivity-ai/

├── app.py

├── train_model.py

├── rf_model.pkl

├── columns.pkl

├── requirements.txt

├── README.md

└── student_phone_addiction_affects_on_productivity(in).csv

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd student-productivity-ai
