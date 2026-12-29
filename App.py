import streamlit as st
import json
from google import genai
from google.genai import types

# Page setup for a clean, distraction-free UI
st.set_page_config(page_title="GistMind - ADHD AI Memory", page_icon="🧠", layout="wide")

st.title("🧠 GistMind: Clutter-Free AI Memory")
st.caption("Speak or type your scattered thoughts. I'll filter out the noise and save what matters.")

# Initialize session memory
if "memory" not in st.session_state:
    st.session_state.memory = {
        "core_facts": [],
        "action_items": [],
        "current_focus": "Just getting started."
    }
if "messages" not in st.session_state:
    st.session_state.messages = []
if "last_audio_id" not in st.session_state:
    st.session_state.last_audio_id = None

# Sidebar for API Key & Live Memory Vault
with st.sidebar:
    api_key = st.text_input("Enter Gemini API Key", type="password")
    st.divider()
    st.subheader("📌 Your Live Brain Vault")
    
    st.markdown("**🎯 Current Focus:**")
    st.info(st.session_state.memory["current_focus"])
    
    st.markdown("**✅ Action Items:**")
    if st.session_state.memory["action_items"]:
        for item in st.session_state.memory["action_items"]:
            st.markdown(f"- {item}")
    else:
        st.caption("No tasks extracted yet.")
        
    st.markdown("**🧱 Core Facts:**")
    if st.session_state.memory["core_facts"]:
        for fact in st.session_state.memory["core_facts"]:
            st.markdown(f"- {fact}")
    else:
        st.caption("No core facts saved yet.")

    if st.button("🗑️ Wipe Memory"):
        st.session_state.memory = {"core_facts": [], "action_items": [], "current_focus": "Fresh start."}
        st.session_state.messages = []
        st.session_state.last_audio_id = None
        st.rerun()

def update_adhd_gist(client, current_mem, user_input_content, ai_reply):
    prompt = f"""
    You are a specialized memory organizer for users with ADHD. The user may ramble, jump between topics, or provide too much information at once.
    Extract ONLY what matters into clean, concise JSON:
    1. "core_facts": Permanent personal facts, constraints, or preferences (list of short strings). Remove outdated ones.
    2. "action_items": Concrete tasks, to-dos, or deadlines mentioned (list of short strings).
    3. "current_focus": A 1-sentence anchor summarizing the main goal right now.
    
    Discard tangents, filler, and emotional venting once acknowledged.
    
    Current Memory: {json.dumps(current_mem)}
    AI replied: {ai_reply}
    
    Review the user's latest message (attached) and return ONLY valid JSON with keys "core_facts", "action_items", and "current_focus".
    """
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[prompt, user_input_content],
    )
    try:
        cleaned = response.text.strip().removeprefix("```json").removesuffix("```").strip()
        return json.loads(cleaned)
    except Exception:
        return current_mem

# Display recent chat history
for msg in st.session_state.messages[-6:]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input area: Voice OR Text
audio_val = st.audio_input("🎙️ Tap to ramble out loud (Voice Brain-Dump)")
text_val = st.chat_input("Or type your thoughts here...")

# Check if new audio was recorded or new text was typed
new_audio = audio_val is not None and audio_val.file_id != st.session_state.last_audio_id

if new_audio or text_val:
    if not api_key:
        st.error("Please enter your Gemini API Key in the sidebar first.")
        st.stop()
        
    client = genai.Client(api_key=api_key)
    
    system_prompt = f"""
    You are a calm, structured AI assistant designed for people with ADHD and context overload.
    - Keep your answers clear, scannable, and non-overwhelming.
    - Use bullet points for steps.
    - Gently keep the user grounded in their Current Focus if they get distracted.
    - Rely ONLY on this compressed memory vault for background context:
    {json.dumps(st.session_state.memory)}
    """

    if new_audio:
        st.session_state.last_audio_id = audio_val.file_id
        audio_bytes = audio_val.read()
        user_payload = types.Part.from_bytes(data=audio_bytes, mime_type="audio/wav")
        display_msg = "🎙️ *(Voice Brain-Dump sent)*"
    else:
        user_payload = text_val
        display_msg = text_val

    # Show user message
    st.session_state.messages.append({"role": "user", "content": display_msg})
    with st.chat_message("user"):
        st.markdown(display_msg)

    # Generate concise, ADHD-friendly response
    with st.chat_message("assistant"):
        with st.spinner("Listening & filtering the noise..."):
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=[system_prompt, user_payload]
            )
            reply = response.text
            st.markdown(reply)
            
    st.session_state.messages.append({"role": "assistant", "content": reply})
    
    # Update memory in background using the exact same audio/text input
    st.session_state.memory = update_adhd_gist(client, st.session_state.memory, user_payload, reply)
    st.rerun()
