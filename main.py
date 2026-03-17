from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

import bot


app = FastAPI(
    title="WhatsApp OTP service",
    version="1.0.0")


# Request model
class OtpRequest(BaseModel):
    phoneNumber: str
    message: str


@app.get("/")
def root():
    return {"status": "OTP API running"}


@app.post("/send-otp")
def send_otp(payload: OtpRequest):
    try:
        crawler = bot.InitBot()
        crawler.sendOtp(payload.phoneNumber, payload.message)
        return {"status": "OTP sent"}
    except Exception as e:
        raise HTTPException(status_code=500, detail="Failed to send OTP")
