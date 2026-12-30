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

    # --- ANIMATED SQUIRREL & HOLLOW TREE HABITAT ---
    should_feed = "true" if st.session_state.feed_squirrel else "false"
    st.session_state.feed_squirrel = False

    components.html(f"""
    <div id="meadow" style="
        position: relative;
        width: 100%;
        height: 132px;
        background: linear-gradient(180deg, #0F172A 0%, #162238 76%, #143628 76%, #0D261C 100%);
        border: 1px solid #334155;
        border-radius: 14px;
        overflow: hidden;
        user-select: none;
        -webkit-tap-highlight-color: transparent;
        font-family: sans-serif;
        margin-top: 6px;
    ">
        <!-- Status Pill -->
        <div style="position: absolute; top: 8px; left: 10px; right: 10px; display: flex; justify-content: space-between; align-items: center; pointer-events: none; z-index: 10;">
            <span id="status-text" style="color: #E2E8F0; font-size: 11.5px; font-weight: 600; background: rgba(15,23,42,0.75); padding: 3px 9px; border-radius: 12px;">
                Tap the squirrel to forage!
            </span>
            <span id="stash-pill" style="color: #4ADE80; font-size: 11.5px; font-weight: bold; background: rgba(15,23,42,0.85); padding: 3px 9px; border-radius: 12px; border: 1px solid #1E293B;">
                Tree: <span id="tree-count">0</span>/10 | Ground: <span id="ground-count">0</span>
            </span>
        </div>

        <!-- Hollow Oak Tree on Right -->
        <div id="tree" style="position: absolute; right: 12px; bottom: 18px; width: 68px; height: 96px; z-index: 2;">
            <svg viewBox="0 0 80 110" width="68" height="96">
                <!-- Canopy -->
                <circle cx="40" cy="30" r="28" fill="#15803D"/>
                <circle cx="22" cy="36" r="18" fill="#166534"/>
                <circle cx="58" cy="36" r="18" fill="#166534"/>
                <!-- Trunk -->
                <path d="M28,50 L24,105 L56,105 L52,50 Z" fill="#78350F"/>
                <!-- Dark Hollow -->
                <ellipse cx="40" cy="78" rx="10" ry="14" fill="#291204"/>
                <!-- Hollow Fill Indicator -->
                <ellipse id="hollow-glow" cx="40" cy="82" rx="7" ry="9" fill="#D97706" opacity="0"/>
            </svg>
        </div>

        <!-- Ground Acorn Pile Container -->
        <div id="ground-pile" style="position: absolute; right: 64px; bottom: 14px; width: 120px; height: 26px; pointer-events: none; z-index: 3;"></div>

        <!-- Dirt / Heart Particle FX -->
        <div id="fx" style="position: absolute; bottom: 38px; left: 45px; font-size: 15px; opacity: 0; pointer-events: none; z-index: 8; transition: all 0.25s ease;">💨</div>

        <!-- Animated Interactive Squirrel -->
        <div id="squirrel-wrap" onclick="handleSquirrelTap()" style="
            position: absolute;
            bottom: 16px;
            left: 36px;
            width: 48px;
            height: 44px;
            cursor: pointer;
            z-index: 5;
            transition: left 0.45s cubic-bezier(0.34, 1.56, 0.64, 1), transform 0.15s ease;
        ">
            <svg id="squirrel-svg" viewBox="0 0 64 56" width="48" height="44" style="overflow: visible;">
                <!-- Bushy Tail -->
                <path id="tail" d="M18,40 C2,38 0,14 16,10 C25,8 28,20 22,28 C28,24 30,36 20,42 Z" fill="#D97706" style="transform-origin: 20px 40px; transition: transform 0.2s ease;"/>
                <!-- Body -->
                <ellipse cx="32" cy="36" rx="11" ry="13" fill="#B45309"/>
                <!-- Belly -->
                <ellipse cx="35" cy="37" rx="6" ry="9" fill="#FDE68A"/>
                <!-- Head -->
                <circle cx="38" cy="21" r="9" fill="#B45309"/>
                <!-- Ear -->
                <ellipse cx="34" cy="12" rx="3" ry="5" fill="#92400E"/>
                <!-- Eye -->
                <circle cx="41" cy="19" r="1.8" fill="#0F172A"/>
                <circle cx="41.6" cy="18.4" r="0.6" fill="#FFFFFF"/>
                <!-- Nose -->
                <circle cx="47" cy="21" r="1.5" fill="#451A03"/>
                <!-- Little Arm & Carried Acorn -->
                <ellipse cx="42" cy="32" rx="5" ry="3" fill="#92400E"/>
                <g id="carried-nut" style="display: none;">
                    <ellipse cx="48" cy="32" rx="4" ry="5" fill="#D97706"/>
                    <path d="M44,29 Q48,26 52,29 Z" fill="#78350F"/>
                </g>
                <!-- Feet -->
                <ellipse cx="28" cy="49" rx="5" ry="2.5" fill="#78350F"/>
                <ellipse cx="38" cy="49" rx="5" ry="2.5" fill="#78350F"/>
            </svg>
        </div>
    </div>

    <script>
        const feedNow = {should_feed};
        const MAX_TREE = 10;
        const MAX_GROUND_VISUAL = 15;

        let totalNuts = parseInt(localStorage.getItem("gistmind_tree_nuts") || "0");
        let busy = false;
        let hopTimer = null;

        const meadow = document.getElementById("meadow");
        const sqWrap = document.getElementById("squirrel-wrap");
        const sqSvg = document.getElementById("squirrel-svg");
        const tail = document.getElementById("tail");
        const carriedNut = document.getElementById("carried-nut");
        const fx = document.getElementById("fx");
        const statusText = document.getElementById("status-text");
        const treeCountEl = document.getElementById("tree-count");
        const groundCountEl = document.getElementById("ground-count");
        const hollowGlow = document.getElementById("hollow-glow");
        const groundPile = document.getElementById("ground-pile");

        // Gentle idle tail wag
        setInterval(() => {{
            if (!busy) {{
                tail.style.transform = "rotate(-8deg)";
                setTimeout(() => {{ tail.style.transform = "rotate(4deg)"; }}, 400);
            }}
        }}, 1600);

        function renderStash() {{
            const inTree = Math.min(totalNuts, MAX_TREE);
            const onGround = Math.max(0, totalNuts - MAX_TREE);
            treeCountEl.innerText = inTree;
            groundCountEl.innerText = onGround;

            // Update hollow tree glow based on fullness
            hollowGlow.setAttribute("opacity", (inTree / MAX_TREE) * 0.95);

            // Render neat capped pile of acorns on ground when tree overflows
            groundPile.innerHTML = "";
            const visualCount = Math.min(onGround, MAX_GROUND_VISUAL);
            for (let i = 0; i < visualCount; i++) {{
                const nut = document.createElement("span");
                nut.innerText = "🌰";
                nut.style.position = "absolute";
                nut.style.fontSize = "13px";
                const col = i % 5;
                const row = Math.floor(i / 5);
                nut.style.right = (col * 15 + (row * 6)) + "px";
                nut.style.bottom = (row * 7) + "px";
                groundPile.appendChild(nut);
            }}
        }}

        function startHopping() {{
            let up = true;
