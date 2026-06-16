from fastapi import FastAPI
import random
import asyncio

app = FastAPI()

@app.post("/process-payment")
async def process_payment():

    
    await asyncio.sleep(10)
    # wallet = 100
    # req_money = 50
    # money_left = wallet-req_money
    # if money_left>=0:
    #     success = True
    # else:
    #     success = False
    success = True
    if success:
        return {
            "status": "success",
            "message": "Payment completed"
        }

    return {
        "status": "failed",
        "message": "Payment failed"
    }