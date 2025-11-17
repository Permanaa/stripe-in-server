from dotenv import load_dotenv
import os

load_dotenv()

def get_env_list(key: str):
  value = os.getenv(key, "")
  return [v.strip() for v in value.split(",") if v.strip()]

class Settings:
  STRIPE_SECRET_KEY: str = os.getenv("STRIPE_SECRET_KEY", "")
  STRIPE_RETURN_URL: str = os.getenv("STRIPE_RETURN_URL", "")
  ALLOWED_ORIGINS = get_env_list("ALLOWED_ORIGINS")

settings = Settings()