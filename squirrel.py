import streamlit.components.v1 as components

def render_squirrel_habitat(feed_now: bool):
    flag = "true" if feed_now else "false"
    js_code = f"""
    <script>
    (function() {{
        const doc = window.parent.document;
        const feedNow = {flag};
        const MAX_TREE = 10;
        const MAX_GROUND_VISUAL = 18;
        const oldRoot = doc.getElementById("gistmind-bg-habitat");
        if (oldRoot) oldRoot.remove();
        const root = doc.createElement("div");
        root.id = "gistmind-bg-habitat";
        root.style.cssText = "position:fixed;inset:0;width:100vw;height:100vh;pointer-events:none;z-index:1;overflow:hidden;font-family:sans-serif;user-select:none;";
        root.innerHTML = `
            <div style="position:absolute;bottom:0;left:0;right:0;height:28px;background:linear-gradient(180deg,#15803D 0%,#0D261C 100%);border-top:2px solid #22C55E33;"></div>
            <div id="gm-status" style="position:fixed;top:54px;right:14px;color:#E2E8F0;font-size:11px;font-weight:600;background:rgba(15,23,42,0.82);border:1px solid #334155;padding:4px 10px;border-radius:14px;backdrop-filter:blur(4px);">🐿️ Tap squirrel | 🌰 <span id="gm-tree-cnt">0</span>/10 (<span id="gm-gnd-cnt">0</span> ground)</div>
            <div id="gm-tree" style="position:absolute;right:8px;bottom:22px;width:82px;height:118px;opacity:0.92;">
                <svg viewBox="0 0 80 110" width="82" height="118">
                    <circle cx="40" cy="30" r="28" fill="#15803D"/>
                    <circle cx="22" cy="36" r="18" fill="#166534"/>
                    <circle cx="58" cy="36" r="18" fill="#166534"/>
                    <path d="M28,50 L24,105 L56,105 L52,50 Z" fill="#78350F"/>
                    <ellipse cx="40" cy="78" rx="10" ry="14" fill="#291204"/>
                    <ellipse id="gm-hollow-glow" cx="40" cy="82" rx="7" ry="9" fill="#F59E0B" opacity="0"/>
                </svg>
            </div>
            <div id="gm-ground-pile" style="position:absolute;right:82px;bottom:20px;width:150px;height:30px;"></div>
            <div id="gm-fx" style="position:absolute;bottom:48px;left:45px;font-size:16px;opacity:0;transition:all 0.25s ease;">💨</div>
            <div id="gm-sq-wrap" style="position:absolute;bottom:20px;left:28px;width:54px;height:48px;pointer-events:auto;cursor:pointer;-webkit-tap-highlight-color:transparent;transition:left 0.55s cubic-bezier(0.34,1.56,0.64,1),transform 0.15s ease;z-index:9999;">
                <svg id="gm-sq-svg" viewBox="0 0 64 56" width="54" height="48" style="overflow:visible;filter:drop-shadow(0 3px 4px rgba(0,0,0,0.5));">
                    <path id="gm-tail" d="M18,40 C2,38 0,14 16,10 C25,8 28,20 22,28 C28,24 30,36 20,42 Z" fill="#D97706" style="transform-origin:20px 40px;transition:transform 0.2s ease;"/>
                    <ellipse cx="32" cy="36" rx="11" ry="13" fill="#B45309"/>
                    <ellipse cx="35" cy="37" rx="6" ry="9" fill="#FDE68A"/>
                    <circle cx="38" cy="21" r="9" fill="#B45309"/>
                    <ellipse cx="34" cy="12" rx="3" ry="5" fill="#92400E"/>
                    <circle cx="41" cy="19" r="1.8" fill="#0F172A"/>
                    <circle cx="41.6" cy="18.4" r="0.6" fill="#FFFFFF"/>
                    <circle cx="47" cy="21" r="1.5" fill="#451A03"/>
                    <ellipse cx="42" cy="32" rx="5" ry="3" fill="#92400E"/>
                    <g id="gm-nut" style="display:none;">
                        <ellipse cx="48" cy="32" rx="4" ry="5" fill="#D97706"/>
                        <path d="M44,29 Q48,26 52,29 Z" fill="#78350F"/>
                    </g>
                    <ellipse cx="28" cy="49" rx="5" ry="2.5" fill="#78350F"/>
                    <ellipse cx="38" cy="49" rx="5" ry="2.5" fill="#78350F"/>
                </svg>
            </div>
        `;
        doc.body.appendChild(root);
        let totalNuts = parseInt(window.parent.localStorage.getItem("gistmind_tree_nuts") || "0");
        let busy = false;
        let hopTimer = null;
        const sqWrap = doc.getElementById("gm-sq-wrap");
        const sqSvg = doc.getElementById("gm-sq-svg");
        const tail = doc.getElementById("gm-tail");
        const carriedNut = doc.getElementById("gm-nut");
        const fx = doc.getElementById("gm-fx");
        const statusEl = doc.getElementById("gm-status");
        const hollowGlow = doc.getElementById("gm-hollow-glow");
        const groundPile = doc.getElementById("gm-ground-pile");
        function updateLabel(text) {{
            const inTree = Math.min(totalNuts, MAX_TREE);
            const onGround = Math.max(0, totalNuts - MAX_TREE);
            statusEl.innerHTML = `${{text}} | 🌰 ${{inTree}}/10 (${{onGround}} ground)`;
        }}
        function renderStash() {{
            const inTree = Math.min(totalNuts, MAX_TREE);
            const onGround = Math.max(0, totalNuts - MAX_TREE);
            hollowGlow.setAttribute("opacity", (inTree / MAX_TREE) * 0.95);
            groundPile.innerHTML = "";
            const visualCount = Math.min(onGround, MAX_GROUND_VISUAL);
            for (let i = 0; i < visualCount; i++) {{
                const nut = doc.createElement("span");
                nut.innerText = "🌰";
                nut.style.position = "absolute";
                nut.style.fontSize = "14px";
                const col = i % 6;
                const row = Math.floor(i / 6);
                nut.style.right = (col * 16 + (row * 6)) + "px";
                nut.style.bottom = (row * 8) + "px";
                groundPile.appendChild(nut);
            }}
        }}
        function startHopping() {{
            let up = true;
            hopTimer = setInterval(() => {{
                sqSvg.style.transform = up ? "translateY(-7px) rotate(5deg)" : "translateY(0px) rotate(-3deg)";
                up = !up;
            }}, 110);
        }}
        function stopHopping() {{
            clearInterval(hopTimer);
            sqSvg.style.transform = "translateY(0px) rotate(0deg)";
        }}
        function popFx(x, emoji) {{
            fx.style.left = x + "px";
            fx.innerText = emoji;
            fx.style.opacity = "1";
            fx.style.transform = "translateY(-16px)";
            setTimeout(() => {{
                fx.style.opacity = "0";
                fx.style.transform = "translateY(0px)";
            }}, 320);
        }}
        setInterval(() => {{
            if (!busy && doc.body.contains(root)) {{
                tail.style.transform = "rotate(-10deg)";
                setTimeout(() => {{ tail.style.transform = "rotate(5deg)"; }}, 400);
            }}
        }}, 1600);
        sqWrap.onclick = function() {{
            if (busy) return;
            busy = true;
            const screenW = window.parent.innerWidth || 360;
            const treeX = screenW - 110;
            const currentX = parseFloat(sqWrap.style.left) || 28;
            const targetX = Math.floor(Math.random() * Math.max(80, screenW - 150)) + 16;
            sqWrap.style.transform = targetX < currentX ? "scaleX(-1)" : "scaleX(1)";
            updateLabel("Scampering...");
            startHopping();
            sqWrap.style.left = targetX + "px";
            setTimeout(() => {{
                stopHopping();
                updateLabel("Digging... 💨");
                sqSvg.style.transform = "translateY(5px) rotate(32deg)";
                popFx(targetX + 14, "💨");
                setTimeout(() => {{
                    sqSvg.style.transform = "translateY(0px) rotate(0deg)";
                    carriedNut.style.display = "block";
                    popFx(targetX + 14, "✨🌰");
                    updateLabel("Got one!");
                    sqWrap.style.transform = "scaleX(1)";
                    startHopping();
                    sqWrap.style.left = treeX + "px";
                    setTimeout(() => {{
                        stopHopping();
                        carriedNut.style.display = "none";
                        totalNuts += 1;
                        window.parent.localStorage.setItem("gistmind_tree_nuts", totalNuts);
                        renderStash();
                        popFx(treeX + 20, totalNuts > MAX_TREE ? "🌰⬇️" : "✨");
                        updateLabel(totalNuts > MAX_TREE ? "Tree full! Piling outside" : "Stashed!");
                        busy = false;
                    }}, 550);
                }}, 340);
            }}, 550);
        }};
        function feastAndClear() {{
            busy = true;
            const screenW = window.parent.innerWidth || 360;
            const treeX = screenW - 110;
            sqWrap.style.transform = "scaleX(1)";
            startHopping();
            sqWrap.style.left = treeX + "px";
            updateLabel("Task crushed! Feast time 😋");
            setTimeout(() => {{
                stopHopping();
                if (totalNuts <= 0) {{
                    popFx(treeX + 14, "🎉💖");
                    updateLabel("Victory dance!");
                    busy = false;
                    return;
                }}
                const eatLoop = setInterval(() => {{
                    if (totalNuts > 0) {{
                        const bite = totalNuts > 12 ? Math.ceil(totalNuts / 6) : 1;
                        totalNuts = Math.max(0, totalNuts - bite);
                        window.parent.localStorage.setItem("gistmind_tree_nuts", totalNuts);
                        renderStash();
                        sqSvg.style.transform = "translateY(-6px) scale(1.18)";
                        popFx(treeX + 12, "💖");
                        setTimeout(() => {{ sqSvg.style.transform = "translateY(0px) scale(1)"; }}, 110);
                    }} else {{
                        clearInterval(eatLoop);
                        updateLabel("All nuts eaten! 💪");
                        busy = false;
                    }}
                }}, 200);
            }}, 550);
        }}
        renderStash();
        updateLabel("🐿️ Tap squirrel");
        if (feedNow) {{
            feastAndClear();
        }}
    }})();
    </script>
    """
    components.html(js_code, height=0, width=0)
