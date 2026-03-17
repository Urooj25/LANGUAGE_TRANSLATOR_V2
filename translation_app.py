import streamlit as st
from deep_translator import GoogleTranslator
import pyttsx3

# =========================
# App Setup
# =========================
st.set_page_config(page_title="🌐 Language Translator", page_icon="🌏", layout="wide")
st.markdown("<h1 style='text-align:center; color:#1F77B4;'>🌐 Language Translation Tool</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Translate text between multiple languages instantly!</p>", unsafe_allow_html=True)

# =========================
# Text-to-Speech Setup
# =========================
engine = pyttsx3.init()

# =========================
# Supported Languages Fix
# =========================
# Create a dummy instance to get languages
translator_instance = GoogleTranslator(source='auto', target='en')
all_languages = translator_instance.get_supported_languages(as_dict=True)
languages = {name.title(): code for name, code in all_languages.items()}

# Optional flags (limited for demonstration)
flags = {
    "English": "🇬🇧",
    "Urdu": "🇵🇰",
    "Spanish": "🇪🇸",
    "French": "🇫🇷",
    "Arabic": "🇸🇦",
    "Hindi": "🇮🇳",
    "German": "🇩🇪"
}

# =========================
# User Input
# =========================
st.markdown("### 📝 Enter Text")
text_to_translate = st.text_area("", height=150)

col1, col2 = st.columns(2)
with col1:
    src_lang = st.selectbox("Source Language", ["auto"] + sorted(languages.keys()))
with col2:
    target_lang = st.selectbox(
        "Target Language",
        sorted(languages.keys()),
        index=list(languages.keys()).index("English")
    )

# =========================
# Initialize History
# =========================
if "history" not in st.session_state:
    st.session_state.history = []

# =========================
# Translate Button
# =========================
if st.button("Translate"):
    if not text_to_translate.strip():
        st.warning("⚠️ Please enter some text to translate.")
    else:
        try:
            src_code = "auto" if src_lang == "auto" else languages[src_lang]
            dest_code = languages[target_lang]

            translated_text = GoogleTranslator(source=src_code, target=dest_code).translate(text_to_translate)

            # Add to history
            st.session_state.history.append(translated_text)

            # Display translated text
            st.markdown(f"<div style='background:#E8F0FE;padding:10px;border-radius:5px;'>{translated_text}</div>", unsafe_allow_html=True)

            # Buttons: Copy, Speak, Download
            copy_col, speak_col, download_col = st.columns(3)
            with copy_col:
                if st.button("📋 Copy Translation"):
                    st.experimental_set_clipboard(translated_text)
                    st.success("Copied!")
            with speak_col:
                if st.button("🔊 Speak Translation"):
                    engine.say(translated_text)
                    engine.runAndWait()
            with download_col:
                st.download_button(
                    label="💾 Download Translation",
                    data=translated_text,
                    file_name="translation.txt",
                    mime="text/plain"
                )

            # Show auto-detected language if source is auto
            if src_lang == "auto":
                detected_translator = GoogleTranslator(source='auto', target=dest_code)
                detected_translator.translate(text_to_translate)  # to get detected language
                st.info(f"Detected source language: {src_code if src_code != 'auto' else 'Auto-detected'}")

        except Exception as e:
            st.error(f"❌ Translation failed: {e}")

# =========================
# Translation History
# =========================
if st.session_state.history:
    st.markdown("### 📜 Translation History")
    for i, t in enumerate(st.session_state.history[::-1], 1):
        st.write(f"{i}. {t}")