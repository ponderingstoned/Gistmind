import streamlit as st
import streamlit.components.v1 as components
import json
from google import genai
from google.genai import types

# Mobile-friendly page setup
st.set_page_config(page_title="GistMind - ADHD AI Memory", page_icon="🧠", layout="centered")

# Custom CSS to polish spacing and hide extra Streamlit clutter
st.markdown("""
    <style>
    .block-container { padding-top: 2rem; padding-bottom: 5rem; }
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    </style>
""", unsafe_allow_html=True)

st.subheader("🧠 GistMind")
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

# Load API key from Streamlit Secrets first, fallback to sidebar input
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
        st.session_state.memory = {"core_facts": [], "action_items": [], "current_focus": "Fresh start."}
        st.session_state.messages = []
        st.session_state.last_audio_id = None
        st.rerun()

# --- ON-SCREEN LIVE BRAIN VAULT ---
task_count = len(st.session_state.memory["action_items"])
with st.expander(f"📌 Live Brain Vault ({task_count} active tasks)", expanded=True):
    st.markdown("**🎯 Current Focus**")
    st.info(st.session_state.memory["current_focus"])
    
    st.markdown("**✅ Action Items (Tap to complete)**")
    if st.session_state.memory["action_items"]:
        completed_indices = []
        for idx, item in enumerate(st.session_state.memory["action_items"]):
            if st.checkbox(item, key=f"task_{idx}_{item}"):
                completed_indices.append(idx)
        # Remove checked items immediately
        if completed_indices:
            st.session_state.memory["action_items"] = [
                item for i, item in enumerate(st.session_state.memory["action_items"])
                if i not in completed_indices
            ]
            st.toast("Task completed! 🎉")
            st.rerun()
    else:
        st.caption("No tasks extracted yet.")
        
    st.markdown("**🧱 Core Facts**")
    if st.session_state.memory["core_facts"]:
        for fact in st.session_state.memory["core_facts"]:
            st.markdown(f"• {fact}")
    else:
        st.caption("No core facts saved yet.")

    # --- ZERO-LAG SQUIRREL FIDGET TOY ---
    components.html("""
    <div id="fidget-box" onclick="tapSquirrel()" style="
        background: #0F172A;
        border: 1px solid #334155;
        border-radius: 12px;
        padding: 10px 14px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        cursor: pointer;
        user-select: none;
        -webkit-tap-highlight-color: transparent;
        font-family: sans-serif;
        margin-top: 4px;
    ">
        <div style="display: flex; align-items: center; gap: 10px;">
            <span id="squirrel" style="font-size: 30px; display: inline-block; transition: transform 0.12s ease;">🐿️</span>
            <div>
                <div id="msg" style="color: #F8FAFC; font-size: 13px; font-weight: 600;">Tap me while you think!</div>
                <div style="color: #94A3B8; font-size: 11px;">ADHD Fidget Buddy</div>
            </div>
        </div>
        <div style="background: #1E293B; color: #4ADE80; padding: 4px 10px; border-radius: 20px; font-size: 12px; font-weight: bold;">
            🌰 <span id="count">0</span>
        </div>
    </div>

    <script>
        let taps = 0;
        let flip = 1;
        const quips = [
            "Ooh, shiny focus! ✨",
            "Breathe in, breathe out 🌿",
            "Collecting acorns... 🌰",
            "You're doing great! 💪",
            "Brain zoomies! 💨",
            "Pick just ONE tiny step 🎯",
            "Squirrel energy channeled! ⚡"
        ];
        function tapSquirrel() {
            taps++;
            flip *= -1;
            const sq = document.getElementById("squirrel");
            const cnt = document.getElementById("count");
            const msg = document.getElementById("msg");
            cnt.innerText = taps;
            sq.style.transform = `translateY(-8px) scaleX(${flip}) rotate(${flip * 12}deg)`;
            setTimeout(() => {
                sq.style.transform = `translateY(0px) scaleX(${flip}) rotate(0deg)`;
            }, 130);
            if (taps % 5 === 0) {
                msg.innerText = quips[Math.floor(Math.random() * quips.length)];
            }
        }
    </script>
    """, height=76)

def update_adhd_gist(client, current_mem, user_input_content, ai_reply):
    prompt = f"""
    You are a ruthless, ultra-concise memory filter for users with ADHD. Your job is to extract ONLY the bare-bones signal and strip away all conversational fluff, jokes, metaphors, exaggerations, and storytelling.
    
    Update the JSON memory using these strict rules:
    1. "core_facts": Only objective, permanent personal facts or constraints (e.g., "Allergic to shellfish", NOT "Allergic to shellfish and will swell like a grape"). Keep each item under 6 words. Remove outdated facts.
    2. "action_items": Concrete tasks or deadlines only (e.g., "Buy cat food", "Wash dishes"). Keep each item under 6 words. Keep existing incomplete tasks unless finished.
    3. "current_focus": One short sentence (under 10 words) stating the immediate goal right now.
    
    Current Memory: {json.dumps(current_mem)}
    AI replied: {ai_reply}
    
    Review the user's latest message (attached) and return ONLY valid JSON with keys "core_facts", "action_items", and "current_focus".
    """
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=[prompt, user_input_content],
    )
    try:
        cleaned = response.text.strip().removeprefix("```json").removesuffix("```").strip()
        return json.loads(cleaned)
    except Exception:
        return current_mem

# Display recent chat history (last 4 messages to keep mobile screen clean)
for msg in st.session_state.messages[-4:]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input area: Voice OR Text
audio_val = st.audio_input("🎙️ Tap to ramble out loud")
text_val = st.chat_input("Or type your thoughts here...")

new_audio = audio_val is not None and audio_val.file_id != st.session_state.last_audio_id

if new_audio or text_val:
    if not api_key:
        st.error("Please add your Gemini API Key in the sidebar (tap >> top-left) or Streamlit Secrets.")
        st.stop()
        
    client = genai.Client(api_key=api_key)
    
    system_prompt = f"""
    You are a calm, structured AI assistant designed for people with ADHD and context overload.
    - Briefly confirm what you caught from their message without repeating fluff.
    - Keep answers clear, scannable, and under 3 short bullet points.
    - Gently keep the user grounded in their Current Focus.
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
    
    # Update memory in background and refresh Brain Vault
    st.session_state.memory = update_adhd_gist(client, st.session_state.memory, user_payload, reply)
    st.rerun()
