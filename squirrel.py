
import json
import streamlit.components.v1 as components


def render_squirrel_habitat(memory: dict, last_reply: str):
    mem_data = memory if isinstance(memory, dict) else {}
    mem_json = json.dumps(mem_data).replace("</", "<\\/")
    rep_str = (last_reply or "Tap the mic or type below to brain-dump!").replace('"', "&quot;").replace("\n", "<br>")
    level = mem_data.get("level", 1)
    xp = mem_data.get("xp", 0)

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
                0%, 100% {{ box-shadow: 0 0 0 rgba(125, 211, 252, 0); }}
                50% {{ box-shadow: 0 0 30px rgba(125, 211, 252, 0.95), 0 0 14px rgba(254, 240, 138, 0.65); }}
            }}
            @keyframes idleBreath {{
                0%, 100% {{ transform: translateY(0) rotate(0deg) scale(1, 1); }}
                45% {{ transform: translateY(-4px) rotate(-2deg) scale(0.98, 1.04); }}
                75% {{ transform: translateY(1px) rotate(1.5deg) scale(1.03, 0.96); }}
            }}
            @keyframes scurryGait {{
                0%   {{ transform: translateY(0px) rotate(-9deg) scale(1.06, 0.92); }}
                25%  {{ transform: translateY(-13px) rotate(7deg) scale(0.95, 1.07); }}
                50%  {{ transform: translateY(-2px) rotate(-7deg) scale(1.05, 0.94); }}
                75%  {{ transform: translateY(-11px) rotate(6deg) scale(0.96, 1.06); }}
                100% {{ transform: translateY(0px) rotate(-8deg) scale(1.05, 0.93); }}
            }}
            @keyframes pounceNut {{
                0%   {{ transform: translateY(0) rotate(0deg) scale(1); }}
                35%  {{ transform: translateY(-18px) rotate(-14deg) scale(1.08, 0.95); }}
                70%  {{ transform: translateY(4px) rotate(8deg) scale(1.1, 0.88); }}
                100% {{ transform: translateY(0) rotate(0deg) scale(1); }}
            }}
            @keyframes nutPop {{
                0% {{ transform: translate(-50%, 0) scale(0.4); opacity: 0; }}
                25% {{ transform: translate(-50%, -28px) scale(1.2); opacity: 1; }}
                100% {{ transform: translate(-50%, -72px) scale(0.9); opacity: 0; }}
            }}
            @keyframes shadowSquash {{
                0%, 100% {{ transform: translateX(-50%) scale(1); opacity: 0.52; }}
                50% {{ transform: translateX(-50%) scale(0.72); opacity: 0.3; }}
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
                z-index: 6;
            }}
            .squirrel-orb {{
                position: absolute;
                left: 22%;
                bottom: 185px;
                width: 86px;
                height: 86px;
                border-radius: 999px;
                background: radial-gradient(circle, rgba(253,224,71,0.32), rgba(56,189,248,0.12) 65%, transparent 78%);
                display: flex;
                align-items: center;
                justify-content: center;
                cursor: pointer;
                z-index: 15;
                transition: left 0.92s cubic-bezier(0.34, 1.25, 0.64, 1), bottom 0.92s cubic-bezier(0.34, 1.38, 0.64, 1);
            }}
            .squirrel-orb::after {{
                content: "";
                position: absolute;
                bottom: -6px;
                left: 50%;
                width: 52px;
                height: 12px;
                border-radius: 999px;
                background: rgba(0, 0, 0, 0.55);
                filter: blur(4px);
                animation: shadowSquash 2.2s ease-in-out infinite;
                pointer-events: none;
            }}
            .squirrel-sprite {{
                display: inline-block;
                font-size: 48px;
                transform-origin: 50% 82%;
                filter: drop-shadow(0 6px 10px rgba(0,0,0,0.65));
                animation: idleBreath 2.4s ease-in-out infinite;
                transition: transform 0.25s ease;
            }}
            .squirrel-orb.facing-left .squirrel-sprite {{
                transform: scaleX(-1);
            }}
            .squirrel-orb.running .squirrel-sprite {{
                animation: scurryGait 0.34s ease-in-out infinite;
            }}
            .squirrel-orb.facing-left.running .squirrel-sprite {{
                animation: scurryGait 0.34s ease-in-out infinite;
            }}
            .squirrel-orb.pouncing .squirrel-sprite {{
                animation: pounceNut 0.45s ease-out;
            }}
            .squirrel-orb.powered {{
                animation: starAura 0.95s ease-in-out 3;
                background: radial-gradient(circle, rgba(254,240,138,0.75), rgba(125,211,252,0.38) 65%, transparent 82%);
            }}
            .acorn-drop {{
                position: absolute;
                bottom: 176px;
                left: 55%;
                font-size: 22px;
                z-index: 12;
                pointer-events: none;
                filter: drop-shadow(0 4px 6px rgba(0,0,0,0.6));
                transition: left 0.35s ease, bottom 0.35s ease, transform 0.35s ease, opacity 0.25s ease;
            }}
            .acorn-pop {{
                position: absolute;
                font-size: 20px;
                z-index: 26;
                pointer-events: none;
                animation: nutPop 1.05s ease-out forwards;
            }}
            .power-pill {{
                position: absolute;
                top: 112px;
                left: 50%;
                transform: translateX(-50%);
                background: rgba(15, 23, 42, 0.92);
                border: 1px solid rgba(125, 211, 252, 0.65);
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
            .hud-text {{
                text-shadow: 0 2px 10px rgba(0, 0, 0, 0.92), 0 0 4px rgba(0, 0, 0, 0.95);
            }}
            .task-chip {{
                display: inline-block;
                margin: 2px 6px 2px 0;
                padding: 2px 0;
                color: #A7F3D0;
                font-size: 12px;
                text-decoration: underline;
                text-underline-offset: 3px;
                text-shadow: 0 2px 8px rgba(0, 0, 0, 0.95);
            }}
        </style>

        <div id="box" style="width:100vw;height:100vh;background:linear-gradient(180deg,#050814 0%,#0E1D38 42%,#1E3A5F 62%,#0B281E 63%,#041711 100%);position:fixed;inset:0;overflow:hidden;font-family:sans-serif;user-select:none;">
            <div class="shooting-star"></div>
            <div id="power-pill" class="power-pill">✨ Starlight Boost! +5 XP</div>

            <svg viewBox="0 0 400 800" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:1;">
                <defs>
                    <radialGradient id="animeMoonHalo" cx="50%" cy="50%" r="50%">
                        <stop offset="0%" stop-color="#E0F2FE" stop-opacity="0.35"/>
                        <stop offset="60%" stop-color="#38BDF8" stop-opacity="0.1"/>
                        <stop offset="100%" stop-color="#38BDF8" stop-opacity="0"/>
                    </radialGradient>
                    <linearGradient id="mtnGrad" x1="0%" y1="0%" x2="0%" y2="100%">
                        <stop offset="0%" stop-color="#1E293B"/>
                        <stop offset="100%" stop-color="#091526"/>
                    </linearGradient>
                    <linearGradient id="shootGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                        <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
                        <stop offset="100%" stop-color="#BAE6FD" stop-opacity="0.9"/>
                    </linearGradient>
                </defs>
                <circle cx="325" cy="155" r="70" fill="url(#animeMoonHalo)"/>
                <path d="M322,132 A22,22 0 1,0 342,162 A18,18 0 1,1 322,132 Z" fill="#FEF9C3"/>
                <line x1="65" y1="95" x2="145" y2="138" stroke="url(#shootGrad)" stroke-width="1.8" stroke-linecap="round"/>
                <circle cx="145" cy="138" r="2" fill="#FFFFFF"/>
                <path d="M55,175 L57,181 L63,183 L57,185 L55,191 L53,185 L47,183 L53,181 Z" fill="#FEF08A" opacity="0.85"/>
                <path d="M235,115 L236.5,119 L240.5,120.5 L236.5,122 L235,126 L233.5,122 L229.5,120.5 L233.5,119 Z" fill="#E0F2FE" opacity="0.8"/>
                <circle cx="185" cy="195" r="1.3" fill="#FFF" opacity="0.7"/>
                <path d="M0,505 L65,455 L125,485 L210,435 L295,480 L360,448 L400,470 L400,530 L0,530 Z" fill="url(#mtnGrad)" opacity="0.75"/>
                <circle cx="52" cy="545" r="3" fill="#A7F3D0" opacity="0.85"/>
                <circle cx="165" cy="520" r="2.5" fill="#FDE047" opacity="0.9"/>
                <circle cx="220" cy="560" r="3.5" fill="#6EE7B7" opacity="0.75"/>
                <g id="extra-fireflies" style="display:none;">
                    <circle cx="38" cy="495" r="3" fill="#FDE047" opacity="0.9"/>
                    <circle cx="128" cy="555" r="2.8" fill="#6EE7B7" opacity="0.85"/>
                    <circle cx="245" cy="510" r="3.2" fill="#FEF08A" opacity="0.9"/>
                </g>
            </svg>

            <div style="position:relative;z-index:20;padding:12px 14px 0 14px;display:flex;justify-content:space-between;align-items:center;gap:6px;">
                <span id="lbl" class="hud-text" style="color:#F8FAFC;font-size:11.5px;font-weight:700;">✨ Tap squirrel to forage!</span>
                <span id="cnt" class="hud-text" style="color:#6EE7B7;font-size:11.5px;font-weight:800;">Lv.{level} | XP {xp}</span>
            </div>

            <div class="hud-text" style="position:relative;z-index:20;margin:10px 14px 6px 14px;color:#F8FAFC;">
                <div style="font-size:10.5px;color:#BAE6FD;font-weight:800;letter-spacing:0.4px;">🎯 CURRENT FOCUS</div>
                <div id="f-box" style="font-size:13px;padding:2px 0 7px 0;color:#FFFFFF;"></div>
                <div style="font-size:10.5px;color:#BAE6FD;font-weight:800;letter-spacing:0.4px;">✅ ACTION ITEMS (Tap to evolve tree & feed)</div>
                <div id="t-box" style="padding:2px 0 7px 0;font-size:12.5px;"></div>
                <div style="font-size:10.5px;color:#BAE6FD;font-weight:800;letter-spacing:0.4px;">🧱 CORE FACTS</div>
                <div id="c-box" style="padding-top:2px;font-size:12px;color:#E2E8F0;"></div>
            </div>

            <div class="hud-text" style="position:relative;z-index:20;margin:4px 14px;font-size:12.5px;color:#F1F5F9;max-height:72px;overflow-y:auto;">{rep_str}</div>

            <div style="position:absolute;bottom:0;left:0;right:0;height:275px;background:linear-gradient(180deg,#15803D 0%,#0F5132 32%,#062C1E 100%);border-top:2px solid #34D39988;z-index:2;pointer-events:none;">
                <svg viewBox="0 0 400 70" width="100%" height="55" preserveAspectRatio="none" style="position:absolute;top:-16px;left:0;">
                    <path d="M0,25 L12,12 L20,24 L35,8 L46,24 L68,14 L82,25 L110,10 L124,25 L155,14 L170,25 L205,9 L220,25 L258,13 L272,25 L310,11 L325,25 L365,12 L380,25 L400,15 L400,70 L0,70 Z" fill="#15803D"/>
                    <path d="M0,32 Q120,22 240,34 T400,28 L400,70 L0,70 Z" fill="#0F5132" opacity="0.7"/>
                </svg>
            </div>

            <div style="position:absolute;right:-8px;bottom:175px;width:185px;height:245px;z-index:3;pointer-events:none;filter:drop-shadow(0 10px 16px rgba(0,0,0,0.65));">
                <svg viewBox="0 0 180 230" width="185" height="245">
                    <path d="M64,95 C62,145 52,190 26,216 L58,214 L74,200 L90,218 L118,215 L134,202 L156,216 C130,190 120,145 118,95 Z" fill="#5C2D0C" stroke="#291204" stroke-width="2.5" stroke-linejoin="round"/>
                    <path d="M67,98 C65,145 56,186 34,211 L48,211 C66,186 73,145 75,98 Z" fill="#92400E"/>
                    <path d="M78,108 L75,142 M106,104 L110,155 M64,168 L54,195 M118,165 L128,194" stroke="#291204" stroke-width="2.5" stroke-linecap="round" fill="none"/>
                    <path d="M91,142 C76,142 72,184 91,184 C110,184 106,142 91,142 Z" fill="#140700" stroke="#291204" stroke-width="3"/>
                    <path id="glow" d="M91,154 C81,154 79,181 91,181 C103,181 101,154 91,154 Z" fill="#F59E0B" opacity="0.25"/>
                    <path id="leaf-back" d="M22,102 C10,92 16,68 36,66 C42,46 68,42 82,54 C98,38 132,42 140,64 C162,66 170,92 154,106 C164,122 144,136 126,128 C108,138 74,138 56,128 C36,136 14,120 22,102 Z" fill="#064E3B" stroke="#022C22" stroke-width="2.5"/>
                    <path id="leaf-mid" d="M30,92 C20,82 28,60 46,60 C54,40 80,36 92,48 C108,34 136,40 142,60 C160,64 162,88 146,98 C130,112 52,112 30,92 Z" fill="#15803D"/>
                    <path id="leaf-rim" d="M46,60 C54,40 80,36 92,48 C108,34 136,40 142,60 C125,52 104,54 92,62 C78,52 58,52 46,60 Z" fill="#34D399" opacity="0.85"/>
                    <g id="tree-lanterns" style="display:none;">
                        <line x1="36" y1="114" x2="36" y2="128" stroke="#451A03" stroke-width="1.5"/>
                        <rect x="30" y="128" width="12" height="15" rx="3" fill="#FDE047" stroke="#78350F" stroke-width="1.5"/>
                        <circle cx="36" cy="135" r="11" fill="#FDE047" opacity="0.28"/>
                        <line x1="144" y1="112" x2="144" y2="126" stroke="#451A03" stroke-width="1.5"/>
                        <rect x="138" y="126" width="12" height="15" rx="3" fill="#FDE047" stroke="#78350F" stroke-width="1.5"/>
                        <circle cx="144" cy="133" r="11" fill="#FDE047" opacity="0.28"/>
                    </g>
                    <g id="tree-bird" style="display:none;">
                        <ellipse cx="94" cy="40" rx="8" ry="5.5" fill="#F8FAFC"/>
                        <circle cx="100" cy="37" r="4" fill="#E0F2FE"/>
                        <polygon points="104,37 109,38.5 104,40" fill="#F59E0B"/>
                    </g>
                </svg>
            </div>

            <div id="acorn-target" class="acorn-drop" style="opacity:0;">🌰</div>
            <div id="squirrel-btn" class="squirrel-orb" title="Starlight Boost">
                <span id="squirrel-sprite" class="squirrel-sprite">🐿️</span>
            </div>
        </div>

        <script>
            const box = document.getElementById("box");
            const mem = {mem_json};
            let localXp = Number(mem.xp || {xp} || 0);
            let localLvl = Number(mem.level || {level} || 1);

            const fBox = document.getElementById("f-box");
            const tBox = document.getElementById("t-box");
            const cBox = document.getElementById("c-box");
            const btn = document.getElementById("squirrel-btn");
            const sprite = document.getElementById("squirrel-sprite");
            const acorn = document.getElementById("acorn-target");
            const pill = document.getElementById("power-pill");
            const badge = document.getElementById("cnt");
            const lanterns = document.getElementById("tree-lanterns");
            const bird = document.getElementById("tree-bird");
            const fireflies = document.getElementById("extra-fireflies");
            const leafBack = document.getElementById("leaf-back");
            const leafMid = document.getElementById("leaf-mid");
            const leafRim = document.getElementById("leaf-rim");
            const glow = document.getElementById("glow");

            fBox.textContent = mem.focus || mem.current_focus || "Just getting started.";

            const tasks = Array.isArray(mem.tasks) ? mem.tasks : (Array.isArray(mem.action_items) ? mem.action_items : []);
            if (tasks.length === 0) {{
                tBox.textContent = "No tasks extracted yet.";
            }} else {{
                tBox.innerHTML = "";
                tasks.forEach((item) => {{
                    const chip = document.createElement("span");
                    chip.className = "task-chip";
                    chip.textContent = typeof item === "string" ? item : (item.text || item.title || "Task");
                    chip.onclick = () => {{
                        chip.style.opacity = "0.45";
                        chip.style.textDecoration = "line-through";
                        triggerBoost(10, "🌱 Task fed to tree! +10 XP");
                    }};
                    tBox.appendChild(chip);
                }});
            }}

            const facts = Array.isArray(mem.facts) ? mem.facts : (Array.isArray(mem.core_facts) ? mem.core_facts : []);
            cBox.textContent = facts.length ? facts.join(" • ") : "No core facts saved yet.";

            function syncTreeVisuals() {{
                badge.textContent = "Lv." + localLvl + " | XP " + localXp;
                glow.setAttribute("opacity", Math.min(0.95, 0.25 + localLvl * 0.12));
                if (localLvl >= 2) {{
                    lanterns.style.display = "block";
                    fireflies.style.display = "block";
                }}
                if (localLvl >= 3) {{
                    bird.style.display = "block";
                    leafBack.setAttribute("fill", "#831843");
                    leafMid.setAttribute("fill", "#F472B6");
                    leafRim.setAttribute("fill", "#FBCFE8");
                }}
            }}

            function spawnNutPop(xPct, bottomPx, symbol = "🌰") {{
                const pop = document.createElement("div");
                pop.className = "acorn-pop";
                pop.textContent = symbol;
                pop.style.left = xPct + "%";
                pop.style.bottom = (bottomPx + 45) + "px";
                box.appendChild(pop);
                setTimeout(() => pop.remove(), 1100);
            }}

            let currentLeft = 22;
            let currentBottom = 185;
            let busyForaging = false;

            function applyFacing() {{
                sprite.style.transform = btn.classList.contains("facing-left") ? "scaleX(-1)" : "scaleX(1)";
            }}

            function forageForNut(amount = 5, customMsg = null) {{
                if (busyForaging) return;
                busyForaging = true;

                const targetLeft = Math.floor(14 + Math.random() * 52);
                const targetBottom = Math.floor(160 + Math.random() * 68);

                acorn.style.left = (targetLeft + 6) + "%";
                acorn.style.bottom = (targetBottom + 36) + "px";
                acorn.style.opacity = "1";
                setTimeout(() => {{
                    acorn.style.bottom = (targetBottom - 8) + "px";
                }}, 120);

                if (targetLeft < currentLeft) {{
                    btn.classList.add("facing-left");
                }} else {{
                    btn.classList.remove("facing-left");
                }}
                applyFacing();

                btn.classList.remove("pouncing");
                btn.classList.add("running");

                requestAnimationFrame(() => {{
                    btn.style.left = targetLeft + "%";
                    btn.style.bottom = targetBottom + "px";
                }});

                currentLeft = targetLeft;
                currentBottom = targetBottom;

                setTimeout(() => {{
                    btn.classList.remove("running");
                    btn.classList.add("pouncing");
                    acorn.style.opacity = "0";
                    spawnNutPop(targetLeft + 4, targetBottom, "🌰");
                    triggerBoost(amount, customMsg || ("🌰 Found a nut! +" + amount + " XP"));
                    setTimeout(() => {{
                        btn.classList.remove("pouncing");
                        busyForaging = false;
                    }}, 460);
                }}, 860);
            }}

            function triggerBoost(amount = 5, customMsg = null) {{
                localXp += amount;
                const threshold = localLvl * 15;
                if (localXp >= threshold) {{
                    localLvl += 1;
                    pill.textContent = "🌟 LEVEL UP! Squirrel is now Lv." + localLvl;
                    spawnNutPop(currentLeft + 4, currentBottom, "✨");
                }} else {{
                    pill.textContent = customMsg || ("✨ Starlight Boost! +" + amount + " XP");
                }}
                syncTreeVisuals();
                btn.classList.remove("powered");
                void btn.offsetWidth;
                btn.classList.add("powered");
                pill.classList.add("show");
                setTimeout(() => pill.classList.remove("show"), 2000);
            }}

            syncTreeVisuals();
            applyFacing();
            btn.addEventListener("click", () => forageForNut(5));
            setInterval(() => forageForNut(5, "🌠 Shooting star nut! +5 XP"), 11000);
        </script>
        """,
        height=760,
    )
