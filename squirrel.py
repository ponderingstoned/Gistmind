import streamlit.components.v1 as components

def render_squirrel_habitat(feed_now: bool):
    flag = "true" if feed_now else "false"
    html_code = f"""
    <div id="meadow" style="position:relative;width:100%;height:132px;background:linear-gradient(180deg,#0F172A 0%,#162238 76%,#143628 76%,#0D261C 100%);border:1px solid #334155;border-radius:14px;overflow:hidden;user-select:none;-webkit-tap-highlight-color:transparent;font-family:sans-serif;margin-top:6px;">
        <div style="position:absolute;top:8px;left:10px;right:10px;display:flex;justify-content:space-between;align-items:center;pointer-events:none;z-index:10;">
            <span id="status-text" style="color:#E2E8F0;font-size:11.5px;font-weight:600;background:rgba(15,23,42,0.75);padding:3px 9px;border-radius:12px;">Tap the squirrel to forage!</span>
            <span style="color:#4ADE80;font-size:11.5px;font-weight:bold;background:rgba(15,23,42,0.85);padding:3px 9px;border-radius:12px;border:1px solid #1E293B;">Tree: <span id="tree-count">0</span>/10 | Ground: <span id="ground-count">0</span></span>
        </div>
        <div style="position:absolute;right:12px;bottom:18px;width:68px;height:96px;z-index:2;">
            <svg viewBox="0 0 80 110" width="68" height="96">
                <circle cx="40" cy="30" r="28" fill="#15803D"/>
                <circle cx="22" cy="36" r="18" fill="#166534"/>
                <circle cx="58" cy="36" r="18" fill="#166534"/>
                <path d="M28,50 L24,105 L56,105 L52,50 Z" fill="#78350F"/>
                <ellipse cx="40" cy="78" rx="10" ry="14" fill="#291204"/>
                <ellipse id="hollow-glow" cx="40" cy="82" rx="7" ry="9" fill="#D97706" opacity="0"/>
            </svg>
        </div>
        <div id="ground-pile" style="position:absolute;right:64px;bottom:14px;width:120px;height:26px;pointer-events:none;z-index:3;"></div>
        <div id="fx" style="position:absolute;bottom:38px;left:45px;font-size:15px;opacity:0;pointer-events:none;z-index:8;transition:all 0.25s ease;">💨</div>
        <div id="squirrel-wrap" onclick="handleSquirrelTap()" style="position:absolute;bottom:16px;left:36px;width:48px;height:44px;cursor:pointer;z-index:5;transition:left 0.45s cubic-bezier(0.34,1.56,0.64,1),transform 0.15s ease;">
            <svg id="squirrel-svg" viewBox="0 0 64 56" width="48" height="44" style="overflow:visible;">
                <path id="tail" d="M18,40 C2,38 0,14 16,10 C25,8 28,20 22,28 C28,24 30,36 20,42 Z" fill="#D97706" style="transform-origin:20px 40px;transition:transform 0.2s ease;"/>
                <ellipse cx="32" cy="36" rx="11" ry="13" fill="#B45309"/>
                <ellipse cx="35" cy="37" rx="6" ry="9" fill="#FDE68A"/>
                <circle cx="38" cy="21" r="9" fill="#B45309"/>
                <ellipse cx="34" cy="12" rx="3" ry="5" fill="#92400E"/>
                <circle cx="41" cy="19" r="1.8" fill="#0F172A"/>
                <circle cx="41.6" cy="18.4" r="0.6" fill="#FFFFFF"/>
                <circle cx="47" cy="21" r="1.5" fill="#451A03"/>
                <ellipse cx="42" cy="32" rx="5" ry="3" fill="#92400E"/>
                <g id="carried-nut" style="display:none;">
                    <ellipse cx="48" cy="32" rx="4" ry="5" fill="#D97706"/>
                    <path d="M44,29 Q48,26 52,29 Z" fill="#78350F"/>
                </g>
                <ellipse cx="28" cy="49" rx="5" ry="2.5" fill="#78350F"/>
                <ellipse cx="38" cy="49" rx="5" ry="2.5" fill="#78350F"/>
            </svg>
        </div>
    </div>
    <script>
        const feedNow = {flag};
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
            hollowGlow.setAttribute("opacity", (inTree / MAX_TREE) * 0.95);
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
            hopTimer = setInterval(() => {{
                sqSvg.style.transform = up ? "translateY(-6px) rotate(4deg)" : "translateY(0px) rotate(-3deg)";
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
            fx.style.transform = "translateY(-14px)";
            setTimeout(() => {{
                fx.style.opacity = "0";
                fx.style.transform = "translateY(0px)";
            }}, 320);
        }}
        function handleSquirrelTap() {{
            if (busy) return;
            busy = true;
            const meadowWidth = meadow.clientWidth || 320;
            const treeX = meadowWidth - 95;
            const currentX = parseFloat(sqWrap.style.left) || 36;
            const minX = 16;
            const maxX = Math.max(80, meadowWidth - 140);
            const targetX = Math.floor(Math.random() * (maxX - minX)) + minX;
            sqWrap.style.transform = targetX < currentX ? "scaleX(-1)" : "scaleX(1)";
            statusText.innerText = "Scampering to forage...";
            startHopping();
            sqWrap.style.left = targetX + "px";
            setTimeout(() => {{
                stopHopping();
                statusText.innerText = "Digging in the grass... 💨";
                sqSvg.style.transform = "translateY(5px) rotate(32deg)";
                popFx(targetX + 12, "💨");
                setTimeout(() => {{
                    sqSvg.style.transform = "translateY(0px) rotate(0deg)";
                    carriedNut.style.display = "block";
                    popFx(targetX + 12, "✨🌰");
                    statusText.innerText = "Found an acorn! Running to tree...";
                    sqWrap.style.transform = "scaleX(1)";
                    startHopping();
                    sqWrap.style.left = treeX + "px";
                    setTimeout(() => {{
                        stopHopping();
                        carriedNut.style.display = "none";
                        totalNuts += 1;
                        localStorage.setItem("gistmind_tree_nuts", totalNuts);
                        renderStash();
                        popFx(treeX + 20, totalNuts > MAX_TREE ? "🌰⬇️" : "✨");
                        statusText.innerText = totalNuts > MAX_TREE ? "Tree full! Piling extras outside!" : "Stashed in the hollow tree!";
                        busy = false;
                    }}, 480);
                }}, 340);
            }}, 460);
        }}
        function feastAndClear() {{
            busy = true;
            const meadowWidth = meadow.clientWidth || 320;
            const treeX = meadowWidth - 95;
            sqWrap.style.transform = "scaleX(1)";
            startHopping();
            sqWrap.style.left = treeX + "px";
            statusText.innerText = "Task crushed! Feast time! 😋";
            setTimeout(() => {{
                stopHopping();
                if (totalNuts <= 0) {{
                    popFx(treeX + 12, "🎉💖");
                    statusText.innerText = "Victory dance! Tap to forage more!";
                    busy = false;
                    return;
                }}
                const eatLoop = setInterval(() => {{
                    if (totalNuts > 0) {{
                        const bite = totalNuts > 12 ? Math.ceil(totalNuts / 6) : 1;
                        totalNuts = Math.max(0, totalNuts - bite);
                        localStorage.setItem("gistmind_tree_nuts", totalNuts);
                        renderStash();
                        sqSvg.style.transform = "translateY(-5px) scale(1.15)";
                        popFx(treeX + 10, "💖");
                        setTimeout(() => {{ sqSvg.style.transform = "translateY(0px) scale(1)"; }}, 110);
                    }} else {{
                        clearInterval(eatLoop);
                        statusText.innerText = "All nuts eaten & lawn cleared! 💪";
                        busy = false;
                    }}
                }}, 200);
            }}, 460);
        }}        renderStash();
        if (feedNow) {{
            feastAndClear();
        }}
    </script>
    """
    components.html(html_code, height=144)

