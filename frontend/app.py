import streamlit as st
import requests

st.title("🚢 Titanic Survival Predictor")
st.write("Enter passenger details to predict survival")

# ---------------- INPUTS ----------------

age = st.number_input("Age", min_value=0, max_value=100, value=25)

fare = st.number_input("Fare", min_value=0.0, value=7.25)

pclass = st.selectbox("Pclass", [1, 2, 3])

sex = st.selectbox("Sex", ["male", "female"])

embarked = st.selectbox("Embarked", ["S", "C", "Q"])

family_size = st.number_input("Family Size", min_value=0, value=1)

# ---------------- BUTTON ----------------

if st.button("Predict"):

    payload = {
        "Age": age,
        "Fare": fare,
        "Pclass": pclass,
        "Sex": sex,
        "Embarked": embarked,
        "FamilySize": family_size
    }

    # FastAPI call
    response = requests.post("https://titanic-survival-predictor-neon.vercel.app/predict", json=payload)

    if response.status_code == 200:
        result = response.json()

        prediction = result.get("prediction", {})
        st.success(f"Predicted class: {prediction.get('predicted_class')}")
        st.write("Confidence:", prediction.get("confidence"))
        st.write("Class probabilities:", prediction.get("class_probabilities"))

    else:
        st.error(f"API Error: {response.status_code}")
        st.write(response.text)