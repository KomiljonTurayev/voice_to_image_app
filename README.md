# Voice to Image Generator

A Python application that transforms voice commands into AI-generated images using Google's Gemini AI models.

## Architecture

```
Voice Input → Speech-to-Text → Prompt Enhancement → Image Generation → Display
   (Audio)      (Gemini)           (Gemini)      (Gemini 2.5 Flash Image) (Streamlit)
```

## Features

- Voice recording and transcription (English only)
- AI-powered prompt enhancement
- High-quality image generation
- Real-time progress tracking
- Clean, responsive UI
- Detailed logging

## Prerequisites

- Python 3.8 or higher
- Google AI Studio API key

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd SPEECH_TO_IMAGE
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment variables:
```bash
cp .env.example .env
```

5. Edit `.env` and add your Google API key:
```
GOOGLE_API_KEY=your_api_key_here
```

### Getting Google API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Click "Create API Key"
3. Copy the key and paste it in your `.env` file

## Usage

1. Start the application:
```bash
streamlit run app.py
```

2. Open your browser (usually http://localhost:8501)

3. Click the microphone button and speak your image idea in English

4. Click "Generate Image" and wait for processing

5. View the transcription, enhanced prompt, and generated image

6. Download the image if desired

## Project Structure

```
SPEECH_TO_IMAGE/
├── app.py                      # Streamlit UI
├── requirements.txt            # Dependencies
├── .env                        # Environment variables (create this)
├── .env.example               # Environment template
├── README.md                  # Documentation
├── src/
│   ├── services/
│   │   ├── speech_service.py  # Speech-to-text
│   │   ├── prompt_service.py  # Prompt enhancement
│   │   ├── image_service.py   # Image generation
│   │   └── orchestrator.py    # Pipeline coordination
│   ├── models/
│   │   └── request.py         # Data models
│   └── utils/
│       ├── config.py          # Configuration
│       └── logger.py          # Logging
└── temp/                      # Temporary files
```

## Models Used

- **Speech Recognition**: Gemini 2.5 Flash (multimodal audio processing)
- **Prompt Enhancement**: Gemini 2.5 Flash
- **Image Generation**: Gemini 2.5 Flash Image (native image generation)

## Example Usage

### Step 1: Record Audio
![Recording Interface](screenshots/step1_recording.png)

Click the audio input button and speak your image description:
> "A serene mountain landscape at sunset with a lake"

### Step 2: Processing
![Processing Status](screenshots/step2_processing.png)

The application shows real-time progress:
- Transcribing audio...
- Enhancing prompt...
- Generating image...

### Step 3: View Results
![Results Display](screenshots/step3_results.png)

**Transcript:**
```
A serene mountain landscape at sunset with a lake
```

**Enhanced Prompt:**
```
A breathtaking mountain landscape at golden hour, with snow-capped peaks
reflected in a crystal-clear alpine lake. Warm sunset colors painting the
sky in shades of orange and pink, dramatic lighting, photorealistic style,
high detail, 8k quality.
```

**Generated Image:**
The application displays your AI-generated image with download option.

## Troubleshooting

### API Key Issues
```
Configuration error: GOOGLE_API_KEY is not set
```
Solution: Ensure your `.env` file exists and contains a valid API key.

### Audio Transcription Fails
```
Error transcribing audio: Unable to transcribe audio
```
Solution: Speak clearly in English and ensure your microphone is working.

### Image Generation Fails
```
Error generating image: No images generated
```
Solution: Check your API quota and ensure the prompt is appropriate.

## Development

### Adding New Features

The application follows a clean service-layer architecture:

1. **Services**: Implement new services in `src/services/`
2. **Models**: Define data structures in `src/models/`
3. **UI**: Update Streamlit interface in `app.py`

### Logging

All operations are logged to console:
```python
from src.utils.logger import logger

logger.info("Your message")
logger.error("Error message")
```

## Deployment to Hugging Face Spaces

1. Create a new Space on [Hugging Face](https://huggingface.co/spaces)
2. Select "Streamlit" as the SDK
3. Upload all files
4. Add your `GOOGLE_API_KEY` in Space settings → Secrets
5. The app will automatically deploy

## License

MIT License

## Contributing

Contributions are welcome! Please follow the existing code style and architecture patterns.

## Technical Details

### Service Layer Pattern
Each service handles a specific responsibility:
- `SpeechService`: Audio transcription
- `PromptService`: Text enhancement
- `ImageService`: Image generation
- `VoiceToImageOrchestrator`: Pipeline coordination

### Error Handling
All services implement try-catch blocks and return structured error messages.

### Performance
- Average processing time: 10-20 seconds
- Supports audio up to 60 seconds
- Image resolution: High quality PNG output

## Support

For issues or questions, please open an issue in the repository.
