from fastapi import FastAPI, HTTPException
import httpx

app = FastAPI()

@app.get("/")
async def home():
    return {
        "message": "Payment Portal"
    }

@app.post("/make-payment")
async def make_payment():

    async with httpx.AsyncClient() as client:

        response = await client.post(
            "http://localhost:8001/process-payment"
        )

    result = response.json()

    if result["status"] == "failed":

        raise HTTPException(
            status_code=402,
            detail="Payment Failed"
        )

    return {
        "payment_status": "success",
        "processor_response": result
    }
    