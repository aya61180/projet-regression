from pathlib import Path

import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field

# Chargement du modèle une seule fois, au démarrage
MODEL_PATH = Path(__file__).parent / "model.joblib"
model = joblib.load(MODEL_PATH)

app = FastAPI(
    title="API de prédiction des ventes",
    description="Prédit les ventes à partir des budgets TV, Radio et Newspaper.",
    version="1.0.0",
)


class AdvertisingInput(BaseModel):
    TV: float = Field(..., ge=0, description="Budget TV", examples=[150])
    Radio: float = Field(..., ge=0, description="Budget Radio", examples=[30])
    Newspaper: float = Field(..., ge=0, description="Budget Newspaper", examples=[20])


@app.get("/")
def accueil():
    return {"message": "API opérationnelle. Va sur /docs pour tester."}


@app.post("/predict")
def predict(data: AdvertisingInput):
    X = pd.DataFrame([data.model_dump()])
    prediction = model.predict(X)[0]
    return {"ventes_predites": round(float(prediction), 2)}