import google.generativeai as genai
from src.utils.config import Config
from src.utils.logger import logger


class ImageService:
    def __init__(self):
        genai.configure(api_key=Config.GOOGLE_API_KEY)
        self.model = genai.GenerativeModel(Config.IMAGE_MODEL)
        logger.info(f"ImageService initialized with model: {Config.IMAGE_MODEL}")

    def generate_image(self, prompt: str) -> bytes:
        try:
            logger.info("Starting image generation with Gemini")

            response = self.model.generate_content(prompt)

            if not response.candidates:
                raise Exception("No image generated")

            for part in response.candidates[0].content.parts:
                if hasattr(part, 'inline_data') and part.inline_data:
                    image_bytes = part.inline_data.data
                    logger.info("Image generation completed successfully")
                    return image_bytes

            raise Exception("No image data found in response")

        except Exception as e:
            error_msg = f"Error generating image: {str(e)}"
            logger.error(error_msg)
            raise Exception(error_msg)
