import streamlit as st
import pickle
import pandas as pd
import matplotlib.pyplot as plt

# --- Load dataset (for plotting) ---
df = pd.read_csv("Ice Cream.csv")

# --- Load the trained model from pickle file ---
with open("icecream_model.pkl", "rb") as f:
    model = pickle.load(f)

# --- App Title ---
st.title("🍦 Ice Cream Revenue Prediction")
st.write("Predict ice cream revenue based on temperature using a trained Linear Regression model.")

# --- Input Temperature Slider ---
temp = st.slider(
    "Select Temperature (°C):", 
    min_value=0.0, max_value=50.0, value=25.0, step=0.5
)

# --- Predict Button ---
if st.button("Predict Revenue"):
    prediction = model.predict([[temp]])[0]
    st.success(f"Predicted Ice Cream Revenue: **${prediction:.2f}**")

# --- Plot Regression Line and Data ---
st.subheader("Regression Line with Actual Data")

X = df[['Temperature']]
y = df['Revenue']
y_pred = model.predict(X)

fig, ax = plt.subplots(figsize=(8,5))
ax.scatter(X, y, color='blue', label="Actual Revenue")
ax.plot(X, y_pred, color='red', label="Regression Line")

# Highlight the predicted point on the plot if button clicked
if 'prediction' in locals():
    ax.scatter(temp, prediction, color='green', s=100, label="Your Prediction")

ax.set_xlabel("Temperature (°C)")
ax.set_ylabel("Revenue ($)")
ax.set_title("Ice Cream Revenue vs Temperature")
ax.legend()
ax.grid(True)

st.pyplot(fig)
