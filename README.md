# 🍦 Ice Cream Revenue Prediction

This project is a **Machine Learning web app** built using **Streamlit** and **Linear Regression** to predict ice cream revenue based on temperature.

The model is trained on a dataset containing historical temperature and revenue data, and the prediction is visualized using a regression line on a chart.

---

## 🚀 Features

- Predicts ice cream revenue based on temperature
- Interactive temperature slider
- Displays predicted revenue in real-time
- Shows regression line with actual dataset points
- Highlights predicted value on the graph
- Simple and clean Streamlit UI

---

## 🧠 Machine Learning Model

- Algorithm: **Linear Regression**
- Library: `scikit-learn`
- Model saved using: `pickle`
- Input Feature: `Temperature`
- Output Target: `Revenue`

---

## 📁 Project Structure

Icecream-Revenue-Prediction/
│
├── app.py # Streamlit web application
├── Ice Cream.csv # Dataset
├── icecream_model.pkl # Trained ML model
├── README.md # Project documentation


## 📊 Dataset Details

The dataset contains the following columns:

- `Temperature` → Temperature in °C  
- `Revenue` → Ice cream sales revenue  

---

## 🛠️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/icecream-revenue-prediction.git
cd icecream-revenue-prediction
```
Create Virtual Environment (Optional)
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows

pip install -r requirements.txt

# to run the app 
streamlit run app.py

## 🚀 Live Demo

👉 Click here to see the app:  
https://icecream-revenue-prediction-020.streamlit.app/
