from dataclasses import dataclass
from typing import Optional


@dataclass
class ProcessingResult:
    transcript: Optional[str] = None
    enhanced_prompt: Optional[str] = None
    image_data: Optional[bytes] = None
    error: Optional[str] = None
    speech_model: str = "Google Speech-to-Text"
    prompt_model: str = "Gemini"
    image_model: str = "Imagen"

    def is_success(self) -> bool:
        return self.error is None and self.image_data is not None
