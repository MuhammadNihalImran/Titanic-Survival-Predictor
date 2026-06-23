from pydantic import BaseModel,Field

class PredictionResponse(BaseModel):
    prediction: int = Field(
        ...,
        description="Predicted survival status (0 or 1)"
    ),
    confidence: float = Field(
        ...,
        description="Confidence score for the prediction (0.0 to 1.0)"
    ),
    class_probabilities: dict = Field(
        ...,
        description="Probabilities for each class (0 and 1)"
    )

    

