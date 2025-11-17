from fastapi import FastAPI
from app.create_checkout_session import create_checkout_session
from app.session_status import session_status
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings

app = FastAPI(title="Stripe in server")

app.add_middleware(
  CORSMiddleware,
  allow_origins=settings.ALLOWED_ORIGINS,
  allow_credentials=True,
  allow_methods=["*"],
  allow_headers=["*"],
)

@app.get("/")
async def root():
  return {"message": "Goodbye World"}

@app.post("/create-checkout-session")
async def route_create_checkout_session():
  return create_checkout_session()

@app.get("/session-status")
async def route_session_status(session_id: str):
  return session_status(session_id)