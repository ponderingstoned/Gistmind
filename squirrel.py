import streamlit.components.v1 as components

def render_squirrel_habitat(feed_now: bool):
    flag = "true" if feed_now else "false"
    # Using dynamic script element creation avoids any closing script tag issues!
    components.html(f"""
    <div id="box" style="width:100%;height:190px;background:linear-gradient(180deg,#09111E 0%,#132A20 78%,#0B2218 100%);border-radius:16px;border:1px solid #22C55E44;position:relative;overflow:hidden;font-family:sans-serif;user-select:none;">
        <div id="hud" style="position:absolute;top:10px;left:12px;right:12px;display:flex;justify-content:space-between;z-index:10;pointer-events:none;">
            <span id="lbl" style="color:#F8FAFC;font-size:12px;font-weight:600;background:rgba(15,23,42,0.8);padding:4px 10px;border-radius:12px;">🐿️ Tap squirrel to forage!</span>
            <span id="cnt" style="color:#4ADE80;font-size:12px;font-weight:bold;background:rgba(15,23,42,0.85);padding:4px 10px;border-radius:12px;">Tree: 0/10 | Ground: 0</span>
        </div>
        <div style="position:absolute;bottom:0;left:0;right:0;height:36px;background:linear-gradient(180deg,#15803D 0%,#0B2218 100%);border-top:2px solid #22C55E66;"></div>
        <div style="position:absolute;right:8px;bottom:26px;width:110px;height:155px;z-index:2;pointer-events:none;">
            <svg viewBox="0 0 80 110" width="110" height="155">
                <circle cx="40" cy="30" r="28" fill="#15803D"/>
                <circle cx="22" cy="36" r="18" fill="#166534"/>
                <circle cx="58" cy="36" r="18" fill="#166534"/>
                <path d="M28,50 L24,105 L56,105 L52,50 Z" fill="#78350F"/>
                <ellipse cx="40" cy="78" rx="10" ry="14" fill="#291204"/>
                <ellipse id="glow" cx="40" cy="82" rx="7" ry="9" fill="#F59E0B" opacity="0"/>
            </svg>
        </div>
        <div id="pile" style="position:absolute;right:112px;bottom:28px;width:140px;height:36px;pointer-events:none;z-index:3;"></div>
        <div id="fx" style="position:absolute;bottom:68px;left:45px;font-size:18px;opacity:0;pointer-events:none;z-index:9;transition:all 0.25s ease;">💨</div>
        <div id="sq" style="position:absolute;bottom:26px;left:24px;width:58px;height:52px;cursor:pointer;z-index:8;-webkit-tap-highlight-color:transparent;transition:left 0.5s cubic-bezier(0.34,1.56,0.64,1),transform 0.15s ease;">
            <svg id="sqsvg" viewBox="0 0 64 56" width="58" height="52" style="overflow:visible;filter:drop-shadow(0 3px 5px rgba(0,0,0,0.6));">
                <path id="tail" d="M18,40 C2,38 0,14 16,10 C25,8 28,20 22,28 C28,24 30,36 20,42 Z" fill="#D97706" style="transform-origin:20px 40px;transition:transform 0.2s ease;"/>
                <ellipse cx="32" cy="36" rx="11" ry="13" fill="#B45309"/>
                <ellipse cx="35" cy="37" rx="6" ry="9" fill="#FDE68A"/>
                <circle cx="38" cy="21" r="9" fill="#B45309"/>
                <ellipse cx="34" cy="12" rx="3" ry="5" fill="#92400E"/>
                <circle cx="41" cy="19" r="1.8" fill="#0F172A"/>
                <circle cx="41.6" cy="18.4" r="0.6" fill="#FFFFFF"/>
                <circle cx="47" cy="21" r="1.5" fill="#451A03"/>
                <ellipse cx="42" cy="32" rx="5" ry="3" fill="#92400E"/>
                <g id="nut" style="display:none;">
                    <ellipse cx="48" cy="32" rx="4" ry="5" fill="#D97706"/>
                    <path d="M44,29 Q48,26 52,29 Z" fill="#78350F"/>
                </g>
                <ellipse cx="28" cy="49" rx="5" ry="2.5" fill="#78350F"/>
                <ellipse cx="38" cy="49" rx="5" ry="2.5" fill="#78350F"/>
            </svg>
        </div>
    </div>
    <img src="x" onerror="
        const feedNow = {flag};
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

        function draw() {{
            const t = Math.min(nuts, MAX_TREE);
            const g = Math.max(0, nuts - MAX_TREE);
            cnt.innerText = 'Tree: ' + t + '/10 | Ground: ' + g;
            glow.setAttribute('opacity', (t / MAX_TREE) * 0.95);
            pile.innerHTML = '';
            for (let i = 0; i < Math.min(g, 18); i++) {{
                const s = document.createElement('span');
                s.innerText = '🌰';
                s.style.cssText = 'position:absolute;font-size:14px;right:' + ((i%6)*16 + Math.floor(i/6)*6) + 'px;bottom:' + (Math.floor(i/6)*8) + 'px;';
                pile.appendChild(s);
            }}
        }}
        function pop(x, e) {{
            fx.style.left = x + 'px'; fx.innerText = e; fx.style.opacity = '1';
            setTimeout(() => fx.style.opacity = '0', 300);
        }}
        sq.onclick = () => {{
            if (busy) return; busy = true;
            const w = box.clientWidth || 320;
            const treeX = w - 125;
            const curX = parseFloat(sq.style.left) || 24;
            const targetX = Math.floor(Math.random() * Math.max(60, w - 160)) + 12;
            sq.style.transform = targetX < curX ? 'scaleX(-1)' : 'scaleX(1)';
            lbl.innerText = 'Scampering...';
            sq.style.left = targetX + 'px';
            setTimeout(() => {{
                lbl.innerText = 'Digging... 💨';
                sqsvg.style.transform = 'translateY(5px) rotate(32deg)';
                pop(targetX + 12, '💨');
                setTimeout(() => {{
                    sqsvg.style.transform = 'none';
                    nut.style.display = 'block';
                    pop(targetX + 12, '✨🌰');
                    lbl.innerText = 'Running to tree!';
                    sq.style.transform = 'scaleX(1)';
                    sq.style.left = treeX + 'px';
                    setTimeout(() => {{
                        nut.style.display = 'none';
                        nuts++; localStorage.setItem('gm_nuts', nuts);
                        draw();
                        pop(treeX + 20, nuts > MAX_TREE ? '🌰⬇️' : '✨');
                        lbl.innerText = nuts > MAX_TREE ? 'Tree full! Piling outside!' : 'Stashed in tree!';
                        busy = false;
                    }}, 500);
                }}, 320);
            }}, 500);
        }};
        draw();
        if (feedNow) {{
            busy = true;
            const w = box.clientWidth || 320;
            const treeX = w - 125;
            sq.style.transform = 'scaleX(1)';
            sq.style.left = treeX + 'px';
            lbl.innerText = 'Task done! Feast time 😋';
            setTimeout(() => {{
                if (nuts <= 0) {{ pop(treeX + 12, '🎉💖'); lbl.innerText = 'Victory dance!'; busy = false; return; }}
                const iv = setInterval(() => {{
                    if (nuts > 0) {{
                        nuts = Math.max(0, nuts - (nuts > 12 ? Math.ceil(nuts/6) : 1));
                        localStorage.setItem('gm_nuts', nuts); draw();
                        pop(treeX + 10, '💖');
                    }} else {{ clearInterval(iv); lbl.innerText = 'All nuts eaten! 💪'; busy = false; }}
                }}, 200);
            }}, 500);
        }}
    " style="display:none;"/>
    """, height=200)
