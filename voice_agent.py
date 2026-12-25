"""Turn-based Sarvam voice interface. Only explicit button clicks call speech APIs."""

import base64
import io
import re
import wave
import requests
import streamlit as st
import sarvam_client as api


def post(route, **kwargs):
    key = api.get_api_key()
    if not key:
        raise ValueError
    response = requests.post(
        "https://api.sarvam.ai/" + route,
        headers={"api-subscription-key": key},
        timeout=35,
        **kwargs,
    )
    response.raise_for_status()
    return response.json()


def transcribe(data):
    with wave.open(io.BytesIO(data), "rb") as wav:
        if not 0 < wav.getnframes() <= 30 * wav.getframerate():
            raise ValueError
    text = post(
        "speech-to-text",
        files={"file": ("voice.wav", data, "audio/wav")},
        data={"model": "saaras:v4", "language_code": "unknown", "mode": "translate"},
    )["transcript"].strip()
    if not text:
        raise ValueError
    return text


def speak(text, language):
    payload = {
        "text": text,
        "model": "bulbul:v4-flash",
        "language_code": "en-IN" if language == "English" else "hi-IN",
        "output_audio_codec": "wav",
    }
    audio = base64.b64decode(
        post("text-to-speech", json=payload)["audios"][0], validate=True
    )
    if not audio.startswith(b"RIFF"):
        raise ValueError
    return audio


def error(exc):
    code = getattr(getattr(exc, "response", None), "status_code", None)
    message = {
        400: "Check speech model access and input format.",
        401: "Check the Sarvam key.",
        403: "Check Sarvam speech permissions.",
        402: "Check Sarvam credits.",
        429: "Rate limit reached. Retry later.",
    }.get(code, "Check the recording or connection and retry.")
    st.warning(f"Voice unavailable. {message} You can still type.")


def setup():
    choice = st.sidebar.radio(
        "Tutor mode", ["Text", "Voice"], horizontal=True, key="tutor_mode"
    )
    if choice == "Voice":
        st.sidebar.caption(
            "Record up to 30 seconds in Hindi or English. Transcribe sends audio to Sarvam. Listen sends the displayed text. Avoid personal details. Charges may apply."
        )
        if not api.get_api_key():
            st.sidebar.warning(
                "Set SARVAM_API_KEY in Streamlit Secrets and restart. Text mode is available."
            )


def enabled():
    return st.session_state.get("tutor_mode") == "Voice" and bool(api.get_api_key())


def dictate(label, key, limit):
    if not enabled():
        return
    clip = st.audio_input(label, key="mic_" + key)
    if clip is not None and st.button("Transcribe", key="send_" + key):
        try:
            text = transcribe(clip.getvalue())
            if limit == 18:
                text = re.sub(
                    r"^(?:my answer is |the answer is |minus |negative )",
                    lambda m: "-" if m[0] in ("minus ", "negative ") else "",
                    text.lower(),
                ).rstrip(".")
            if len(text) > limit:
                st.info(
                    "Transcript too long. Try a shorter recording or type your answer."
                )
            else:
                st.session_state[key] = text
                st.caption(
                    "Review the English transcript below before submitting. Use digits for numbers."
                )
        except Exception as exc:
            error(exc)


def listen(text, key, language="English"):
    if not enabled():
        return
    token = (key, text, language)
    if st.button("Listen", key="listen_" + key):
        try:
            st.session_state.voice_replay = (token, speak(text, language))
        except Exception as exc:
            error(exc)
    saved = st.session_state.get("voice_replay")
    if saved and saved[0] == token:
        st.audio(saved[1], format="audio/wav")
