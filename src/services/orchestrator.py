from src.services.speech_service import SpeechService
from src.services.prompt_service import PromptService
from src.services.image_service import ImageService
from src.models.request import ProcessingResult
from src.utils.logger import logger
from src.utils.config import Config


class VoiceToImageOrchestrator:
    def __init__(self):
        self.speech_service = SpeechService()
        self.prompt_service = PromptService()
        self.image_service = ImageService()
        logger.info("VoiceToImageOrchestrator initialized")

    def process(self, audio_bytes: bytes) -> ProcessingResult:
        result = ProcessingResult(
            speech_model=Config.SPEECH_MODEL,
            prompt_model=Config.PROMPT_MODEL,
            image_model=Config.IMAGE_MODEL
        )

        try:
            logger.info("=== Starting Voice-to-Image Pipeline ===")

            logger.info("Step 1: Transcribing audio...")
            result.transcript = self.speech_service.transcribe_audio(audio_bytes)

            if not result.transcript or result.transcript == 'Unable to transcribe audio':
                result.error = "Failed to transcribe audio"
                return result

            logger.info("Step 2: Enhancing prompt...")
            result.enhanced_prompt = self.prompt_service.enhance_prompt(result.transcript)

            logger.info("Step 3: Generating image...")
            result.image_data = self.image_service.generate_image(result.enhanced_prompt)

            logger.info("=== Pipeline completed successfully ===")
            return result

        except Exception as e:
            result.error = str(e)
            logger.error(f"Pipeline failed: {str(e)}")
            return result
