import streamlit as st

# App title
st.title("BMI Calculator 🏋️‍♂️")

# User inputs
st.subheader("Enter your details:")
weight = st.number_input("Weight (kg)", min_value=1.0, max_value=300.0, value=70.0)
height = st.number_input("Height (cm)", min_value=50.0, max_value=250.0, value=170.0)

# Calculate BMI
if st.button("Calculate BMI"):
    height_m = height / 100
    bmi = weight / (height_m ** 2)
    st.success(f"Your BMI is: {bmi:.2f}")

    # BMI category
    if bmi < 18.5:
        st.warning("You are underweight.")
    elif bmi < 24.9:
        st.info("You have a normal weight. 👍")
    elif bmi < 29.9:
        st.warning("You are overweight.")
    else:
        st.error("You are obese.")
