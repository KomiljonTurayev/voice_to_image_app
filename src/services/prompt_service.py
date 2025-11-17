import google.generativeai as genai
from src.utils.config import Config
from src.utils.logger import logger


class PromptService:
    def __init__(self):
        genai.configure(api_key=Config.GOOGLE_API_KEY)
        self.model = genai.GenerativeModel(Config.PROMPT_MODEL)
        logger.info(f"PromptService initialized with model: {Config.PROMPT_MODEL}")

    def enhance_prompt(self, user_text: str) -> str:
        try:
            logger.info("Starting prompt enhancement")

            system_prompt = """You are an expert prompt engineer for image generation models.
            Convert the user's request into a detailed, optimized prompt for an AI image generator.

            Guidelines:
            - Be descriptive and specific about visual elements
            - Include details about style, lighting, composition, colors
            - Maintain the core intent of the user's request
            - Keep it concise but detailed (2-4 sentences)
            - Only return the enhanced prompt, nothing else

            User request: """

            response = self.model.generate_content(system_prompt + user_text)

            enhanced_prompt = response.text.strip()

            logger.info(f"Prompt enhanced: {enhanced_prompt[:100]}...")
            return enhanced_prompt

        except Exception as e:
            error_msg = f"Error enhancing prompt: {str(e)}"
            logger.error(error_msg)
            raise Exception(error_msg)
