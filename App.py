import streamlit as st
import json
from google import genai
from google.genai import types
from squirrel import render_squirrel_habitat

st.set_page_config(page_title="GistMind - ADHD AI Memory", page_icon="🧠", layout="centered")

st.markdown("""
    <style>
    .block-container { padding-top: 2rem; padding-bottom: 5rem; }
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    </style>
""", unsafe_allow_html=True)

st.subheader("🧠 GistMind")
st.caption("Speak or type your scattered thoughts. I'll filter out the noise and save what matters.")

if "memory" not in st.session_state:
    st.session_state.memory = {"core_facts": list(), "action_items": list(), "current_focus": "Just getting started."}
if "messages" not in st.session_state:
    st.session_state.messages = list()
if "last_audio_id" not in st.session_state:
    st.session_state.last_audio_id = None
if "feed_squirrel" not in st.session_state:
    st.session_state.feed_squirrel = False

api_key = None
try:
    if "GEMINI_API_KEY" in st.secrets:
        api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    pass

with st.sidebar:
    st.subheader("⚙️ Settings")
    if not api_key:
        api_key = st.text_input("Enter Gemini API Key", type="password")
    else:
        st.success("API Key connected securely!")
    if st.button("🗑️ Wipe All Memory", use_container_width=True):
        st.session_state.memory = {"core_facts": list(), "action_items": list(), "current_focus": "Fresh start."}
        st.session_state.messages = list()
        st.session_state.last_audio_id = None
        st.session_state.feed_squirrel = False
        st.rerun()

task_count = len(st.session_state.memory["action_items"])
with st.expander(f"📌 Live Brain Vault ({task_count} active tasks)", expanded=True):
    st.markdown("**🎯 Current Focus**")
    st.info(st.session_state.memory["current_focus"])
    
    st.markdown("**✅ Action Items (Tap to complete & feed squirrel!)**")
    if st.session_state.memory["action_items"]:
        completed_indices = list()
        for idx, item in enumerate(st.session_state.memory["action_items"]):
            if st.checkbox(item, key=f"task_{idx}_{item}"):
                completed_indices.append(idx)
        if completed_indices:
            st.session_state.memory["action_items"] = [
                item for i, item in enumerate(st.session_state.memory["action_items"])
                if i not in completed_indices
            ]
            st.session_state.feed_squirrel = True
            st.toast("Task done! Squirrel feast! 🌰🎉")
            st.rerun()
    else:
        st.caption("No tasks extracted yet.")
        
    st.markdown("**🧱 Core Facts**")
    if st.session_state.memory["core_facts"]:
        for fact in st.session_state.memory["core_facts"]:
            st.markdown(f"• {fact}")
    else:
        st.caption("No core facts saved yet.")

    render_squirrel_habitat(st.session_state.feed_squirrel)
    st.session_state.feed_squirrel = False

def update_adhd_gist(client, current_mem, user_input_content, ai_reply):
    prompt = f"""
    You are a ruthless, ultra-concise memory filter for users with ADHD. Extract ONLY the bare-bones signal and strip away all conversational fluff, jokes, metaphors, exaggerations, and storytelling.
    1. "core_facts": Objective, permanent personal facts or constraints only (under 6 words each). Remove outdated facts.
    2. "action_items": Concrete tasks or deadlines only (under 6 words each). Keep existing incomplete tasks unless finished.
    3. "current_focus": One short sentence (under 10 words) stating the immediate goal right now.
    Current Memory: {json.dumps(current_mem)}
    AI replied: {ai_reply}
    Return ONLY valid JSON with keys "core_facts", "action_items", and "current_focus".
    """
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=[prompt, user_input_content],
    )
    try:
        fence = chr(96) * 3
        cleaned = response.text.strip()
        if cleaned.startswith(fence):
            cleaned = cleaned.split("\n", 1)[-1].rsplit(fence, 1)[0].strip()
        return json.loads(cleaned)
    except Exception:
        return current_mem

for msg in st.session_state.messages[-4:]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

audio_val = st.audio_input("🎙️ Tap to ramble out loud")
text_val = st.chat_input("Or type your thoughts here...")

new_audio = audio_val is not None and audio_val.file_id != st.session_state.last_audio_id

if new_audio or text_val:
    if not api_key:
        st.error("Please add your Gemini API Key in the sidebar or Streamlit Secrets.")
        st.stop()
        
    client = genai.Client(api_key=api_key)
    system_prompt = f"""
    You are a calm, structured AI assistant for people with ADHD and context overload.
    - Briefly confirm what you caught without repeating fluff.
    - Keep answers scannable and under 3 short bullet points.
    - Rely ONLY on this compressed memory vault for past context:
    {json.dumps(st.session_state.memory)}
    """

    if new_audio:
        st.session_state.last_audio_id = audio_val.file_id
        audio_bytes = audio_val.read()
        user_payload = types.Part.from_bytes(data=audio_bytes, mime_type="audio/wav")
        display_msg = "🎙️ *(Voice Brain-Dump)*"
    else:
        user_payload = text_val
        display_msg = text_val

    st.session_state.messages.append({"role": "user", "content": display_msg})
    with st.chat_message("user"):
        st.markdown(display_msg)

    with st.chat_message("assistant"):
        with st.spinner("Filtering the noise..."):
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=[system_prompt, user_payload]
            )
            reply = response.text
            st.markdown(reply)
            
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.session_state.memory = update_adhd_gist(client, st.session_state.memory, user_payload, reply)
    st.rerun()
