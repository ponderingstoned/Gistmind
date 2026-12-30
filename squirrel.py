import json
import streamlit.components.v1 as components

def render_squirrel_habitat(memory: dict, last_reply: str):
    mem_str = json.dumps(memory).replace('"', '&quot;')
    rep_str = (last_reply or "Tap the mic or type below to brain-dump!").replace('"', '&quot;').replace('\n', '<br>')
    components.html(f"""
    <div id="box" style="width:100vw;height:100vh;background:radial-gradient(circle at 78% 18%,#1E3A5F 0%,#0D1B2A 45%,#060D16 100%);position:fixed;inset:0;overflow:hidden;font-family:sans-serif;user-select:none;">
        <!-- Anime Moon & Twinkling Stars -->
        <svg style="position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:1;">
            <defs>
                <radialGradient id="moonGlow" cx="50%" cy="50%" r="50%">
                    <stop offset="0%" stop-color="#FEF08A" stop-opacity="0.45"/>
                    <stop offset="100%" stop-color="#FEF08A" stop-opacity="0"/>
                </radialGradient>
                <linearGradient id="grassGrad" x1="0%" y1="0%" x2="0%" y2="100%">
                    <stop offset="0%" stop-color="#22C55E"/>
                    <stop offset="25%" stop-color="#15803D"/>
                    <stop offset="100%" stop-color="#052E16"/>
                </linearGradient>
                <linearGradient id="hillGrad" x1="0%" y1="0%" x2="0%" y2="100%">
                    <stop offset="0%" stop-color="#166534"/>
                    <stop offset="100%" stop-color="#064E3B"/>
                </linearGradient>
            </defs>
            <circle cx="82%" cy="16%" r="55" fill="url(#moonGlow)"/>
            <circle cx="82%" cy="16%" r="18" fill="#FEF9C3" opacity="0.9"/>
            <circle cx="14%" cy="12%" r="1.4" fill="#FFF" opacity="0.8"/>
            <circle cx="28%" cy="22%" r="1.1" fill="#BAE6FD" opacity="0.7"/>
            <circle cx="48%" cy="9%" r="1.6" fill="#FEF08A" opacity="0.85"/>
            <circle cx="64%" cy="26%" r="1.2" fill="#FFF" opacity="0.65"/>
            <circle cx="91%" cy="32%" r="1.5" fill="#BAE6FD" opacity="0.75"/>
            <!-- Soft Distant Anime Hills -->
            <path d="M-20,680 Q110,560 260,640 T520,620 L520,900 L-20,900 Z" fill="url(#hillGrad)" opacity="0.65"/>
        </svg>

        <!-- Top HUD -->
        <div style="position:relative;z-index:20;padding:12px 14px 0 14px;display:flex;justify-content:space-between;align-items:center;">
            <span id="lbl" style="color:#F8FAFC;font-size:11.5px;font-weight:600;background:rgba(15,23,42,0.72);border:1px solid rgba(255,255,255,0.12);padding:4px 10px;border-radius:12px;backdrop-filter:blur(4px);">✨ Tap squirrel to forage!</span>
            <span id="cnt" style="color:#4ADE80;font-size:11.5px;font-weight:bold;background:rgba(15,23,42,0.8);border:1px solid rgba(74,222,128,0.25);padding:4px 10px;border-radius:12px;backdrop-filter:blur(4px);">Tree: 0/10 | Ground: 0</span>
        </div>

        <!-- Floating Translucent Brain Vault -->
        <div style="position:relative;z-index:20;margin:8px 12px;background:rgba(15,23,42,0.56);backdrop-filter:blur(8px);border:1px solid rgba(255,255,255,0.15);border-radius:14px;padding:9px 12px;color:#F8FAFC;box-shadow:0 8px 24px rgba(0,0,0,0.35);">
            <div style="font-size:10.5px;color:#94A3B8;font-weight:700;">🎯 CURRENT FOCUS</div>
            <div id="f-box" style="font-size:12.5px;background:rgba(30,41,59,0.65);padding:5px 9px;border-radius:8px;margin:3px 0 6px 0;"></div>
            <div style="font-size:10.5px;color:#94A3B8;font-weight:700;">✅ ACTION ITEMS (Tap to feed squirrel)</div>
            <div id="t-box" style="margin:3px 0 6px 0;font-size:12.5px;"></div>
            <div style="font-size:10.5px;color:#94A3B8;font-weight:700;">🧱 CORE FACTS</div>
            <div id="c-box" style="margin-top:2px;font-size:12px;color:#CBD5E1;"></div>
        </div>

        <!-- Floating AI Reply -->
        <div style="position:relative;z-index:20;margin:0 12px;background:rgba(30,41,59,0.6);backdrop-filter:blur(6px);border:1px solid rgba(74,222,128,0.28);border-radius:12px;padding:7px 11px;font-size:12px;color:#E2E8F0;max-height:72px;overflow-y:auto;">{rep_str}</div>

        <!-- Lush Layered Anime Meadow -->
        <div style="position:absolute;bottom:0;left:0;right:0;height:275px;background:linear-gradient(180deg,#16A34A 0%,#15803D 18%,#064E3B 65%,#022C22 100%);border-top:2px solid #4ADE8066;z-index:2;pointer-events:none;box-shadow:inset 0 12px 24px rgba(74,222,128,0.18);">
            <!-- Grass Blades & Wildflowers -->
            <svg viewBox="0 0 400 80" width="100%" height="60" preserveAspectRatio="none" style="position:absolute;top:-14px;left:0;">
                <path d="M0,20 Q20,2 40,20 T80,20 T120,20 T160,20 T200,20 T240,20 T280,20 T320,20 T360,20 T400,20 L400,80 L0,80 Z" fill="#16A34A"/>
                <circle cx="48" cy="28" r="2.5" fill="#FEF08A"/>
                <circle cx="135" cy="36" r="2.2" fill="#F472B6"/>
                <circle cx="215" cy="24" r="2.5" fill="#FFF"/>
                <circle cx="290" cy="40" r="2.2" fill="#FEF08A"/>
            </svg>
        </div>

        <!-- Detailed Ghibli-Style Ancient Oak Tree -->
        <div style="position:absolute;right:-4px;bottom:175px;width:165px;height:230px;z-index:3;pointer-events:none;filter:drop-shadow(0 8px 14px rgba(0,0,0,0.55));">
            <svg viewBox="0 0 140 195" width="165" height="230">
                <defs>
                    <linearGradient id="barkGrad" x1="0%" y1="0%" x2="100%" y2="0%">
                        <stop offset="0%" stop-color="#451A03"/>
                        <stop offset="35%" stop-color="#78350F"/>
                        <stop offset="75%" stop-color="#92400E"/>
                        <stop offset="100%" stop-color="#451A03"/>
                    </linearGradient>
                    <radialGradient id="leafLight" cx="35%" cy="30%" r="65%">
                        <stop offset="0%" stop-color="#4ADE80"/>
                        <stop offset="55%" stop-color="#16A34A"/>
                        <stop offset="100%" stop-color="#14532D"/>
                    </radialGradient>
                    <radialGradient id="leafDark" cx="40%" cy="35%" r="65%">
                        <stop offset="0%" stop-color="#22C55E"/>
                        <stop offset="60%" stop-color="#15803D"/>
                        <stop offset="100%" stop-color="#052E16"/>
                    </radialGradient>
                    <radialGradient id="hollowWarm" cx="50%" cy="60%" r="55%">
                        <stop offset="0%" stop-color="#FBBF24"/>
                        <stop offset="65%" stop-color="#D97706"/>
                        <stop offset="100%" stop-color="#78350F"/>
                    </radialGradient>
                </defs>
                <!-- Gnarled Roots & Trunk -->
                <path d="M46,75 C44,120 38,162 20,185 L44,183 L55,172 L68,185 L92,184 L104,174 L120,185 C102,162 96,120 94,75 Z" fill="url(#barkGrad)"/>
                <!-- Bark Texture Lines -->
                <path d="M56,95 Q54,130 48,165 M84,92 Q86,128 92,162 M68,85 L68,110" stroke="#451A03" stroke-width="2" fill="none" opacity="0.55" stroke-linecap="round"/>
                <!-- Deep Hollow Opening -->
                <ellipse cx="70" cy="138" rx="16" ry="23" fill="#1C0A00" stroke="#451A03" stroke-width="3"/>
                <!-- Warm Glowing Acorn Stash Inside Hollow -->
                <ellipse id="glow" cx="70" cy="143" rx="12" ry="16" fill="url(#hollowWarm)" opacity="0"/>
                <!-- Lush Layered Anime Canopy -->
                <circle cx="38" cy="68" r="32" fill="url(#leafDark)"/>
                <circle cx="104" cy="68" r="32" fill="url(#leafDark)"/>
                <circle cx="70" cy="44" r="38" fill="url(#leafLight)"/>
                <circle cx="44" cy="54" r="26" fill="url(#leafLight)"/>
                <circle cx="96" cy="54" r="26" fill="url(#leafLight)"/>
                <!-- Sunlit Rim Highlights -->
                <path d="M46,20 A32,32 0 0,1 92,20" stroke="#86EFAC" stroke-width="2.5" fill="none" opacity="0.6" stroke-linecap="round"/>
            </svg>
        </div>

        <!-- Custom SVG Ground Acorn Pile & FX -->
        <div id="pile" style="position:absolute;right:148px;bottom:178px;width:165px;height:46px;pointer-events:none;z-index:4;"></div>
        <div id="fx" style="position:absolute;bottom:235px;left:45px;font-size:18px;opacity:0;pointer-events:none;z-index:12;transition:all 0.25s ease;">✨</div>

        <!-- Detailed Anime Squirrel -->
        <div id="sq" style="position:absolute;bottom:178px;left:24px;width:72px;height:64px;cursor:pointer;z-index:10;-webkit-tap-highlight-color:transparent;transition:left 0.5s cubic-bezier(0.34,1.56,0.64,1),bottom 0.5s ease,transform 0.15s ease;">
            <svg id="sqsvg" viewBox="0 0 80 72" width="72" height="64" style="overflow:visible;filter:drop-shadow(0 5px 6px rgba(0,0,0,0.65));">
                <defs>
                    <linearGradient id="furGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                        <stop offset="0%" stop-color="#F59E0B"/>
                        <stop offset="55%" stop-color="#D97706"/>
                        <stop offset="100%" stop-color="#92400E"/>
                    </linearGradient>
                    <linearGradient id="tailGrad" x1="0%" y1="100%" x2="100%" y2="0%">
                        <stop offset="0%" stop-color="#92400E"/>
                        <stop offset="50%" stop-color="#EA580C"/>
                        <stop offset="100%" stop-color="#FBBF24"/>
                    </linearGradient>
                </defs>
                <!-- Ground Contact Shadow -->
                <ellipse cx="42" cy="66" rx="18" ry="4" fill="#022C22" opacity="0.6"/>
                <!-- Fluffy Plumed Anime Tail -->
                <path d="M26,52 C4,50 -2,18 18,10 C32,4 38,20 29,32 C37,26 42,42 28,54 Z" fill="url(#tailGrad)"/>
                <ellipse cx="42" cy="48" rx="14" ry="16" fill="url(#furGrad)"/>
                <ellipse cx="46" cy="49" rx="8" ry="11" fill="#FEF3C7"/>
                <circle cx="50" cy="28" r="12" fill="url(#furGrad)"/>
                <path d="M41,19 L38,7 L47,16 Z" fill="#B45309"/>
                <path d="M51,18 L53,6 L58,17 Z" fill="#D97706"/>
                <circle cx="54" cy="26" r="3.2" fill="#0F172A"/>
                <circle cx="55.2" cy="24.8" r="1.2" fill="#FFFFFF"/>
                <circle cx="53.2" cy="27.2" r="0.6" fill="#FFFFFF" opacity="0.8"/>
                <ellipse cx="56" cy="31" rx="2.5" ry="1.5" fill="#FB7185" opacity="0.65"/>
                <circle cx="62" cy="28" r="1.8" fill="#451A03"/>
                <ellipse cx="55" cy="42" rx="6" ry="3.5" fill="#B45309"/>
                <g id="nut" style="display:none;">
                    <ellipse cx="63" cy="43" rx="5" ry="6.5" fill="#D97706"/>
                    <path d="M57,39 Q63,34 69,39 Z" fill="#5C2D0C"/>
                </g>
                <ellipse cx="36" cy="64" rx="7" ry="3.2" fill="#78350F"/>
                <ellipse cx="49" cy="64" rx="7" ry="3.2" fill="#78350F"/>
            </svg>
        </div>
    </div>
    <img src="x" data-mem="{mem_str}" onerror="
        const mem = JSON.parse(this.getAttribute('data-mem'));
        const MAX_TREE = 10;
        let nuts = parseInt(localStorage.getItem('gm_nuts') || '0');
        let busy = false;
        const box = document.getElementById('box');
        const sq = document.getElementById('sq');
        const sqsvg = document.getElementById('sqsvg');
        const nut = document.getElementById('nut');
        const fx = document.getElementById('fx');
        const lbl = document.getElementById('lbl');
        const cnt = document.getElementById('cnt');
        const glow = document.getElementById('glow');
        const pile = document.getElementById('pile');

        document.getElementById('f-box').innerText = mem.current_focus || 'Just getting started.';
        document.getElementById('c-box').innerHTML = (mem.core_facts && mem.core_facts.length) ? mem.core_facts.map(f => '• ' + f).join('<br>') : 'No core facts saved yet.';

        function makeAcornSvg() {{
            return '<svg viewBox=\'0 0 20 24\' width=\'17\' height=\'20\' style=\'filter:drop-shadow(0 2px 2px rgba(0,0,0,0.5));\'><ellipse cx=\'10\' cy=\'14\' rx=\'6.5\' ry=\'8\' fill=\'#D97706\'/><ellipse cx=\'8\' cy=\'12\' rx=\'2\' ry=\'4\' fill=\'#FDE68A\' opacity=\'0.55\'/><path d=\'M3,9 Q10,3 17,9 Z\' fill=\'#5C2D0C\'/><rect x=\'9\' y=\'2\' width=\'2\' height=\'3\' rx=\'1\' fill=\'#451A03\'/></svg>';
        }}

        function draw() {{
            const t = Math.min(nuts, MAX_TREE);
            const g = Math.max(0, nuts - MAX_TREE);
            cnt.innerText = 'Tree: ' + t + '/10 | Ground: ' + g;
            glow.setAttribute('opacity', (t / MAX_TREE) * 0.95);
            pile.innerHTML = '';
            for (let i = 0; i < Math.min(g, 18); i++) {{
                const s = document.createElement('div');
                s.innerHTML = makeAcornSvg();
                const rot = ((i * 23) % 40) - 20;
                s.style.cssText = 'position:absolute;right:' + ((i%6)*19 + Math.floor(i/6)*7) + 'px;bottom:' + (Math.floor(i/6)*10) + 'px;transform:rotate(' + rot + 'deg);';
                pile.appendChild(s);
            }}
        }}
        function pop(x, e) {{
            fx.style.left = x + 'px'; fx.innerText = e; fx.style.opacity = '1';
            setTimeout(() => fx.style.opacity = '0', 300);
        }}
        function feast() {{
            if (busy) return; busy = true;
            const w = box.clientWidth || 340;
            const treeX = w - 165;
            sq.style.transform = 'scaleX(1)'; sq.style.bottom = '178px'; sq.style.left = treeX + 'px';
            lbl.innerText = 'Task done! Feast time 😋';
            setTimeout(() => {{
                if (nuts <= 0) {{ pop(treeX + 12, '🎉💖'); lbl.innerText = 'Victory dance!'; busy = false; return; }}
                const iv = setInterval(() => {{
                    if (nuts > 0) {{
                        nuts = Math.max(0, nuts - (nuts > 12 ? Math.ceil(nuts/6) : 1));
                        localStorage.setItem('gm_nuts', nuts); draw(); pop(treeX + 10, '💖');
                    }} else {{ clearInterval(iv); lbl.innerText = 'All nuts eaten! 💪'; busy = false; }}
                }}, 200);
            }}, 500);
        }}

        const tBox = document.getElementById('t-box');
        let done = JSON.parse(sessionStorage.getItem('gm_done') || '[]');
        const active = (mem.action_items || []).filter(t => !done.includes(t));
        if (active.length) {{
            active.forEach(task => {{
                const row = document.createElement('label');
                row.style.cssText = 'display:flex;align-items:center;gap:8px;margin:4px 0;cursor:pointer;';
                const cb = document.createElement('input');
                cb.type = 'checkbox'; cb.style.accentColor = '#4ADE80';
                cb.onchange = () => {{
                    done.push(task); sessionStorage.setItem('gm_done', JSON.stringify(done));
                    row.style.textDecoration = 'line-through'; row.style.opacity = '0.5';
                    setTimeout(() => row.remove(), 350); feast();
                }};
                const sp = document.createElement('span'); sp.innerText = task;
                row.appendChild(cb); row.appendChild(sp); tBox.appendChild(row);
            }});
        }} else {{ tBox.innerText = 'No tasks extracted yet.'; }}

        sq.onclick = () => {{
            if (busy) return; busy = true;
            const w = box.clientWidth || 340;
            const treeX = w - 165;
            const curX = parseFloat(sq.style.left) || 24;
            const targetX = Math.floor(Math.random() * Math.max(60, w - 195)) + 12;
            const targetY = Math.floor(Math.random() * 48) + 175;
            sq.style.transform = targetX < curX ? 'scaleX(-1)' : 'scaleX(1)';
            lbl.innerText = 'Scampering...'; sq.style.left = targetX + 'px'; sq.style.bottom = targetY + 'px';
            setTimeout(() => {{
                lbl.innerText = 'Digging... 💨'; sqsvg.style.transform = 'translateY(5px) rotate(32deg)'; pop(targetX + 12, '💨');
                setTimeout(() => {{
                    sqsvg.style.transform = 'none'; nut.style.display = 'block'; pop(targetX + 12, '✨🌰');
                    lbl.innerText = 'Running to tree!'; sq.style.transform = 'scaleX(1)'; sq.style.left = treeX + 'px'; sq.style.bottom = '178px';
                    setTimeout(() => {{
                        nut.style.display = 'none'; nuts++; localStorage.setItem('gm_nuts', nuts); draw();
                        pop(treeX + 20, nuts > MAX_TREE ? '🌰⬇️' : '✨');
                        lbl.innerText = nuts > MAX_TREE ? 'Tree full! Piling outside!' : 'Stashed in tree!';
                        busy = false;
                    }}, 500);
                }}, 320);
            }}, 500);
        }};
        draw();
    " style="display:none;"/>
    """, height=760)
