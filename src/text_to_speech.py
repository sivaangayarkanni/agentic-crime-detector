import streamlit as st
import pyttsx3
import threading
from gtts import gTTS
import io
import base64

class TextToSpeech:
    def __init__(self):
        self.engine = None
        self._init_engine()
    
    def _init_engine(self):
        try:
            self.engine = pyttsx3.init()
            self.engine.setProperty('rate', 150)
            self.engine.setProperty('volume', 0.9)
        except:
            self.engine = None
    
    def speak_text(self, text):
        if self.engine:
            def speak():
                self.engine.say(text)
                self.engine.runAndWait()
            
            thread = threading.Thread(target=speak)
            thread.daemon = True
            thread.start()
            return True
        return False
    
    def generate_audio_html(self, text):
        try:
            tts = gTTS(text=text, lang='en', slow=False)
            fp = io.BytesIO()
            tts.write_to_fp(fp)
            fp.seek(0)
            
            audio_base64 = base64.b64encode(fp.read()).decode()
            audio_html = f"""
            <audio controls autoplay>
                <source src="data:audio/mp3;base64,{audio_base64}" type="audio/mp3">
            </audio>
            """
            return audio_html
        except:
            return None

@st.cache_resource
def get_tts_engine():
    return TextToSpeech()

def speak_message(text):
    tts = get_tts_engine()
    
    if tts.speak_text(text):
        st.success("🔊 Speaking...")
    else:
        audio_html = tts.generate_audio_html(text)
        if audio_html:
            st.markdown(audio_html, unsafe_allow_html=True)
        else:
            st.error("Text-to-speech unavailable")