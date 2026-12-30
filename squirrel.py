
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
                0%, 100% {{ filter: drop-shadow(0 8px 14px rgba(15, 23, 42, 0.55)); }}
                50% {{ filter: drop-shadow(0 0 22px rgba(253, 186, 116, 0.85)) drop-shadow(0 0 10px rgba(125, 211, 252, 0.55)); }}
            }}
            @keyframes nutPop {{
                0% {{ transform: translate(-50%, 0) scale(0.45); opacity: 0; }}
                25% {{ transform: translate(-50%, -28px) scale(1.18); opacity: 1; }}
                100% {{ transform: translate(-50%, -74px) scale(0.92); opacity: 0; }}
            }}
            @keyframes shadowSquash {{
                0%, 100% {{ transform: translateX(-50%) scale(1); opacity: 0.48; }}
                50% {{ transform: translateX(-50%) scale(0.74); opacity: 0.25; }}
            }}
            @keyframes tailWaveIdle {{
                0%, 100% {{ transform: rotate(-3deg); }}
                50% {{ transform: rotate(6deg); }}
            }}
            @keyframes tailWaveRun {{
                0%, 100% {{ transform: rotate(-17deg); }}
                50% {{ transform: rotate(15deg); }}
            }}
            @keyframes headBobIdle {{
                0%, 100% {{ transform: rotate(0deg) translateY(0); }}
                50% {{ transform: rotate(-4deg) translateY(-1.5px); }}
            }}
            @keyframes headBobRun {{
                0%, 100% {{ transform: rotate(-6deg) translateY(-1px); }}
                50% {{ transform: rotate(5deg) translateY(1.8px); }}
            }}
            @keyframes legFrontSwing {{
                0%, 100% {{ transform: rotate(22deg); }}
                50% {{ transform: rotate(-24deg); }}
            }}
            @keyframes legBackSwing {{
                0%, 100% {{ transform: rotate(-22deg); }}
                50% {{ transform: rotate(24deg); }}
            }}
            @keyframes earFlick {{
                0%, 84%, 100% {{ transform: rotate(0deg); }}
                89% {{ transform: rotate(-12deg); }}
                94% {{ transform: rotate(4deg); }}
            }}
            @keyframes bodyHopRun {{
                0%, 100% {{ transform: translateY(0px) rotate(-2.5deg); }}
                50% {{ transform: translateY(-7px) rotate(2.5deg); }}
            }}
            @keyframes bodyIdle {{
                0%, 100% {{ transform: translateY(0px); }}
                50% {{ transform: translateY(-1.8px); }}
            }}
            @keyframes canopySway {{
                0%, 100% {{ transform: rotate(-1deg); }}
                50% {{ transform: rotate(1.1deg); }}
            }}
            @keyframes lanternFlicker {{
                0%, 100% {{ opacity: 0.88; }}
                50% {{ opacity: 1; }}
            }}
            @keyframes leafDrift {{
                0% {{ transform: translate(0, 0) rotate(0deg); opacity: 0; }}
                15% {{ opacity: 0.9; }}
                85% {{ opacity: 0.75; }}
                100% {{ transform: translate(-65px, 165px) rotate(240deg); opacity: 0; }}
            }}

            .shooting-star {{
                position: absolute;
                top: 85px;
                left: 45px;
                width: 90px;
                height: 2.5px;
                border-radius: 999px;
                background: linear-gradient(90deg, rgba(255,255,255,0), #FDE68A, #FFFFFF);
                animation: shootStar 9s ease-in-out infinite;
                pointer-events: none;
                z-index: 6;
            }}
            .squirrel-orb {{
                position: absolute;
                left: 19%;
                bottom: 180px;
                width: 124px;
                height: 102px;
                border-radius: 999px;
                background: transparent;
                display: flex;
                align-items: center;
                justify-content: center;
                cursor: pointer;
                z-index: 15;
            }}
            .squirrel-orb::after {{
                content: "";
                position: absolute;
                bottom: 2px;
                left: 55%;
                width: 72px;
                height: 13px;
                border-radius: 999px;
                background: rgba(18, 12, 8, 0.58);
                filter: blur(7px);
                animation: shadowSquash 2.2s ease-in-out infinite;
                pointer-events: none;
            }}
            .squirrel-orb.powered .squirrel-rig {{
                animation: starAura 1s ease-in-out 3;
            }}
            .squirrel-rig {{
                width: 122px;
                height: 100px;
                overflow: visible;
                filter: drop-shadow(0 8px 14px rgba(15, 23, 42, 0.55));
                transition: transform 0.22s ease;
            }}
            .squirrel-orb.facing-left .squirrel-rig {{
                transform: scaleX(-1);
            }}
            .rig-body {{
                transform-origin: 58px 58px;
                animation: bodyIdle 2.5s ease-in-out infinite;
            }}
            .rig-tail {{
                transform-origin: 43px 56px;
                animation: tailWaveIdle 2.8s ease-in-out infinite;
            }}
            .rig-head {{
                transform-origin: 68px 42px;
                animation: headBobIdle 3.2s ease-in-out infinite;
            }}
            .rig-ear {{
                transform-origin: 69px 25px;
                animation: earFlick 5s ease-in-out infinite;
            }}
            .rig-front-leg, .rig-front-arm {{
                transform-origin: 67px 59px;
            }}
            .rig-back-leg, .rig-back-arm {{
                transform-origin: 47px 59px;
            }}
            .squirrel-orb.running .rig-body {{
                animation: bodyHopRun 0.42s ease-in-out infinite;
            }}
            .squirrel-orb.running .rig-tail {{
                animation: tailWaveRun 0.42s ease-in-out infinite;
            }}
            .squirrel-orb.running .rig-head {{
                animation: headBobRun 0.42s ease-in-out infinite;
            }}
            .squirrel-orb.running .rig-front-leg,
            .squirrel-orb.running .rig-front-arm {{
                animation: legFrontSwing 0.42s ease-in-out infinite;
            }}
            .squirrel-orb.running .rig-back-leg,
            .squirrel-orb.running .rig-back-arm {{
                animation: legBackSwing 0.42s ease-in-out infinite;
            }}
            .tree-canopy {{
                transform-origin: 92px 104px;
                animation: canopySway 6s ease-in-out infinite;
            }}
            .ambient-leaf {{
                position: absolute;
                pointer-events: none;
                z-index: 5;
                animation: leafDrift 7.5s linear infinite;
            }}
            .acorn-drop {{
                position: absolute;
                bottom: 176px;
                left: 55%;
                font-size: 22px;
                z-index: 12;
                pointer-events: none;
                filter: drop-shadow(0 4px 8px rgba(0,0,0,0.5));
                transition: left 0.35s ease, bottom 0.35s ease, opacity 0.25s ease;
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
                background: rgba(15, 23, 42, 0.88);
                border: 1px solid rgba(253, 186, 116, 0.55);
                color: #FEF3C7;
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
                text-shadow: 0 2px 12px rgba(9, 21, 38, 0.92), 0 0 5px rgba(9, 21, 38, 0.95);
            }}
            .task-chip {{
                display: inline-block;
                margin: 2px 6px 2px 0;
                padding: 2px 0;
                color: #FDE68A;
                font-size: 12px;
                text-decoration: underline;
                text-underline-offset: 3px;
                text-shadow: 0 2px 8px rgba(0, 0, 0, 0.9);
            }}
            .mood-btn {{
                background: rgba(15, 23, 42, 0.58);
                border: 1px solid rgba(253, 230, 138, 0.35);
                color: #FEF3C7;
                font-size: 10.5px;
                font-weight: 700;
                padding: 3px 8px;
                border-radius: 999px;
                cursor: pointer;
                text-shadow: 0 1px 4px rgba(0,0,0,0.85);
            }}
        </style>

        <div id="box" style="width:100vw;height:100vh;background:linear-gradient(180deg,#4A7885 0%,#7CA4AD 38%,#C7D2C6 60%,#7D5B39 62%,#3A2B1E 100%);position:fixed;inset:0;overflow:hidden;font-family:sans-serif;user-select:none;">
            <div class="shooting-star"></div>
            <div id="power-pill" class="power-pill">✨ Starlight Boost! +5 XP</div>

            <!-- Soft misty woodland backdrop + sunbeams -->
            <svg viewBox="0 0 400 800" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:1;">
                <defs>
                    <radialGradient id="sunGlow" cx="76%" cy="18%" r="60%">
                        <stop offset="0%" stop-color="#FFFBEB" stop-opacity="0.65"/>
                        <stop offset="45%" stop-color="#FDE68A" stop-opacity="0.22"/>
                        <stop offset="100%" stop-color="#94A3B8" stop-opacity="0"/>
                    </radialGradient>
                    <linearGradient id="bgTreeMist" x1="0%" y1="0%" x2="0%" y2="100%">
                        <stop offset="0%" stop-color="#5B7E8A" stop-opacity="0.68"/>
                        <stop offset="65%" stop-color="#8FA9AD" stop-opacity="0.45"/>
                        <stop offset="100%" stop-color="#C8B69E" stop-opacity="0.2"/>
                    </linearGradient>
                    <linearGradient id="fgFrameTrunk" x1="0%" y1="0%" x2="100%" y2="0%">
                        <stop offset="0%" stop-color="#1E1510"/>
                        <stop offset="70%" stop-color="#3E2A20"/>
                        <stop offset="100%" stop-color="#6D4C3D" stop-opacity="0.4"/>
                    </linearGradient>
                    <linearGradient id="sunBeam" x1="100%" y1="0%" x2="0%" y2="100%">
                        <stop offset="0%" stop-color="#FEF3C7" stop-opacity="0.26"/>
                        <stop offset="100%" stop-color="#FEF3C7" stop-opacity="0"/>
                    </linearGradient>
                </defs>
                <rect width="400" height="800" fill="url(#sunGlow)"/>
                <polygon points="395,0 245,0 70,560 220,560" fill="url(#sunBeam)"/>
                <polygon points="330,0 295,0 165,560 205,560" fill="url(#sunBeam)"/>

                <!-- Misty background trunks -->
                <path d="M52,0 L70,0 L78,520 L44,520 Z" fill="url(#bgTreeMist)"/>
                <path d="M118,0 L132,0 L138,520 L112,520 Z" fill="url(#bgTreeMist)" opacity="0.72"/>
                <path d="M188,0 L204,0 L212,520 L180,520 Z" fill="url(#bgTreeMist)" opacity="0.58"/>
                <path d="M254,0 L268,0 L274,520 L248,520 Z" fill="url(#bgTreeMist)" opacity="0.65"/>
                <path d="M312,0 L328,0 L336,520 L304,520 Z" fill="url(#bgTreeMist)" opacity="0.5"/>

                <!-- Soft framing trunks on left & right edges -->
                <path d="M-12,0 L28,0 Q34,260 44,560 L-12,560 Z" fill="url(#fgFrameTrunk)" opacity="0.75"/>
                <path d="M372,0 L412,0 L412,560 L358,560 Q368,260 372,0 Z" fill="url(#fgFrameTrunk)" opacity="0.62"/>

                <path id="moon-disc" d="M332,126 A14,14 0 1,0 344,148 A11,11 0 1,1 332,126 Z" fill="#FEF3C7" opacity="0.55"/>

                <g id="extra-fireflies" style="display:none;">
                    <circle cx="58" cy="545" r="3" fill="#FDE68A" opacity="0.85"/>
                    <circle cx="155" cy="525" r="2.6" fill="#FDBA74" opacity="0.8"/>
                    <circle cx="235" cy="555" r="3.2" fill="#FEF3C7" opacity="0.85"/>
                </g>
            </svg>

            <div style="position:relative;z-index:20;padding:12px 14px 0 14px;display:flex;justify-content:space-between;align-items:center;gap:6px;">
                <div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap;">
                    <span id="lbl" class="hud-text" style="color:#FEF3C7;font-size:11.5px;font-weight:700;">✨ Tap squirrel to forage!</span>
                    <button id="sky-btn" class="mood-btn" type="button">🍂 Sunlit</button>
                    <button id="season-btn" class="mood-btn" type="button">🍁 Amber</button>
                </div>
                <span id="cnt" class="hud-text" style="color:#FDE68A;font-size:11.5px;font-weight:800;">Lv.{level} | XP {xp}</span>
            </div>

            <div class="hud-text" style="position:relative;z-index:20;margin:10px 14px 6px 14px;color:#FFFBEB;">
                <div style="font-size:10.5px;color:#FDE68A;font-weight:800;letter-spacing:0.4px;">🎯 CURRENT FOCUS</div>
                <div id="f-box" style="font-size:13px;padding:2px 0 7px 0;color:#FFFFFF;"></div>
                <div style="font-size:10.5px;color:#FDE68A;font-weight:800;letter-spacing:0.4px;">✅ ACTION ITEMS (Tap to evolve tree & feed)</div>
                <div id="t-box" style="padding:2px 0 7px 0;font-size:12.5px;"></div>
                <div style="font-size:10.5px;color:#FDE68A;font-weight:800;letter-spacing:0.4px;">🧱 CORE FACTS</div>
                <div id="c-box" style="padding-top:2px;font-size:12px;color:#FEF3C7;"></div>
            </div>

            <div class="hud-text" style="position:relative;z-index:20;margin:4px 14px;font-size:12.5px;color:#FFFBEB;max-height:72px;overflow-y:auto;">{rep_str}</div>

            <!-- Painterly curved mossy log & woodland ground -->
            <div id="ground-layer" style="position:absolute;bottom:0;left:0;right:0;height:275px;background:linear-gradient(180deg,#7B5233 0%,#4E3524 42%,#281B14 100%);z-index:2;pointer-events:none;">
                <svg viewBox="0 0 400 120" width="100%" height="115" preserveAspectRatio="none" style="position:absolute;top:-34px;left:0;">
                    <defs>
                        <linearGradient id="logGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                            <stop offset="0%" stop-color="#A67C52"/>
                            <stop offset="52%" stop-color="#6B4830"/>
                            <stop offset="100%" stop-color="#362216"/>
                        </linearGradient>
                    </defs>
                    <path id="grass-back" d="M0,55 Q195,-12 400,52 L400,120 L0,120 Z" fill="url(#logGrad)"/>
                    <path d="M55,48 Q195,2 340,46" fill="none" stroke="#3B2416" stroke-width="2.2" opacity="0.55"/>
                    <path d="M82,66 Q205,24 318,64" fill="none" stroke="#2A180E" stroke-width="2" opacity="0.45"/>
                    <path id="grass-front" d="M128,36 Q156,22 184,34 Q165,44 128,36 Z" fill="#84A952" opacity="0.72"/>
                    <ellipse cx="205" cy="108" rx="34" ry="18" fill="#1B100A"/>
                </svg>
            </div>

            <!-- Painterly Spirit Oak -->
            <div style="position:absolute;right:-8px;bottom:175px;width:190px;height:248px;z-index:3;pointer-events:none;filter:drop-shadow(0 12px 18px rgba(15,23,42,0.5));">
                <svg viewBox="0 0 180 230" width="190" height="248">
                    <defs>
                        <linearGradient id="barkGrad" x1="0%" y1="0%" x2="100%" y2="0%">
                            <stop offset="0%" stop-color="#3A241A"/>
                            <stop offset="55%" stop-color="#6B4835"/>
                            <stop offset="100%" stop-color="#A8826B"/>
                        </linearGradient>
                    </defs>
                    <path d="M64,98 C60,150 50,192 24,218 L58,215 L75,202 L91,219 L119,216 L135,203 L158,217 C131,191 120,150 118,98 Z" fill="url(#barkGrad)"/>
                    <path d="M77,114 Q68,150 61,186 M106,112 Q114,154 122,190" stroke="#2D1B12" stroke-width="2" stroke-linecap="round" fill="none" opacity="0.55"/>
                    <ellipse cx="91" cy="164" rx="15" ry="22" fill="#22130C"/>
                    <ellipse id="glow" cx="91" cy="169" rx="9" ry="14" fill="#FBBF24" opacity="0.28"/>
                    <g class="tree-canopy">
                        <path id="leaf-back" d="M18,104 C6,92 14,66 36,64 C44,42 70,38 86,50 C104,34 136,40 144,62 C164,66 170,92 154,108 C164,124 142,138 124,128 C106,138 74,138 56,128 C34,136 12,120 18,104 Z" fill="#9A3412"/>
                        <path id="leaf-mid" d="M28,94 C18,82 26,60 46,60 C56,38 82,36 95,48 C112,34 138,42 144,62 C160,66 162,90 146,100 C128,112 52,112 28,94 Z" fill="#EA580C"/>
                        <path id="leaf-rim" d="M46,60 C56,38 82,36 95,48 C112,34 138,42 144,62 C126,54 105,56 92,64 C76,54 58,54 46,60 Z" fill="#FDBA74" opacity="0.88"/>
                    </g>
                    <g id="tree-lanterns" style="display:none;animation:lanternFlicker 3s ease-in-out infinite;">
                        <line x1="36" y1="114" x2="36" y2="128" stroke="#451A03" stroke-width="1.4"/>
                        <rect x="30" y="128" width="12" height="15" rx="4" fill="#FDE68A" stroke="#92400E" stroke-width="1.2"/>
                        <circle cx="36" cy="135" r="13" fill="#FBBF24" opacity="0.26"/>
                        <line x1="144" y1="112" x2="144" y2="126" stroke="#451A03" stroke-width="1.4"/>
                        <rect x="138" y="126" width="12" height="15" rx="4" fill="#FDE68A" stroke="#92400E" stroke-width="1.2"/>
                        <circle cx="144" cy="133" r="13" fill="#FBBF24" opacity="0.26"/>
                    </g>
                    <g id="tree-bird" style="display:none;">
                        <ellipse cx="94" cy="40" rx="8" ry="5.5" fill="#FFFBEB"/>
                        <circle cx="100" cy="37" r="4" fill="#FEF3C7"/>
                        <polygon points="104,37 109,38.5 104,40" fill="#F59E0B"/>
                    </g>
                </svg>
            </div>

            <div id="acorn-target" class="acorn-drop" style="opacity:0;">🌰</div>

            <!-- Painterly feathered squirrel rig -->
            <div id="squirrel-btn" class="squirrel-orb" title="Starlight Boost">
                <svg class="squirrel-rig" viewBox="0 0 120 100">
                    <defs>
                        <linearGradient id="russetFur" x1="0%" y1="0%" x2="100%" y2="100%">
                            <stop offset="0%" stop-color="#F59E0B"/>
                            <stop offset="48%" stop-color="#C2410C"/>
                            <stop offset="100%" stop-color="#6A220E"/>
                        </linearGradient>
                        <linearGradient id="plumeTail" x1="10%" y1="100%" x2="90%" y2="5%">
                            <stop offset="0%" stop-color="#6A220E"/>
                            <stop offset="42%" stop-color="#C2410C"/>
                            <stop offset="76%" stop-color="#F59E0B"/>
                            <stop offset="100%" stop-color="#FDE68A"/>
                        </linearGradient>
                        <linearGradient id="creamBelly" x1="0%" y1="0%" x2="0%" y2="100%">
                            <stop offset="0%" stop-color="#FFFBEB"/>
                            <stop offset="100%" stop-color="#FDE68A"/>
                        </linearGradient>
                        <filter id="softFur" x="-15%" y="-15%" width="130%" height="130%">
                            <feGaussianBlur stdDeviation="0.55"/>
                        </filter>
                    </defs>

                    <g class="rig-back-leg">
                        <path d="M47,60 C37,65 29,73 29,80 C34,82 43,81 49,75 C53,70 55,64 57,60 Z" fill="#7C2D12"/>
                    </g>
                    <g class="rig-back-arm">
                        <path d="M53,55 C46,61 42,68 44,72 C48,73 53,68 57,61 Z" fill="#9A3412"/>
                    </g>

                    <!-- Feathery multi-strand tail -->
                    <g class="rig-tail">
                        <path d="M44,62 C18,72 2,52 9,26 C15,8 37,4 49,21 C56,31 48,42 40,46 C34,50 38,56 48,58 Z" fill="url(#plumeTail)"/>
                        <path d="M36,56 C16,56 10,36 19,21 M41,53 C25,49 21,31 29,18 M45,49 C34,42 32,27 39,17 M48,44 C41,36 42,25 47,20" fill="none" stroke="#FDE68A" stroke-width="1.35" stroke-linecap="round" opacity="0.72" filter="url(#softFur)"/>
                    </g>

                    <g class="rig-body">
                        <path d="M40,60 C40,45 57,41 71,49 C78,54 76,67 64,71 C51,74 40,69 40,60 Z" fill="url(#russetFur)"/>
                        <path d="M54,54 C64,54 70,62 64,69 C56,71 48,66 51,58 Z" fill="url(#creamBelly)" opacity="0.9"/>

                        <g class="rig-front-leg">
                            <path d="M61,62 C70,66 79,72 85,79 C81,82 73,82 68,77 C63,72 60,67 57,63 Z" fill="#B45309"/>
                        </g>
                        <g class="rig-front-arm">
                            <path d="M65,54 C74,57 82,63 84,69 C80,71 74,69 70,64 C66,60 63,58 61,56 Z" fill="#C2410C"/>
                        </g>

                        <g class="rig-head">
                            <g class="rig-ear">
                                <path d="M64,33 C66,18 72,10 77,7 C75,16 76,24 72,34 Z" fill="#9A3412"/>
                                <path d="M68,30 L75,12 M70,31 L78,17 M72,32 L80,23" stroke="#FFFBEB" stroke-width="0.85" stroke-linecap="round" opacity="0.78"/>
                            </g>
                            <path d="M57,42 C57,29 72,26 83,32 C90,37 91,46 83,50 C73,53 59,50 57,42 Z" fill="url(#russetFur)"/>
                            <path d="M77,40 C85,41 88,45 83,49 C77,50 74,46 75,42 Z" fill="url(#creamBelly)" opacity="0.88"/>
                            <ellipse cx="75" cy="39" rx="3.2" ry="3.8" fill="#1E1B18"/>
                            <circle cx="76.3" cy="37.5" r="1.35" fill="#FFFBEB"/>
                            <circle cx="86.5" cy="43.5" r="1.55" fill="#451A03"/>
                            <path d="M79,42 Q72,33 63,30 M79,44 Q71,40 61,40 M79,46 Q72,46 63,48" fill="none" stroke="#FFFBEB" stroke-width="0.75" opacity="0.68"/>
                        </g>
                    </g>
                </svg>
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
            const skyBtn = document.getElementById("sky-btn");
            const seasonBtn = document.getElementById("season-btn");
            const ground = document.getElementById("ground-layer");
            const grassBack = document.getElementById("grass-back");
            const grassFront = document.getElementById("grass-front");
            const moonDisc = document.getElementById("moon-disc");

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

            const skyModes = [
                {{ label: "🍂 Sunlit", bg: "linear-gradient(180deg,#4A7885 0%,#7CA4AD 38%,#C7D2C6 60%,#7D5B39 62%,#3A2B1E 100%)", moon: "#FEF3C7" }},
                {{ label: "🌙 Night", bg: "linear-gradient(180deg,#050814 0%,#0E1D38 42%,#1E3A5F 62%,#0B281E 63%,#041711 100%)", moon: "#FEF9C3" }},
                {{ label: "🌅 Dawn", bg: "linear-gradient(180deg,#1E1B4B 0%,#7C2D12 38%,#F59E0B 62%,#14532D 63%,#052E16 100%)", moon: "#FDE68A" }},
            ];
            const seasons = [
                {{ label: "🍁 Amber", back: "#9A3412", mid: "#EA580C", rim: "#FDBA74", grass: "url(#logGrad)", ground: "linear-gradient(180deg,#7B5233 0%,#4E3524 42%,#281B14 100%)", glyph: "🍁" }},
                {{ label: "🌸 Sakura", back: "#831843", mid: "#F472B6", rim: "#FBCFE8", grass: "#15803D", ground: "linear-gradient(180deg,#15803D 0%,#0F5132 32%,#062C1E 100%)", glyph: "🌸" }},
                {{ label: "🍃 Forest", back: "#064E3B", mid: "#15803D", rim: "#34D399", grass: "#15803D", ground: "linear-gradient(180deg,#15803D 0%,#0F5132 32%,#062C1E 100%)", glyph: "🍃" }},
                {{ label: "❄️ Frost", back: "#1E3A8A", mid: "#60A5FA", rim: "#E0F2FE", grass: "#475569", ground: "linear-gradient(180deg,#64748B 0%,#334155 32%,#0F172A 100%)", glyph: "❄️" }},
            ];

            let skyIdx = 0;
            let seasonIdx = 0;

            function applyMoods() {{
                const sk = skyModes[skyIdx];
                const se = seasons[seasonIdx];
                box.style.background = sk.bg;
                moonDisc.setAttribute("fill", sk.moon);
                skyBtn.textContent = sk.label;
                seasonBtn.textContent = se.label;

                ground.style.background = se.ground;
                grassBack.setAttribute("fill", se.grass);
                grassFront.setAttribute("fill", se.grass);

                leafBack.setAttribute("fill", se.back);
                leafMid.setAttribute("fill", se.mid);
                leafRim.setAttribute("fill", se.rim);
            }}

            function spawnAmbientLeaf() {{
                const se = seasons[seasonIdx];
                const leaf = document.createElement("div");
                leaf.className = "ambient-leaf";
                leaf.textContent = se.glyph;
                leaf.style.fontSize = (12 + Math.random() * 7) + "px";
                leaf.style.left = (20 + Math.random() * 72) + "%";
                leaf.style.top = (28 + Math.random() * 28) + "%";
                leaf.style.animationDuration = (5.5 + Math.random() * 4) + "s";
                box.appendChild(leaf);
                setTimeout(() => leaf.remove(), 9600);
            }}

            skyBtn.addEventListener("click", () => {{
                skyIdx = (skyIdx + 1) % skyModes.length;
                applyMoods();
            }});
            seasonBtn.addEventListener("click", () => {{
                seasonIdx = (seasonIdx + 1) % seasons.length;
                applyMoods();
            }});

            function syncTreeVisuals() {{
                badge.textContent = "Lv." + localLvl + " | XP " + localXp;
                glow.setAttribute("opacity", Math.min(0.95, 0.25 + localLvl * 0.12));
                if (localLvl >= 2) {{
                    lanterns.style.display = "block";
                    fireflies.style.display = "block";
                }}
                if (localLvl >= 3) {{
                    bird.style.display = "block";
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

            let currentLeft = 19;
            let currentBottom = 180;
            let busyForaging = false;
            let rafId = null;

            function animateMoveTo(targetLeft, targetBottom, durationMs, onDone) {{
                if (rafId) cancelAnimationFrame(rafId);
                const startLeft = currentLeft;
                const startBottom = currentBottom;
                const startTime = performance.now();

                function step(now) {{
                    const t = Math.min(1, (now - startTime) / durationMs);
                    const ease = t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
                    const arcHeight = Math.sin(t * Math.PI) * 14;
                    currentLeft = startLeft + (targetLeft - startLeft) * ease;
                    currentBottom = startBottom + (targetBottom - startBottom) * ease + arcHeight;
                    btn.style.left = currentLeft + "%";
                    btn.style.bottom = currentBottom + "px";

                    if (t < 1) {{
                        rafId = requestAnimationFrame(step);
                    }} else {{
                        currentLeft = targetLeft;
                        currentBottom = targetBottom;
                        btn.style.left = currentLeft + "%";
                        btn.style.bottom = currentBottom + "px";
                        if (onDone) onDone();
                    }}
                }}
                rafId = requestAnimationFrame(step);
            }}

            function forageForNut(amount = 5, customMsg = null) {{
                if (busyForaging) return;
                busyForaging = true;

                const targetLeft = Math.floor(10 + Math.random() * 50);
                const targetBottom = Math.floor(158 + Math.random() * 64);

                acorn.style.left = (targetLeft + 8) + "%";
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

                btn.classList.add("running");

                animateMoveTo(targetLeft, targetBottom, 980, () => {{
                    btn.classList.remove("running");
                    acorn.style.opacity = "0";
                    spawnNutPop(targetLeft + 5, targetBottom, "🌰");
                    triggerBoost(amount, customMsg || ("🌰 Found a nut! +" + amount + " XP"));
                    busyForaging = false;
                }});
            }}

            function triggerBoost(amount = 5, customMsg = null) {{
                localXp += amount;
                const threshold = localLvl * 15;
                if (localXp >= threshold) {{
                    localLvl += 1;
                    pill.textContent = "🌟 LEVEL UP! Squirrel is now Lv." + localLvl;
                    spawnNutPop(currentLeft + 5, currentBottom, "✨");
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
            applyMoods();
            setInterval(spawnAmbientLeaf, 1650);
            btn.addEventListener("click", () => forageForNut(5));
            setInterval(() => forageForNut(5, "🌠 Shooting star nut! +5 XP"), 11000);
        </script>
        """,
        height=760,
    )
