# uvicorn src.api:app --reload

import uvicorn
from fastapi import FastAPI, HTTPException, WebSocket
from pydantic import BaseModel
import joblib
from datetime import datetime
from src.streaming import generate_random_transaction
import asyncio

class Transaction(BaseModel):
    amount: float
    postcode: str

map = {
        "SW1A 1AA": 0, 
        "M1 1AE": 1, 
        "B1 1AA": 2, 
        "EH1 1AA": 3, 
        "G1 1AA": 4, 
        "L1 1AA": 5, 
        "LS1 1AA": 6, 
        "NE1 1AA": 7
    }

app = FastAPI()
model = joblib.load("data/processed/isolation_forest_model.pkl")

@app.get("/health")  
def health_check():  
    return {"status": "healthy"}

@app.post("/predict")
def predict(transaction: Transaction):
    now = datetime.now()
    hour = now.hour
    day = now.day

    if transaction.postcode not in map:
        raise HTTPException(
            status_code = 404, detail = f"Postcode {transaction.postcode} does not exist."
        )

    encoded_postcode = map[transaction.postcode]

    data = [
        [transaction.amount, encoded_postcode, hour, day]
        ]

    predictions = model.predict(data)
    result = predictions[0]
    is_anomaly = result == -1

    return {"is_anomaly": bool(is_anomaly)}

@app.websocket("/stream")
async def stream(websocket: WebSocket):
    await websocket.accept()
    
    while True:
        transaction = generate_random_transaction()
        
        now = datetime.now()
        hour = now.hour
        day = now.day

        encoded_postcode = map[transaction["postcode"]]

        data = [
            [transaction["amount"], encoded_postcode, hour, day]
            ]
        
        predictions = model.predict(data)
        result = predictions[0]
        is_anomaly = result == -1
        
        await websocket.send_json({"amount": transaction["amount"], "postcode": transaction["postcode"], "is_anomaly": bool(is_anomaly)})
        
        await asyncio.sleep(2)