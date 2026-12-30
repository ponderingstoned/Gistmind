import json
import streamlit.components.v1 as components

def render_squirrel_habitat(memory: dict, last_reply: str):
    mem_str = json.dumps(memory).replace('"', '&quot;')
    rep_str = (last_reply or "Tap the mic or type below to brain-dump!").replace('"', '&quot;').replace('\n', '<br>')
    components.html(f"""
    <div id="box" style="width:100vw;height:100vh;background:linear-gradient(180deg,#09111E 0%,#102238 48%,#132A20 68%,#0B2218 100%);position:fixed;inset:0;overflow:hidden;font-family:sans-serif;user-select:none;">
        <!-- Top HUD -->
        <div style="position:relative;z-index:20;padding:12px 14px 0 14px;display:flex;justify-content:space-between;align-items:center;">
            <span id="lbl" style="color:#F8FAFC;font-size:11.5px;font-weight:600;background:rgba(15,23,42,0.75);padding:4px 10px;border-radius:12px;">🐿️ Tap squirrel to forage!</span>
            <span id="cnt" style="color:#4ADE80;font-size:11.5px;font-weight:bold;background:rgba(15,23,42,0.85);padding:4px 10px;border-radius:12px;">Tree: 0/10 | Ground: 0</span>
        </div>

        <!-- Floating Translucent Brain Vault -->
        <div style="position:relative;z-index:20;margin:8px 12px;background:rgba(15,23,42,0.58);backdrop-filter:blur(6px);border:1px solid rgba(255,255,255,0.14);border-radius:14px;padding:9px 12px;color:#F8FAFC;">
            <div style="font-size:10.5px;color:#94A3B8;font-weight:700;">🎯 CURRENT FOCUS</div>
            <div id="f-box" style="font-size:12.5px;background:rgba(30,41,59,0.68);padding:5px 9px;border-radius:8px;margin:3px 0 6px 0;"></div>
            <div style="font-size:10.5px;color:#94A3B8;font-weight:700;">✅ ACTION ITEMS (Tap to feed squirrel)</div>
            <div id="t-box" style="margin:3px 0 6px 0;font-size:12.5px;"></div>
            <div style="font-size:10.5px;color:#94A3B8;font-weight:700;">🧱 CORE FACTS</div>
            <div id="c-box" style="margin-top:2px;font-size:12px;color:#CBD5E1;"></div>
        </div>

        <!-- Floating AI Reply -->
        <div style="position:relative;z-index:20;margin:0 12px;background:rgba(30,41,59,0.62);backdrop-filter:blur(4px);border:1px solid rgba(74,222,128,0.25);border-radius:12px;padding:7px 11px;font-size:12px;color:#E2E8F0;max-height:72px;overflow-y:auto;">{rep_str}</div>

        <!-- Full-Width Grass Meadow -->
        <div style="position:absolute;bottom:0;left:0;right:0;height:270px;background:linear-gradient(180deg,#15803D 0%,#0B2218 100%);border-top:2px solid #22C55E66;z-index:2;pointer-events:none;"></div>

        <!-- Big Hollow Oak Tree (Positioned cleanly above the mic!) -->
        <div style="position:absolute;right:6px;bottom:182px;width:130px;height:185px;z-index:3;pointer-events:none;">
            <svg viewBox="0 0 80 110" width="130" height="185">
                <circle cx="40" cy="30" r="28" fill="#15803D"/>
                <circle cx="22" cy="36" r="18" fill="#166534"/>
                <circle cx="58" cy="36" r="18" fill="#166534"/>
                <path d="M28,50 L24,105 L56,105 L52,50 Z" fill="#78350F"/>
                <ellipse cx="40" cy="78" rx="10" ry="14" fill="#291204"/>
                <ellipse id="glow" cx="40" cy="82" rx="7" ry="9" fill="#F59E0B" opacity="0"/>
            </svg>
        </div>

        <!-- Ground Pile & FX -->
        <div id="pile" style="position:absolute;right:124px;bottom:184px;width:160px;height:40px;pointer-events:none;z-index:4;"></div>
        <div id="fx" style="position:absolute;bottom:235px;left:45px;font-size:18px;opacity:0;pointer-events:none;z-index:12;transition:all 0.25s ease;">💨</div>

        <!-- Free-Roaming Squirrel (Wide-open space above mic!) -->
        <div id="sq" style="position:absolute;bottom:185px;left:24px;width:62px;height:54px;cursor:pointer;z-index:10;-webkit-tap-highlight-color:transparent;transition:left 0.5s cubic-bezier(0.34,1.56,0.64,1),bottom 0.5s ease,transform 0.15s ease;">
            <svg id="sqsvg" viewBox="0 0 64 56" width="62" height="54" style="overflow:visible;filter:drop-shadow(0 4px 6px rgba(0,0,0,0.6));">
                <path d="M18,40 C2,38 0,14 16,10 C25,8 28,20 22,28 C28,24 30,36 20,42 Z" fill="#D97706"/>
                <ellipse cx="32" cy="36" rx="11" ry="13" fill="#B45309"/>
                <ellipse cx="35" cy="37" rx="6" ry="9" fill="#FDE68A"/>
                <circle cx="38" cy="21" r="9" fill="#B45309"/>
                <ellipse cx="34" cy="12" rx="3" ry="5" fill="#92400E"/>
                <circle cx="41" cy="19" r="1.8" fill="#0F172A"/>
                <circle cx="41.6" cy="18.4" r="0.6" fill="#FFFFFF"/>
                <circle cx="47" cy="21" r="1.5" fill="#451A03"/>
                <ellipse cx="42" cy="32" rx="5" ry="3" fill="#92400E"/>
                <g id="nut" style="display:none;"><ellipse cx="48" cy="32" rx="4" ry="5" fill="#D97706"/><path d="M44,29 Q48,26 52,29 Z" fill="#78350F"/></g>
                <ellipse cx="28" cy="49" rx="5" ry="2.5" fill="#78350F"/>
                <ellipse cx="38" cy="49" rx="5" ry="2.5" fill="#78350F"/>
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

        function draw() {{
            const t = Math.min(nuts, MAX_TREE);
            const g = Math.max(0, nuts - MAX_TREE);
            cnt.innerText = 'Tree: ' + t + '/10 | Ground: ' + g;
            glow.setAttribute('opacity', (t / MAX_TREE) * 0.95);
            pile.innerHTML = '';
            for (let i = 0; i < Math.min(g, 18); i++) {{
                const s = document.createElement('span');
                s.innerText = '🌰';
                s.style.cssText = 'position:absolute;font-size:15px;right:' + ((i%6)*17 + Math.floor(i/6)*6) + 'px;bottom:' + (Math.floor(i/6)*9) + 'px;';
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
            const treeX = w - 145;
            sq.style.transform = 'scaleX(1)'; sq.style.bottom = '185px'; sq.style.left = treeX + 'px';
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
            const treeX = w - 145;
            const curX = parseFloat(sq.style.left) || 24;
            const targetX = Math.floor(Math.random() * Math.max(60, w - 175)) + 12;
            const targetY = Math.floor(Math.random() * 48) + 182;
            sq.style.transform = targetX < curX ? 'scaleX(-1)' : 'scaleX(1)';
            lbl.innerText = 'Scampering...'; sq.style.left = targetX + 'px'; sq.style.bottom = targetY + 'px';
            setTimeout(() => {{
                lbl.innerText = 'Digging... 💨'; sqsvg.style.transform = 'translateY(5px) rotate(32deg)'; pop(targetX + 12, '💨');
                setTimeout(() => {{
                    sqsvg.style.transform = 'none'; nut.style.display = 'block'; pop(targetX + 12, '✨🌰');
                    lbl.innerText = 'Running to tree!'; sq.style.transform = 'scaleX(1)'; sq.style.left = treeX + 'px'; sq.style.bottom = '185px';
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
