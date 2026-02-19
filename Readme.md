# 🌧️ Exploratory Analysis of Rain Fall Data In India For Agriculture

A Machine Learning–based analytical system that studies rainfall patterns and predicts rainfall occurrence using historical weather data.
The project includes **data preprocessing, exploratory data analysis, multiple ML models, evaluation metrics, and a Flask-based web application** for real-time prediction.

---

## Demonstration Video Link:

https://drive.google.com/file/d/1WIiJCMmq1VvddeWDACIf2-5H0qDEmA0j/view?usp=sharing

---

## 📌 Project Overview

Rainfall plays a vital role in Indian agriculture, influencing crop yield, irrigation planning, and food production.
This project focuses on analyzing rainfall data and building machine learning models to predict rainfall, helping farmers and planners make informed decisions.

---

## 🎯 Objectives

* Analyze rainfall and weather data
* Perform exploratory data analysis (EDA)
* Identify rainfall patterns affecting agriculture
* Train multiple machine learning models
* Evaluate performance using statistical metrics
* Deploy prediction system via Flask web app

---

## 🗂️ Dataset

* **Dataset:** WeatherAUS / Rainfall Dataset
* **Domain:** Agriculture & Weather Analysis
* **Target Variable:** `RainTomorrow`
* **Type:** Binary Classification (Rain / No Rain)

---

## ⚙️ Technologies Used

### Programming

* Python

### Environment

* Google Colab / Jupyter Notebook
* Visual Studio Code

### Libraries

* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-learn
* XGBoost
* Flask
* Pickle

---

## 🔄 Project Workflow

1. Dataset Upload & Understanding
2. Data Cleaning & Missing Value Handling
3. Exploratory Data Analysis
4. Feature Selection
5. Train-Test Split
6. Feature Scaling
7. Model Training
8. Model Evaluation
9. ROC Curve & Confusion Matrix
10. Model Saving (.pkl files)
11. Flask Web Deployment

---

## 🤖 Machine Learning Models Used

* Logistic Regression
* Decision Tree
* Random Forest ✅
* Support Vector Machine
* Gradient Boosting
* XGBoost

**Best Model:** Random Forest Classifier

---

## 📊 Visualizations Performed

* Correlation Heatmap
* Box Plots
* Distribution Plots
* Scatter Plots
* Joint Plots
* Confusion Matrix
* ROC Curve

These visualizations helped understand rainfall trends and agricultural impact factors.

---

## 🌐 Web Application

A Flask-based web interface allows users to:

* Enter weather parameters
* Predict rainfall occurrence
* View Rain / No Rain results visually

---

## 📁 Project Structure

```
RAINFALL PREDICTION/

├── templates/
│   ├── index.html
│   ├── chance.html
│   └── noChance.html
│
├── app.py
├── Rainfall.pkl
├── scaler.pkl
├── imputer.pkl
└── train_model.py
```

---

## 🚀 How to Run

```bash
python app.py
```

Open:

```
http://127.0.0.1:5000/
```

---

## 💾 Model Files

* rainfall_model.pkl
* scaler.pkl
* imputer.pkl

Used for real-time prediction in Flask.

---

## 📌 Future Scope

* Region-specific rainfall prediction
* Crop recommendation integration
* Live weather API connection
* Cloud deployment


