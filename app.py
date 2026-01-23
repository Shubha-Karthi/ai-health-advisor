import os
import streamlit as st
import google.generativeai as genai

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("models/gemini-flash-latest")

def calculate_bmi(weight, height_cm):
    height_m = height_cm / 100
    return round(weight / (height_m ** 2), 2)

def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal weight"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"

def generate_health_tips(age, bmi, condition, activity, diet):
    prompt = f"""
You are a professional health advisor.

Age: {age}
BMI: {bmi}
Condition: {condition}
Activity Level: {activity}
Diet Type: {diet}

Give exactly 5 simple health tips.
"""
    response = model.generate_content(prompt)
    return response.text

st.title("🩺 AI Health Advisor")

age = st.number_input("Age", 10, 100)
height = st.number_input("Height (cm)", 100.0, 250.0)
weight = st.number_input("Weight (kg)", 30.0, 200.0)

activity = st.selectbox("Activity Level", ["Sedentary", "Moderately Active", "Active"])
diet = st.selectbox("Diet Type", ["Vegetarian", "Non-Vegetarian", "Vegan"])

if st.button("Analyze Health"):
    bmi = calculate_bmi(weight, height)
    condition = bmi_category(bmi)

    st.write(f"**BMI:** {bmi}")
    st.write(f"**Condition:** {condition}")

    tips = generate_health_tips(age, bmi, condition, activity, diet)
    st.subheader("Health Tips")
    st.write(tips)

