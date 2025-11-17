# Quick Start Guide

## Setup (5 minutes)

1. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure API key:
```bash
cp .env.example .env
```

4. Edit `.env` and add your Google API key:
```
GOOGLE_API_KEY=your_key_from_google_ai_studio
```

## Run Application

```bash
./run.sh
```

Or manually:
```bash
streamlit run app.py
```

## First Test

1. Open browser at http://localhost:8501
2. Click microphone button
3. Say: "A beautiful sunset over mountains"
4. Click "Generate Image"
5. Wait 10-20 seconds
6. View your generated image

## Architecture Flow

```
User Voice Input
      ↓
[Audio Recording]
      ↓
[Speech Service] → Gemini 2.5 Flash → Transcript
      ↓
[Prompt Service] → Gemini 2.5 Flash → Enhanced Prompt
      ↓
[Image Service] → Gemini 2.5 Flash Image → Generated Image
      ↓
Display Results
```

## Key Files

- `app.py` - Streamlit UI and main application logic
- `src/services/orchestrator.py` - Pipeline coordination
- `src/services/speech_service.py` - Audio transcription
- `src/services/prompt_service.py` - Prompt enhancement
- `src/services/image_service.py` - Image generation
- `src/utils/config.py` - Configuration management
- `src/utils/logger.py` - Logging system

## Troubleshooting

**Problem**: API key error
**Solution**: Check .env file has correct key from Google AI Studio

**Problem**: Audio not transcribing
**Solution**: Speak clearly in English, check microphone permissions

**Problem**: Image not generating
**Solution**: Check API quota, ensure prompt is appropriate

## Next Steps

- Customize models in `src/utils/config.py`
- Modify prompt enhancement in `src/services/prompt_service.py`
- Deploy to Hugging Face Spaces (see README)
