import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

    SPEECH_MODEL = "gemini-2.5-flash"
    SPEECH_LANGUAGE = "en-US"

    PROMPT_MODEL = "gemini-2.5-flash"
    IMAGE_MODEL = "gemini-2.5-flash-image"

    MAX_AUDIO_DURATION = 60
    SAMPLE_RATE = 16000

    @classmethod
    def validate(cls):
        if not cls.GOOGLE_API_KEY:
            raise ValueError("GOOGLE_API_KEY is not set in environment variables")
        return True
