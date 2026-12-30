import streamlit as st
import streamlit.components.v1 as components
import json
from google import genai
from google.genai import types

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
    st.session_state.memory = {
        "core_facts": [],
        "action_items": [],
        "current_focus": "Just getting started."
    }
if "messages" not in st.session_state:
    st.session_state.messages = []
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
        st.session_state.memory = {"core_facts": [], "action_items": [], "current_focus": "Fresh start."}
        st.session_state.messages = []
        st.session_state.last_audio_id = None
        st.session_state.feed_squirrel = False
        st.rerun()

# --- ON-SCREEN LIVE BRAIN VAULT ---
task_count = len(st.session_state.memory["action_items"])
with st.expander(f"📌 Live Brain Vault ({task_count} active tasks)", expanded=True):
    st.markdown("**🎯 Current Focus**")
    st.info(st.session_state.memory["current_focus"])
    
    st.markdown("**✅ Action Items (Tap to complete & feed squirrel!)**")
    if st.session_state.memory["action_items"]:
        completed_indices = []
        for idx, item in enumerate(st.session_state.memory["action_items"]):
            if st.checkbox(item, key=f"task_{idx}_{item}"):
                completed_indices.append(idx)
        if completed_indices:
            st.session_state.memory["action_items"] = [
                item for i, item in enumerate(st.session_state.memory["action_items"])
                if i not in completed_indices
            ]
            st.session_state.feed_squirrel = True
            st.toast("Task done! Feeding the squirrel! 🌰🎉")
            st.rerun()
    else:
        st.caption("No tasks extracted yet.")
        
    st.markdown("**🧱 Core Facts**")
    if st.session_state.memory["core_facts"]:
        for fact in st.session_state.memory["core_facts"]:
            st.markdown(f"• {fact}")
    else:
        st.caption("No core facts saved yet.")

    # --- DIGGING & FEASTING SQUIRREL FIDGET ---
    should_feed = "true" if st.session_state.feed_squirrel else "false"
    st.session_state.feed_squirrel = False

    components.html(f"""
    <div id="fidget-box" onclick="digForNuts()" style="
        background: #0F172A;
        border: 1px solid #334155;
        border-radius: 12px;
        padding: 12px 14px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        cursor: pointer;
        user-select: none;
        -webkit-tap-highlight-color: transparent;
        font-family: sans-serif;
        margin-top: 6px;
        position: relative;
        overflow: hidden;
    ">
        <div style="display: flex; align-items: center; gap: 12px;">
            <div style="position: relative; width: 38px; height: 38px; display: flex; align-items: center; justify-content: center;">
                <span id="squirrel" style="font-size: 30px; display: inline-block; transition: transform 0.1s ease;">🐿️</span>
                <span id="fx" style="position: absolute; top: -6px; right: -6px; font-size: 14px; opacity: 0; transition: all 0.25s ease;">💨</span>
            </div>
            <div>
                <div id="msg" style="color: #F8FAFC; font-size: 13px; font-weight: 600;">Tap me to dig for acorns!</div>
                <div id="sub" style="color: #94A3B8; font-size: 11px;">Complete a task to feed the stockpile</div>
            </div>
        </div>
        <div id="badge" style="background: #1E293B; color: #4ADE80; padding: 5px 11px; border-radius: 20px; font-size: 13px; font-weight: bold; transition: transform 0.15s ease;">
            🌰 <span id="count">0</span>
        </div>
    </div>

    <script>
        const feedNow = {should_feed};
        let nuts = parseInt(localStorage.getItem("gistmind_nuts") || "0");
        let flip = 1;
        let isEating = false;

        const sq = document.getElementById("squirrel");
        const fx = document.getElementById("fx");
        const cnt = document.getElementById("count");
        const msg = document.getElementById("msg");
        const sub = document.getElementById("sub");
        const badge = document.getElementById("badge");

        cnt.innerText = nuts;

        function showFx(emoji) {{
            fx.innerText = emoji;
            fx.style.opacity = "1";
            fx.style.transform = "translateY(-8px)";
            setTimeout(() => {{
                fx.style.opacity = "0";
                fx.style.transform = "translateY(0px)";
            }}, 260);
        }}

        function digForNuts() {{
            if (isEating) return;
            flip *= -1;
            const luckyFind = Math.random() < 0.25;
            const found = luckyFind ? 3 : 1;
            nuts += found;
            localStorage.setItem("gistmind_nuts", nuts);
            cnt.innerText = nuts;

            sq.style.transform = `translateY(4px) scaleX(${{flip}}) rotate(${{flip * 35}}deg)`;
            badge.style.transform = "scale(1.15)";
            showFx(luckyFind ? "✨🌰" : "💨");

            if (luckyFind) {{
                msg.innerText = "Jackpot! Found a hidden stash! (+3)";
            }} else {{
                const digLines = [
                    "Dig, dig, dig... found one! 🌰",
                    "Sniffing through the leaves... 🍂",
                    "Adding to the winter stash! 🐾",
                    "Scratching the dirt... got it! 💨"
                ];
                msg.innerText = digLines[Math.floor(Math.random() * digLines.length)];
            }}

            setTimeout(() => {{
                sq.style.transform = `translateY(0px) scaleX(${{flip}}) rotate(0deg)`;
                badge.style.transform = "scale(1)";
            }}, 140);
        }}

        function eatStockpile() {{
            isEating = true;
            if (nuts <= 0) {{
                msg.innerText = "Task crushed! Munching a victory nut! 🎉";
                sub.innerText = "Tap to dig up more acorns";
                showFx("😋");
                sq.style.transform = "scale(1.25)";
                setTimeout(() => {{
                    sq.style.transform = "scale(1)";
                    isEating = false;
                }}, 600);
                return;
            }}

            msg.innerText = "Nom nom nom! Eating the stockpile! 😋";
            sub.innerText = "Task reward unlocked!";
            badge.style.color = "#FACC15";

            const chewInterval = setInterval(() => {{
                if (nuts > 0) {{
                    const bite = nuts > 15 ? Math.ceil(nuts / 8) : 1;
                    nuts = Math.max(0, nuts - bite);
                    localStorage.setItem("gistmind_nuts", nuts);
                    cnt.innerText = nuts;
                    flip *= -1;
                    sq.style.transform = `translateY(-5px) scale(1.2) scaleX(${{flip}})`;
                    showFx("💖");
                    setTimeout(() => {{
                        sq.style.transform = `translateY(0px) scale(1) scaleX(${{flip}})`;
                    }}, 110);
                }} else {{
                    clearInterval(chewInterval);
                    badge.style.color = "#4ADE80";
                    msg.innerText = "Belly full! Ready for the next task! 💪";
                    sub.innerText = "Tap me to dig for more acorns";
                    isEating = false;
                }}
            }}, 220);
        }}

        if (feedNow) {{
            eatStockpile();
        }}
    </script>
    """, height=82)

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
        cleaned = response.text.strip()
        if cleaned.startswith("```"):
            cleaned = cleaned.split("\n", 1)[-1].rsplit("```", 1)[0].strip()
        return json.loads(cleaned)
    except Exception:
        return current_mem

