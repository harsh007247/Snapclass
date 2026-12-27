from resemblyzer import VoiceEncoder,preprocess_wav
import numpy as np
import io
import librosa
import streamlit as st

@st.cache_resource
def load_voice_encoder():
    return VoiceEncoder()

def get_voice_embedding(audio_bytes):
    try:
        if not audio_bytes or len(audio_bytes) <= 44:
            st.error("Voice Recog Error: Recorded audio is empty.")
            return None
        encoder = load_voice_encoder()
        audio, sr = librosa.load(io.BytesIO(audio_bytes), sr=16000)
        if audio is None or len(audio) == 0:
            st.error("Voice Recog Error: Could not decode any audio samples.")
            return None
        wav = preprocess_wav(audio, source_sr=sr)
        if wav is None or len(wav) == 0:
            st.error("Voice Recog Error: No clear speech detected. Please speak louder and try again.")
            return None
        embedding = encoder.embed_utterance(wav)
        return embedding.tolist()
    except Exception as e:
        st.error(f"Voice Recog Error: {e}")
        return None


def identify_speaker(new_embedding, candidate_dict, threshold=0.65):
    if new_embedding is None or len(new_embedding) == 0 or not candidate_dict:
        return None, 0

    best_sid = None
    best_score = -1.0
    new_vec = np.array(new_embedding, dtype=float)

    for sid, stored_embedding in candidate_dict.items():
        if stored_embedding is not None and len(stored_embedding) > 0:
            similarity = float(np.dot(new_vec, np.array(stored_embedding, dtype=float)))
            if similarity > best_score:
                best_score = similarity
                best_sid = sid
    if best_score >= threshold:
        return best_sid, best_score

    return None, best_score

def process_bulk_audio(audio_bytes, candidate_dict, threshold=0.65):
    try:
        encoder = load_voice_encoder()

        audio, sr = librosa.load(io.BytesIO(audio_bytes), sr=16000)
        segments = librosa.effects.split(audio, top_db=30) # top_db means 30db se uper i voices ko detect kr lega means kmm aawaz ko bhi pkd lega agr high kr dege toh sirf jyada tej voices ko kr paagga    
        identified_result = {}

        for start, end in segments:
            if (end - start) < sr * 0.5:
                continue
            segment_audio = audio[start:end]
            wav = preprocess_wav(segment_audio, source_sr=sr)
            if wav is None or len(wav) == 0:
                continue
            embediding = encoder.embed_utterance(wav)

            sid, score = identify_speaker(embediding, candidate_dict, threshold)

            if sid is not None:
                if sid not in identified_result or score > identified_result[sid]:
                    identified_result[sid] = score

        return identified_result
    except Exception as e:
        st.error(f"Bulk Progress error: {e}")
        return {}
