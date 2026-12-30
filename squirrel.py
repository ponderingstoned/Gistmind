import json
import streamlit.components.v1 as components

def render_squirrel_habitat(memory: dict, last_reply: str):
    mem_str = json.dumps(memory).replace('"', '&quot;')
    rep_str = (last_reply or "Tap the mic or type below to brain-dump!").replace('"', '&quot;').replace('\n', '<br>')
    components.html(f"""
    <div id="box" style="width:100vw;height:100vh;background:linear-gradient(180deg,#050814 0%,#0E1D38 42%,#1E3A5F 62%,#0B281E 63%,#041711 100%);position:fixed;inset:0;overflow:hidden;font-family:sans-serif;user-select:none;">
        <!-- Anime Crescent Moon, Shooting Star, Distant Mountain Silhouette & Fireflies -->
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
            <!-- Glowing Anime Crescent Moon -->
            <circle cx="325" cy="155" r="70" fill="url(#animeMoonHalo)"/>
            <path d="M322,132 A22,22 0 1,0 342,162 A18,18 0 1,1 322,132 Z" fill="#FEF9C3"/>
            <!-- Shooting Star Streak -->
            <line x1="65" y1="95" x2="145" y2="138" stroke="url(#shootGrad)" stroke-width="1.8" stroke-linecap="round"/>
            <circle cx="145" cy="138" r="2" fill="#FFFFFF"/>
            <!-- Crisp Stars -->
            <path d="M55,175 L57,181 L63,183 L57,185 L55,191 L53,185 L47,183 L53,181 Z" fill="#FEF08A" opacity="0.85"/>
            <path d="M235,115 L236.5,119 L240.5,120.5 L236.5,122 L235,126 L233.5,122 L229.5,120.5 L233.5,119 Z" fill="#E0F2FE" opacity="0.8"/>
            <circle cx="185" cy="195" r="1.3" fill="#FFF" opacity="0.7"/>
            <circle cx="285" cy="225" r="1.5" fill="#BAE6FD" opacity="0.75"/>
            <!-- Distant Anime Mountain Ridge -->
            <path d="M0,505 L65,455 L125,485 L210,435 L295,480 L360,448 L400,470 L400,530 L0,530 Z" fill="url(#mtnGrad)" opacity="0.75"/>
            <!-- Glowing Spirit Fireflies -->
            <circle cx="52" cy="545" r="3" fill="#A7F3D0" opacity="0.85"/>
            <circle cx="165" cy="520" r="2.5" fill="#FDE047" opacity="0.9"/>
            <circle cx="220" cy="560" r="3.5" fill="#6EE7B7" opacity="0.75"/>
            <circle cx="95" cy="585" r="2.2" fill="#FEF08A" opacity="0.8"/>
        </svg>

        <!-- Top HUD -->
        <div style="position:relative;z-index:20;padding:12px 14px 0 14px;display:flex;justify-content:space-between;align-items:center;">
            <span id="lbl" style="color:#F8FAFC;font-size:11.5px;font-weight:600;background:rgba(9,13,26,0.78);border:1px solid rgba(186,230,253,0.2);padding:4px 10px;border-radius:12px;backdrop-filter:blur(4px);">✨ Tap squirrel to forage!</span>
            <span id="cnt" style="color:#6EE7B7;font-size:11.5px;font-weight:bold;background:rgba(9,13,26,0.85);border:1px solid rgba(110,231,183,0.28);padding:4px 10px;border-radius:12px;backdrop-filter:blur(4px);">Tree: 0/10 | Ground: 0</span>
        </div>

        <!-- Floating Translucent Brain Vault -->
        <div style="position:relative;z-index:20;margin:8px 12px;background:rgba(10,16,30,0.62);backdrop-filter:blur(8px);border:1px solid rgba(186,230,253,0.16);border-radius:14px;padding:9px 12px;color:#F8FAFC;box-shadow:0 8px 24px rgba(0,0,0,0.45);">
            <div style="font-size:10.5px;color:#94A3B8;font-weight:700;">🎯 CURRENT FOCUS</div>
            <div id="f-box" style="font-size:12.5px;background:rgba(30,41,59,0.65);padding:5px 9px;border-radius:8px;margin:3px 0 6px 0;"></div>
            <div style="font-size:10.5px;color:#94A3B8;font-weight:700;">✅ ACTION ITEMS (Tap to feed squirrel)</div>
            <div id="t-box" style="margin:3px 0 6px 0;font-size:12.5px;"></div>
            <div style="font-size:10.5px;color:#94A3B8;font-weight:700;">🧱 CORE FACTS</div>
            <div id="c-box" style="margin-top:2px;font-size:12px;color:#CBD5E1;"></div>
        </div>

        <!-- Floating AI Reply -->
        <div style="position:relative;z-index:20;margin:0 12px;background:rgba(15,23,42,0.65);backdrop-filter:blur(6px);border:1px solid rgba(110,231,183,0.28);border-radius:12px;padding:7px 11px;font-size:12px;color:#E2E8F0;max-height:72px;overflow-y:auto;">{rep_str}</div>

        <!-- Cel-Shaded Anime Grass Field -->
        <div style="position:absolute;bottom:0;left:0;right:0;height:275px;background:linear-gradient(180deg,#15803D 0%,#0F5132 32%,#062C1E 100%);border-top:2px solid #34D39988;z-index:2;pointer-events:none;">
            <svg viewBox="0 0 400 70" width="100%" height="55" preserveAspectRatio="none" style="position:absolute;top:-16px;left:0;">
                <!-- Sharp Anime Grass Tufts -->
                <path d="M0,25 L12,12 L20,24 L35,8 L46,24 L68,14 L82,25 L110,10 L124,25 L155,14 L170,25 L205,9 L220,25 L258,13 L272,25 L310,11 L325,25 L365,12 L380,25 L400,15 L400,70 L0,70 Z" fill="#15803D"/>
                <path d="M0,32 Q120,22 240,34 T400,28 L400,70 L0,70 Z" fill="#0F5132" opacity="0.7"/>
            </svg>
        </div>

        <!-- Cel-Shaded Anime Ancient Spirit Oak (Hand-Drawn Style Foliage Clusters & Sharp Bark Shadows) -->
        <div style="position:absolute;right:-8px;bottom:175px;width:185px;height:245px;z-index:3;pointer-events:none;filter:drop-shadow(0 10px 16px rgba(0,0,0,0.65));">
            <svg viewBox="0 0 180 230" width="185" height="245">
                <!-- Gnarled Trunk Base with Crisp Cel-Shading -->
                <path d="M64,95 C62,145 52,190 26,216 L58,214 L74,200 L90,218 L118,215 L134,202 L156,216 C130,190 120,145 118,95 Z" fill="#5C2D0C" stroke="#291204" stroke-width="2.5" stroke-linejoin="round"/>
                <!-- Cel-Shaded Rim Light on Left Side of Trunk -->
                <path d="M67,98 C65,145 56,186 34,211 L48,211 C66,186 73,145 75,98 Z" fill="#92400E"/>
                <!-- Sharp Anime Bark Crevices -->
                <path d="M78,108 L75,142 M106,104 L110,155 M64,168 L54,195 M118,165 L128,194" stroke="#291204" stroke-width="2.5" stroke-linecap="round" fill="none"/>
                <!-- Deep Hollow Opening -->
                <path d="M91,142 C76,142 72,184 91,184 C110,184 106,142 91,142 Z" fill="#140700" stroke="#291204" stroke-width="3"/>
                <!-- Warm Glowing Acorn Stash Inside -->
                <path id="glow" d="M91,154 C81,154 79,181 91,181 C103,181 101,154 91,154 Z" fill="#F59E0B" opacity="0"/>
                <!-- Back Shadow Foliage Layer (Stylized Leaf Clusters, Not Circles) -->
                <path d="M22,102 C10,92 16,68 36,66 C42,46 68,42 82,54 C98,38 132,42 140,64 C162,66 170,92 154,106 C164,122 144,136 126,128 C108,138 74,138 56,128 C36,136 14,120 22,102 Z" fill="#064E3B" stroke="#022C22" stroke-width="2.5"/>
                <!-- Mid Emerald Foliage Layer -->
                <path d="M30,92 C20,82 28,60 46,60 C54,40 80,36 92,48 C108,34 136,40 142,60 C160,64 162,88 146,98 C130,112 52,112 30,92 Z" fill="#15803D"/>
                <!-- Top Sunlit Moonlight Rim Highlights (Anime Cel Highlight) -->
                <path d="M46,60 C54,40 80,36 92,48 C108,34 136,40 142,60 C125,52 104,54 92,62 C78,52 58,52 46,60 Z" fill="#34D399" opacity="0.85"/>
                <!-- Hanging Vine Leaves -->
                <path d="M38,118 L35,134 L41,130 Z M142,115 L145,132 L139,128 Z" fill="#16A34A"/>
            </svg>
        </div>

        <!-- Custom SVG Ground Acorn Pile & FX -->
        <div id="pile" style="position:absolute;right:156px;bottom:178px;width:165px;height:46px;pointer-events:none;z-index:4;"></div>
        <div id="fx" style="position:absolute;bottom:235px;left:45px;font-size:18px;opacity:0;pointer-events:none;z-index:12;transition:all 0.25s ease;">✨</div>

        <!-- Sleek Cel-Shaded Anime Forest Squirrel -->
        <div id="sq" style="position:absolute;bottom:178px;left:24px;width:74px;height:68px;cursor:pointer;z-index:10;-webkit-tap-highlight-color:transparent;transition:left 0.5s cubic-bezier(0.34,1.56,0.64,1),bottom 0.5s ease,transform 0.15s ease;">
            <svg id="sqsvg" viewBox="0 0 90 80" width="74" height="68" style="overflow:visible;filter:drop-shadow(0 5px 6px rgba(0,0,0,0.65));">
                <!-- Ground Contact Shadow -->
                <ellipse cx="48" cy="74" rx="20" ry="4" fill="#022C22" opacity="0.65"/>
                <!-- Dynamic Swept Anime Tail with Cel-Shaded Rim & Tip -->
                <path d="M32,60 C6,62 -2,28 18,12 C32,2 46,12 40,28 C48,22 52,38 36,58 Z" fill="#C2410C" stroke="#431407" stroke-width="2.2" stroke-linejoin="round"/>
                <!-- Tail Cel Highlight -->
                <path d="M18,12 C28,5 39,11 38,22 C31,15 22,16 14,26 C13,20 15,15 18,12 Z" fill="#FB923C"/>
                <!-- Tail Cream Tip -->
                <path d="M26,7 C34,3 43,9 41,18 C36,13 30,12 24,14 Z" fill="#FEF3C7"/>
                <!-- Sleek Anime Torso -->
                <path d="M36,42 C32,54 35,68 48,68 C60,68 62,54 57,42 Z" fill="#D97706" stroke="#431407" stroke-width="2.2"/>
                <!-- Cream Chest Fur -->
                <path d="M47,44 C45,54 47,65 54,65 C59,65 60,54 56,44 Z" fill="#FEF3C7"/>
                <!-- Sharp Anime Head & Cheek Tuft -->
                <path d="M40,26 C40,14 66,14 68,28 C70,38 58,44 46,42 C41,41 38,34 40,26 Z" fill="#D97706" stroke="#431407" stroke-width="2.2"/>
                <path d="M44,18 L39,4 L51,15 Z" fill="#B45309" stroke="#431407" stroke-width="2" stroke-linejoin="round"/>
                <path d="M55,17 L59,3 L64,17 Z" fill="#D97706" stroke="#431407" stroke-width="2" stroke-linejoin="round"/>
                <path d="M41,31 L35,34 L41,36 L37,39 L43,39" fill="#D97706" stroke="#431407" stroke-width="1.8" stroke-linejoin="round"/>
                <ellipse cx="58" cy="27" rx="4.2" ry="4.8" fill="#0F172A"/>
                <ellipse cx="58.5" cy="28" rx="2.8" ry="3.2" fill="#2563EB"/>
                <circle cx="59.8" cy="25.2" r="1.6" fill="#FFFFFF"/>
                <circle cx="57.2" cy="29.5" r="0.8" fill="#FFFFFF"/>
                <circle cx="68" cy="29" r="2" fill="#431407"/>
                <path d="M62,34 Q65,36 67,33" stroke="#431407" stroke-width="1.6" fill="none" stroke-linecap="round"/>
                <path d="M56,48 C63,46 67,50 62,54 L54,53" fill="#D97706" stroke="#431407" stroke-width="2" stroke-linecap="round"/>
                <g id="nut" style="display:none;">
                    <path d="M68,46 C62,46 61,54 63,59 C65,63 71,63 73,59 C75,54 74,46 68,46 Z" fill="#D97706" stroke="#431407" stroke-width="1.8"/>
                    <path d="M60,49 Q68,42 76,49 L74,51 Q68,47 62,51 Z" fill="#5C2D0C" stroke="#291204" stroke-width="1.6"/>
                </g>
                <ellipse cx="42" cy="70" rx="8" ry="3.5" fill="#92400E" stroke="#431407" stroke-width="2"/>
                <ellipse cx="55" cy="70" rx="8" ry="3.5" fill="#B45309" stroke="#431407" stroke-width="2"/>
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
        const cBox = document.getElementById('c-box');
        if (mem.core_facts && mem.core_facts.length) {{
            cBox.innerText = mem.core_facts.map(f => '• ' + f).join('\n');
        }} else {{
            cBox.innerText = 'No core facts saved yet.';
        }}

        function makeAcornSvg() {{
            return '<svg viewBox=\'0 0 22 26\' width=\'18\' height=\'22\' style=\'filter:drop-shadow(0 2px 3px rgba(0,0,0,0.6));\'><path d=\'M11,7 C5,7 4,15 6,20 C8,24 14,24 16,20 C18,15 17,7 11,7 Z\' fill=\'#D97706\' stroke=\'#431407\' stroke-width=\'1.8\'/><path d=\'M8,11 C7,14 7,17 9,19\' stroke=\'#FEF3C7\' stroke-width=\'1.6\' stroke-linecap=\'round\' fill=\'none\'/><path d=\'M3,10 Q11,3 19,10 L17,12 Q11,8 5,12 Z\' fill=\'#5C2D0C\' stroke=\'#291204\' stroke-width=\'1.6\'/><path d=\'M11,5 L12,2\' stroke=\'#291204\' stroke-width=\'2\' stroke-linecap=\'round\'/></svg>';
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
            const treeX = w - 175;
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
                cb.type = 'checkbox'; cb.style.accentColor = '#34D399';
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
            const treeX = w - 175;
            const curX = parseFloat(sq.style.left) || 24;
            const targetX = Math.floor(Math.random() * Math.max(60, w - 205)) + 12;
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
