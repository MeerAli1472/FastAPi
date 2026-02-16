from fastapi import APIRouter
from schemas.user_input import UserInput
from services.prediction_service import predict_insurance
from fastapi.responses import JSONResponse

router = APIRouter()

@router.post("/predict")
def predict_premium(data: UserInput):
    # Convert Pydantic object to dict
    input_data = {
        'bmi': float(data.bmi),
        'age_group': str(data.age_group),
        'lifestyle_risk': str(data.lifestyle_risk),
        'city_tier': int(data.city_tier),
        'income_lpa': float(data.income_lpa),
        'occupation': str(data.occupation)
    }

    # Get prediction from service
    prediction = predict_insurance(input_data)

    return JSONResponse(status_code=200, content={"response": prediction})
