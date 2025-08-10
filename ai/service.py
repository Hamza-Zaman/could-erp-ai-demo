from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="ERP AI Service")

class ForecastRequest(BaseModel):
    product_id: int
    current_stock: int
    avg_monthly_sales: float

@app.post("/predict")
def predict_demand(request: ForecastRequest):
    # Placeholder logic
    forecast = request.current_stock - (request.avg_monthly_sales * 2)
    recommendation = "Reorder" if forecast < 0 else "Sufficient stock"
    return {
        "product_id": request.product_id,
        "forecast_stock": forecast,
        "recommendation": recommendation
    }
