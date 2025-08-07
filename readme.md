# Real-Time Language Translator

A Streamlit web app that listens to your speech, translates it between selected languages, and plays back the translated speech.

---

## Features

- Real-time speech recognition using microphone input.
- Language translation via Google Translate backend through `deep-translator`.
- Text-to-speech playback of translated text using Google Text-to-Speech (`gTTS`) and `pygame`.
- Interactive UI with language selection and Start/Stop controls.

---

## Demo

Run the app locally and communicate in your native language. Hear the translation in the target language!

---

## Installation

### Prerequisites

- Python 3.8 or higher (tested on Python 3.13)
- Microphone connected and accessible by your system

### Install required packages

pip install -r requirements.txt

> **Note:** Installing `PyAudio` can sometimes be tricky on Windows. If you run into issues, download the appropriate wheel from [Unofficial Windows Binaries](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio) and install via:

pip install path\to\PyAudio‑<version>‑cp<python_version>-win_amd64.whl

---

## How to Run

1. Navigate to the project directory in your terminal:

cd /path/to/your/project

2. Run the Streamlit app with:

streamlit run main.py

or to explicitly use Python 3.13 interpreter on Windows:

C:\Python313\python.exe -m streamlit run main.py


3. The app will open in your default browser at:

http://localhost:8501

---

## Usage

1. Select the **source language** (the language you will speak).
2. Select the **target language** (the language to translate to).
3. Click **Start Translation** to begin listening to your microphone.
4. Speak clearly; the app listens up to 10 seconds per snippet.
5. Playback of translated speech plays automatically.
6. Click **Stop Translation** to halt listening.

---

## Requirements

| Package           | Purpose                             |
|-------------------|-----------------------------------|
| streamlit         | Web app framework                 |
| deep-translator   | Translation service wrapper       |
| gtts              | Google Text-to-Speech             |
| pygame            | Playing audio files               |
| SpeechRecognition | Speech to text recognition        |
| PyAudio           | Access microphone audio input     |

---

## Troubleshooting

- **PyAudio installation:** If pip install fails on Windows, use the prebuilt wheels mentioned above.
- **Microphone access errors:** Make sure your OS permissions allow microphone access.
- **No sound playback:** Check your system audio settings and ensure `pygame` plays audio correctly.
- **Dependencies/version conflicts:** Consider using a virtual environment for isolated setup:

python -m venv venv
venv\Scripts\activate # Windows
pip install -r requirements.txt



---

## Author
M R Sree Akshaya

