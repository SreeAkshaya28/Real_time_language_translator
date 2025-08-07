import os
import time
import pygame
from gtts import gTTS
import streamlit as st
import speech_recognition as sr
from deep_translator import GoogleTranslator

# Initialize pygame mixer once
pygame.mixer.init()

def text_to_speech(text, lang_code):
    tts = gTTS(text=text, lang=lang_code, slow=False)
    filename = "temp_audio.mp3"
    tts.save(filename)
    audio = pygame.mixer.Sound(filename)
    audio.play()
    time.sleep(audio.get_length() + 0.5)  # Wait for playback
    os.remove(filename)

def recognize_speech(recognizer, microphone, language_code):
    with microphone as source:
        st.text("Listening...")
        audio = recognizer.listen(source, phrase_time_limit=10)
    try:
        st.text("Recognizing...")
        text = recognizer.recognize_google(audio, language=language_code)
        return text
    except sr.UnknownValueError:
        st.warning("Sorry, could not understand the audio.")
        return None
    except sr.RequestError as e:
        st.error(f"Speech recognition service error: {str(e)}")
        return None

def main():
    st.title("Real-Time Language Translator")

    # Create translator instance first
    translator_instance = GoogleTranslator(source='auto', target='en')
    supported_languages = translator_instance.get_supported_languages(as_dict=True)
    # supported_languages is a dict: { 'english': 'en', 'spanish': 'es', ... }

    # Prepare language lists and maps for UI
    language_names = sorted([name.capitalize() for name in supported_languages.keys()])
    language_code_map = {name.capitalize(): code for name, code in supported_languages.items()}

    # Select source and target languages
    from_lang = st.selectbox("Select Source Language", language_names, index=language_names.index("English") if "English" in language_names else 0)
    to_lang = st.selectbox("Select Target Language", language_names, index=language_names.index("Hindi") if "Hindi" in language_names else 0)

    from_code = language_code_map[from_lang]
    to_code = language_code_map[to_lang]

    if 'is_running' not in st.session_state:
        st.session_state.is_running = False

    start_button = st.button("Start Translation")
    stop_button = st.button("Stop Translation")

    if start_button:
        st.session_state.is_running = True
    if stop_button:
        st.session_state.is_running = False

    recognizer = sr.Recognizer()
    microphone = sr.Microphone()

    output_placeholder = st.empty()

    if st.session_state.is_running:
        # Perform one iteration on each rerun to avoid blocking the Streamlit event loop
        recognized_text = recognize_speech(recognizer, microphone, from_code)
        if recognized_text:
            output_placeholder.text(f"Recognized Text: {recognized_text}")

            # Translate the recognized text
            try:
                translator = GoogleTranslator(source=from_code, target=to_code)
                translated_text = translator.translate(recognized_text)
                output_placeholder.text(f"Translated Text: {translated_text}")

                # Convert translated text to speech
                text_to_speech(translated_text, to_code)
            except Exception as e:
                st.error(f"Translation Error: {e}")

        # Rerun the app to listen again automatically
        st.rerun()


if __name__ == "__main__":
    main()
