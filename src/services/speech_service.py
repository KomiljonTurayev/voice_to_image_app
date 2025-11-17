import google.generativeai as genai
from src.utils.config import Config
from src.utils.logger import logger
import tempfile
import os


class SpeechService:
    def __init__(self):
        genai.configure(api_key=Config.GOOGLE_API_KEY)
        self.model = genai.GenerativeModel(Config.SPEECH_MODEL)
        logger.info("SpeechService initialized")

    def transcribe_audio(self, audio_bytes: bytes) -> str:
        temp_file_path = None
        uploaded_file = None

        try:
            logger.info("Starting audio transcription")

            with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as temp_file:
                temp_file.write(audio_bytes)
                temp_file_path = temp_file.name

            logger.info("Uploading audio file to Gemini")
            uploaded_file = genai.upload_file(path=temp_file_path)

            prompt = "Transcribe this audio accurately. Only return the transcribed text, nothing else."

            logger.info("Requesting transcription from Gemini")
            response = self.model.generate_content([prompt, uploaded_file])

            transcript = response.text.strip()
            logger.info(f"Transcription completed: {transcript[:100]}...")

            return transcript

        except Exception as e:
            error_msg = f"Error transcribing audio: {str(e)}"
            logger.error(error_msg)
            raise Exception(error_msg)

        finally:
            if temp_file_path and os.path.exists(temp_file_path):
                os.remove(temp_file_path)
                logger.info("Temporary audio file deleted")

            if uploaded_file:
                try:
                    genai.delete_file(uploaded_file.name)
                    logger.info("Uploaded file deleted from Gemini")
                except:
                    pass
