
import io
import requests
import speech_recognition as sr
from gtts import gTTS


# ==========================================
# 1. SPEECH TO TEXT
# ==========================================

def transcribe_audio(audio_file, language="en-IN"):
    try:
        if audio_file is None:
            return None, "Please record your voice first."

        audio_bytes = audio_file.getvalue()

        if not audio_bytes:
            return None, "The recorded audio is empty."

        recognizer = sr.Recognizer()
        recognizer.energy_threshold = 300
        recognizer.dynamic_energy_threshold = True

        with sr.AudioFile(io.BytesIO(audio_bytes)) as source:
            audio = recognizer.record(source)

        if len(audio.get_raw_data()) == 0:
            return None, "No speech was detected in the recording."

        text = recognizer.recognize_google(
            audio,
            language=language
        )

        return text, None

    except sr.UnknownValueError:
        return None, "Speech was unclear. Please speak slowly and try again."

    except sr.RequestError as error:
        return None, f"Google speech recognition unavailable: {error}"

    except Exception as error:
        return None, f"Audio processing error: {error}"


# ==========================================
# 2. TEXT TRANSLATION
# ==========================================

def translate_text(text, source="en", target="te"):

    if not text or not text.strip():
        return None, "Please enter some text."

    try:
        url = "https://api.mymemory.translated.net/get"

        response = requests.get(
            url,
            params={
                "q": text,
                "langpair": f"{source}|{target}"
            },
            timeout=15
        )

        response.raise_for_status()
        data = response.json()

        if data.get("responseStatus") != 200:
            return None, "Translation failed. Please try again."

        translated = data["responseData"]["translatedText"]

        return translated, None

    except requests.RequestException as error:
        return None, f"Translation service unavailable: {error}"

    except Exception as error:
        return None, f"Translation error: {error}"


# ==========================================
# 3. TEXT TO SPEECH
# ==========================================

def generate_speech(text, language="en"):

    if not text or not text.strip():
        return None

    try:
        audio_buffer = io.BytesIO()

        tts = gTTS(
            text=text,
            lang=language
        )

        tts.write_to_fp(audio_buffer)
        audio_buffer.seek(0)

        return audio_buffer.getvalue()

    except Exception:
        return None
