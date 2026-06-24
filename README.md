# 🚢 Titanic Survival Predictor

A modern Machine Learning web application that predicts a passenger's survival probability on the Titanic. The project is designed with a decoupled architecture featuring a **FastAPI backend API** that serves the predictions and a **Streamlit frontend interface** for user interaction.

---

## 🏗️ Project Architecture

The project separates concerns by separating the machine learning inference, API hosting, and frontend UI:

```
Titanic-Survival-Predictor/
├── frontend/
│   └── app.py                  # Streamlit Web UI
├── model/
│   ├── model.pkl               # Trained Scikit-Learn Model
│   └── predict.py              # Prediction pipeline & inference logic
├── schema/
│   ├── user_input.py           # Pydantic input validation & feature extraction
│   └── prediction_response.py  # Pydantic output validation schema
├── main.py                     # FastAPI backend application
├── requirements.txt            # Python dependencies
└── README.md                   # Project documentation
```

### Flow of Data

```mermaid
graph TD
    User([User Input in Streamlit]) -->|1. Submit details| Frontend[Streamlit Frontend]
    Frontend -->|2. POST JSON payload| API[FastAPI Backend /predict]
    API -->|3. Validate & Map Inputs| Pydantic[Pydantic Schema / Computed Fields]
    Pydantic -->|4. Feature-engineered dict| Predictor[Model Predictor]
    Predictor -->|5. Predict class & probabilities| Model[(Trained Model.pkl)]
    Model -->|6. Inference output| Predictor
    Predictor -->|7. Return prediction dict| API
    API -->|8. Return JSON Response| Frontend
    Frontend -->|9. Display Results| User
```

---

## ⚡ Key Features

- **Automated Feature Engineering**: Uses Pydantic's `@computed_field` decorators to automatically perform one-hot encoding (e.g., `Sex_male`, `Pclass_2`, `Pclass_3`, `Embarked_Q`, `Embarked_S`) and binning (`family_size_Large`, `family_size_Medium`) on-the-fly when parsing the API request.
- **Robust Validation**: Ensures incoming API requests conform strictly to boundaries (e.g., age between 0 and 120, fare positive, correct options for class/gender/embarkation port).
- **Interactive UI**: A simple, user-friendly Streamlit dashboard to test predictions in real-time.
- **Detailed Inference**: Provides the final prediction (Survived/Died) along with a confidence score and class-by-class probabilities.

---

## 🛠️ Setup & Installation

### Prerequisites

Make sure you have Python 3.10+ installed on your machine.

### 1. Clone & Navigate to the Project
```bash
cd Titanic-Survival-Predictor
```

### 2. Create a Virtual Environment
```bash
# Windows
python -m venv myenv
myenv\Scripts\activate

# macOS / Linux
python3 -m venv myenv
source myenv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 🚀 Running the Application

To run the complete application, you need to start both the backend API server and the frontend UI.

### Step 1: Start the FastAPI Backend
Run the backend server using Uvicorn:
```bash
uvicorn main:app --reload
```
The backend API will be running at `http://127.0.0.1:8000`. You can visit `http://127.0.0.1:8000/docs` to view the interactive Swagger API documentation.

### Step 2: Start the Streamlit Frontend
In a new terminal window (with the virtual environment active), run:
```bash
streamlit run frontend/app.py
```
This will spin up the Streamlit server and automatically open the application in your browser (usually at `http://localhost:8501`).

---

## 🔌 API Documentation

### 1. Healthcheck
* **Endpoint**: `/healthcheck`
* **Method**: `GET`
* **Response**:
  ```json
  {
    "status": "ok",
    "model_version": "1.0.0",
    "model_loaded": true
  }
  ```

### 2. Predict Survival
* **Endpoint**: `/predict`
* **Method**: `POST`
* **Request Payload**:
  ```json
  {
    "Age": 25,
    "Fare": 7.25,
    "Pclass": 3,
    "Sex": "male",
    "Embarked": "S",
    "FamilySize": 1
  }
  ```
* **Response**:
  ```json
  {
    "prediction": {
      "predicted_class": 0,
      "confidence": 0.8921,
      "class_probabilities": {
        "0": 0.8921,
        "1": 0.1079
      }
    }
  }
  ```

---

## 🧠 Model Details

The machine learning model (`model.pkl`) is trained to predict passenger survival based on:
- Demographics (`Age`, `Sex`)
- Socioeconomic indicators (`Pclass`, `Fare`)
- Travel details (`Embarked`, computed `FamilySize` categories)

The input schema dynamically transforms user inputs into the 9 binary/numeric features expected by the model pipeline:
- `Age`
- `Fare`
- `Pclass_2`, `Pclass_3`
- `Sex_male`
- `Embarked_Q`, `Embarked_S`
- `family_size_Large`, `family_size_Medium`
