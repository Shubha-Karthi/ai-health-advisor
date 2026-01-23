import os
import streamlit as st
import google.generativeai as genai

# ---------------- CONFIG ----------------
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("models/gemini-flash-latest")

# ---------------- FUNCTIONS ----------------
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
Health Condition: {condition}
Activity Level: {activity}
Diet Type: {diet}

Give exactly 5 simple, practical health tips in numbered points.
"""

    response = model.generate_content(prompt)

    if response.candidates:
        return response.candidates[0].content.parts[0].text
    else:
        return "Unable to generate health tips right now."

# ---------------- UI ----------------
st.set_page_config(page_title="AI Health Advisor", page_icon="🩺")
st.title("🩺 AI Health Advisor")

age = st.number_input("Age", 10, 100)
height = st.number_input("Height (cm)", 100.0, 250.0)
weight = st.number_input("Weight (kg)", 30.0, 200.0)

activity = st.selectbox("Activity Level", ["Sedentary", "Moderately Active", "Active"])
diet = st.selectbox("Diet Type", ["Vegetarian", "Non-Vegetarian", "Vegan"])

if st.button("Analyze Health"):
    bmi = calculate_bmi(weight, height)
    condition = bmi_category(bmi)

    st.success(f"BMI: {bmi}")
    st.info(f"Condition: {condition}")

    with st.spinner("Generating personalized health tips..."):
        tips = generate_health_tips(age, bmi, condition, activity, diet)

    st.subheader("💡 Personalized Health Tips")
    st.write(tips)
