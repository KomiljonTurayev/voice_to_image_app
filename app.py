import streamlit as st
import time
from io import BytesIO
from PIL import Image

from src.services.orchestrator import VoiceToImageOrchestrator
from src.utils.config import Config
from src.utils.logger import logger


st.set_page_config(
    page_title="Voice to Image Generator",
    page_icon="🎙️",
    layout="wide"
)


def initialize_session_state():
    if 'processing' not in st.session_state:
        st.session_state.processing = False
    if 'result' not in st.session_state:
        st.session_state.result = None
    if 'orchestrator' not in st.session_state:
        try:
            Config.validate()
            st.session_state.orchestrator = VoiceToImageOrchestrator()
        except ValueError as e:
            st.error(f"Configuration error: {str(e)}")
            st.stop()


def render_header():
    st.title("Voice to Image Generator")
    st.markdown("Transform your voice into stunning images using AI")
    st.divider()


def render_audio_input():
    st.subheader("Step 1: Record Your Voice")
    audio_data = st.audio_input("Speak your image idea (English only)")
    return audio_data


def render_processing_status(stage: str, progress: int):
    stages = {
        "transcribing": "Transcribing your voice...",
        "enhancing": "Enhancing your prompt...",
        "generating": "Generating your image..."
    }

    st.info(f"Processing: {stages.get(stage, 'Working...')}")
    progress_bar = st.progress(progress)

    return progress_bar


def render_result(result):
    if result.error:
        st.error(f"Error: {result.error}")
        return

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Processing Details")

        st.markdown("**Models Used:**")
        st.write(f"- Speech: {result.speech_model}")
        st.write(f"- Prompt Enhancement: {result.prompt_model}")
        st.write(f"- Image Generation: {result.image_model}")

        st.markdown("**Transcript:**")
        st.info(result.transcript)

        st.markdown("**Enhanced Prompt:**")
        st.success(result.enhanced_prompt)

    with col2:
        st.subheader("Generated Image")
        if result.image_data:
            image = Image.open(BytesIO(result.image_data))
            st.image(image, use_container_width=True)

            st.download_button(
                label="Download Image",
                data=result.image_data,
                file_name="generated_image.png",
                mime="image/png"
            )


def process_audio(audio_bytes: bytes):
    try:
        start_time = time.time()

        progress_placeholder = st.empty()
        status_placeholder = st.empty()

        with progress_placeholder:
            with st.spinner("Transcribing audio..."):
                time.sleep(0.5)

        with status_placeholder:
            st.info("Step 1/3: Transcribing audio...")
        progress_bar = st.progress(33)

        time.sleep(1)

        with status_placeholder:
            st.info("Step 2/3: Enhancing prompt...")
        progress_bar.progress(66)

        time.sleep(1)

        with status_placeholder:
            st.info("Step 3/3: Generating image...")
        progress_bar.progress(100)

        result = st.session_state.orchestrator.process(audio_bytes)

        elapsed_time = time.time() - start_time
        logger.info(f"Total processing time: {elapsed_time:.2f} seconds")

        progress_placeholder.empty()
        status_placeholder.empty()

        return result

    except Exception as e:
        logger.error(f"Error processing audio: {str(e)}")
        st.error(f"An error occurred: {str(e)}")
        return None


def main():
    initialize_session_state()
    render_header()

    audio_data = render_audio_input()

    if audio_data and not st.session_state.processing:
        if st.button("Generate Image", type="primary", use_container_width=True):
            st.session_state.processing = True
            st.divider()

            audio_bytes = audio_data.getvalue()
            logger.info(f"Received audio data: {len(audio_bytes)} bytes")

            result = process_audio(audio_bytes)

            if result:
                st.session_state.result = result
                st.session_state.processing = False
                st.rerun()

    if st.session_state.result and not st.session_state.processing:
        st.divider()
        render_result(st.session_state.result)

    with st.sidebar:
        st.header("About")
        st.markdown("""
        This application converts voice commands into AI-generated images.

        **How it works:**
        1. Record your voice describing an image
        2. AI transcribes your speech
        3. AI enhances your description
        4. AI generates the image
        """)

        st.divider()

        st.header("Settings")
        st.write(f"Prompt Model: {Config.PROMPT_MODEL}")
        st.write(f"Image Model: {Config.IMAGE_MODEL}")

        if st.button("Clear Results"):
            st.session_state.result = None
            st.session_state.processing = False
            st.rerun()


if __name__ == "__main__":
    main()
