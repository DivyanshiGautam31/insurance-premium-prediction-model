#abhi tk hm request body ko pydantic model/class k through validation check krwa rhe the ab hm response ko bhi validate krwana chahte h toh uske liye hm ek naya pydantic model banayenge jo response ko validate krega 
from pydantic import BaseModel, Field
from typing import Dict


class PredictionResponse(BaseModel):
    predicted_category: str = Field(
        ..., description="Predicted Insurance Premium Category",
        json_schema_extra={"example": "medium"}
    )
    confidence: float = Field(
        ..., description="Confidence score of the prediction(0 to 1)",
        json_schema_extra={"example": 0.85}
    )
    class_probabilities: Dict[str,float] = Field(
        ..., description="Probabilities for each insurance premium category",
        examples={
            "low": 0.10,
            "medium": 0.85,
            "high": 0.05
        }
    )
    