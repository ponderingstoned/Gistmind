```python
import streamlit.components.v1 as components


def render_squirrel_habitat(memory: dict, last_reply: str):
    rep_str = (last_reply or "Tap the mic or type below to brain-dump!").replace('"', "&quot;").replace("\n", "<br>")
    level = memory.get("level", 1) if isinstance(memory, dict) else 1
    xp = memory.get("xp", 0) if isinstance(memory, dict) else 0

    components.html(
        f"""
        <style>
            @keyframes shootStar {{
                0%, 78% {{ transform: translate(0, 0); opacity: 0; }}
                82% {{ opacity: 1; }}
                94% {{ transform: translate(190px, 95px); opacity: 1; }}
                100% {{ transform: translate(220px, 110px); opacity: 0; }}
            }}
            @keyframes starAura {{
                0%, 100% {{ box-shadow: 0 0 0 rgba(125, 211, 252, 0); transform: translateY(0) scale(1); }}
                50% {{ box-shadow: 0 0 26px rgba(125, 211, 252, 0.95); transform: translateY(-10px) scale(1.08); }}
            }}
            .shooting-star {{
                position: absolute;
                top: 85px;
                left: 45px;
                width: 90px;
                height: 3px;
                border-radius: 999px;
                background: linear-gradient(90deg, rgba(255,255,255,0), #BAE6FD, #FFFFFF);
                animation: shootStar 9s ease-in-out infinite;
                pointer-events: none;
                z-index: 5;
            }}
            .squirrel-orb {{
                position: absolute;
                left: 26%;
                bottom: 195px;
                width: 78px;
                height: 78px;
                border-radius: 999px;
                background: radial-gradient(circle, rgba(253,224,71,0.35), rgba(56,189,248,0.12) 65%, transparent 75%);
                display: flex;
                align-items: center;
                justify-content: center;
                cursor: pointer;
                z-index: 15;
                transition: transform 0.2s ease;
            }}
            .squirrel-orb.powered {{
                animation: starAura 1.1s ease-in-out 3;
                background: radial-gradient(circle, rgba(254,240,138,0.7), rgba(125,211,252,0.35) 65%, transparent 80%);
            }}
            .power-pill {{
                position: absolute;
                top: 54px;
                left: 50%;
                transform: translateX(-50%);
                background: rgba(15, 23, 42, 0.9);
                border: 1px solid rgba(125, 211, 252, 0.6);
                color: #E0F2FE;
                font-size: 12px;
                font-weight: 700;
                padding: 5px 12px;
                border-radius: 999px;
                opacity: 0;
                transition: opacity 0.25s ease;
                z-index: 30;
                pointer-events: none;
                white-space: nowrap;
            }}
            .power-pill.show {{ opacity: 1; }}
        </style>

        <div style="width:100vw;height:100vh;position:fixed;inset:0;overflow:hidden;font-family:sans-serif;background:linear-gradient(180deg,#050814 0%,#0E1D38 45%,#17324D 68%,#07241A 100%);">
            <div class="shooting-star"></div>
            <div id="power-pill" class="power-pill">✨ Starlight Boost! +XP</div>

            <div style="position:relative;z-index:20;padding:12px 14px 0;display:flex;justify-content:space-between;gap:8px;">
                <span style="color:#F8FAFC;font-size:11px;font-weight:600;background:rgba(9,13,26,0.8);padding:5px 10px;border-radius:999px;">✨ Tap squirrel for Starlight!</span>
                <span id="lvl-badge" style="color:#6EE7B7;font-size:11px;font-weight:700;background:rgba(9,13,26,0.85);padding:5px 10px;border-radius:999px;">Lv.{level} | XP {xp}</span>
            </div>

            <div style="position:relative;z-index:20;margin:10px 12px;background:rgba(10,16,30,0.68);border:1px solid rgba(186,230,253,0.18);border-radius:16px;padding:10px 12px;color:#E2E8F0;font-size:12px;max-height:84px;overflow-y:auto;">
                {rep_str}
            </div>

            <div id="squirrel-btn" class="squirrel-orb" title="Starlight Boost">
                <span style="font-size:44px;filter:drop-shadow(0 6px 10px rgba(0,0,0,0.6));">🐿️</span>
            </div>
        </div>

        <script>
            let localXp = {xp};
            let localLvl = {level};
            const btn = document.getElementById("squirrel-btn");
            const pill = document.getElementById("power-pill");
            const badge = document.getElementById("lvl-badge");

            function triggerBoost() {{
                localXp += 5;
                if (localXp >= localLvl * 15) {{
                    localLvl += 1;
                    pill.textContent = "🌟 LEVEL UP! Squirrel is now Lv." + localLvl;
                }} else {{
                    pill.textContent = "✨ Starlight Boost! +5 XP";
                }}
                badge.textContent = "Lv." + localLvl + " | XP " + localXp;
                btn.classList.remove("powered");
                void btn.offsetWidth;
                btn.classList.add("powered");
                pill.classList.add("show");
                setTimeout(() => pill.classList.remove("show"), 2000);
            }}

            btn.addEventListener("click", triggerBoost);
            setInterval(triggerBoost, 9000);
        </script>
        """,
        height=760,
    )
