import joblib
import pandas as pd
# load model
model = joblib.load("model/model.pkl")

class_labels = model.classes_.tolist()

model_version = "1.0.0"

def predict_output(user_input:dict):
    # Prepare the input data for prediction
    input_df = pd.DataFrame([user_input])
    # Make the prediction
    predict_class = model.predict(input_df)[0]

    #Get probabilities for each class
    predict_proba = model.predict_proba(input_df)[0]
    confidence = max(predict_proba)

    # create a dictionary to hold the class probabilities
    # Convert NumPy scalars to native Python types for JSON-safe responses.
    class_prob = {
        int(label): float(round(prob, 4))
        for label, prob in zip(class_labels, predict_proba)
    }

    return {
        "predicted_class": int(predict_class),
        "confidence": float(round(confidence, 4)),
        "class_probabilities": class_prob
    }
    