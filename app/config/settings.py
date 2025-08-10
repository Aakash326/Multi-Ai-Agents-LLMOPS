from dotenv import load_dotenv
import os

load_dotenv()

class Settings:
    TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

    ALLOWED_MODEL_NAMES =[
        "gpt-4o-mini",
        "gpt-5-mini",
    ]
settings=Settings()