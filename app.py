
import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="BMI Calculator",
    page_icon="⚖️",
    layout="centered"
)

# Application Title
st.title("⚖️ BMI Calculator")
st.write("Calculate your Body Mass Index (BMI) using your height and weight.")

# User Input
st.header("Enter Your Information")

weight = st.number_input(
    "Enter your Weight (kg)",
    min_value=1.0,
    max_value=300.0,
    value=60.0,
    step=1.0
)

height = st.number_input(
    "Enter your Height (meters)",
    min_value=0.5,
    max_value=2.5,
    value=1.65,
    step=0.01
)

# BMI Calculation
if st.button("Calculate BMI"):

    bmi = weight / (height ** 2)

    st.header("Your BMI Result")

    st.metric("Your BMI", f"{bmi:.2f}")

    # BMI Categories
    if bmi < 18.5:
        category = "Underweight"
        advice = "Your weight is below the normal range."

    elif bmi < 25:
        category = "Normal Weight"
        advice = "Your BMI is within the normal range."

    elif bmi < 30:
        category = "Overweight"
        advice = "Your BMI is above the normal range."

    else:
        category = "Obese"
        advice = "Your BMI is in the obese range."

    st.success(f"Category: {category}")

    st.write(advice)

    # BMI Reference
    st.subheader("BMI Categories")

    st.write("""
    - Below 18.5: Underweight
    - 18.5 – 24.9: Normal Weight
    - 25 – 29.9: Overweight
    - 30 or above: Obese
    """)

    st.caption(
        "BMI is a screening measure, not a medical diagnosis. "
        "These standard adult categories may not be suitable for children, "
        "pregnant people, or everyone with different body compositions."
    )
