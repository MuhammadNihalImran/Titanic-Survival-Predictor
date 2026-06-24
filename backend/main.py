from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.user_input import InputData 
from schema.prediction_response import PredictionResponse
from model.predict import predict_output, model_version, model

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Welcome to the Titanic Survival Prediction API. Use the /predict endpoint to get predictions."}

@app.get("/healthcheck")
def healthcheck():
    return {
        "status": "ok",
        'model_version': model_version,     
        'model_loaded': model is not None
        }

@app.post("/predict",response_model=PredictionResponse)
def predict(data: InputData):
    # Prepare the input data for prediction
    user_input = {
        "Age": data.Age,
        "Fare": data.Fare,
        "Pclass_2": data.Pclass_2,
        "Pclass_3": data.Pclass_3,
        "Sex_male": data.Sex_male,
        "Embarked_Q": data.Embarked_Q,
        "Embarked_S": data.Embarked_S,
        "family_size_Large": data.family_size_Large,
        "family_size_Medium": data.family_size_Medium
    }
    # Make the prediction
    try:
        prediction = predict_output(user_input)
        return JSONResponse(status_code=200, content={"prediction": prediction})
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})



