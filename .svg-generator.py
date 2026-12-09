import random, html
random.seed(7)
OUT = "/Users/danielpenahartwig/Developer/daniph04/assets/"
FONT = 'ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace'
CW = 10.9  # approx char width at 18px

def esc(s): return html.escape(s, quote=False)

# ---------- matrix background columns ----------
def matrix(w, h, n=26, op=0.16):
    chars = "アカサタナハマヤラワ0123456789ABCDEF<>/{}=+*$#"
    out = []
    for i in range(n):
        x = int(i * w / n + random.uniform(0, 18))
        count = random.randint(10, 22)
        dur = random.uniform(7, 16)
        start = random.uniform(-h, 0)
        spans = "".join(f'<tspan x="{x}" dy="20">{esc(random.choice(chars))}</tspan>' for _ in range(count))
        out.append(
            f'<g opacity="{op:.2f}"><text font-family=\'{FONT}\' font-size="15" fill="#00ff9c">{spans}'
            f'<animateTransform attributeName="transform" type="translate" from="0 {start:.0f}" to="0 {h+40:.0f}" dur="{dur:.1f}s" repeatCount="indefinite"/></text></g>')
    return "\n".join(out)

# ---------- terminal ----------
W, H = 1280, 640
lines = []  # (kind, x, y, text_or_markup, delay, typed_len)
t = 0.3
y = 84
def typed(x, y, prompt, cmd, delay, speed=0.06):
    p = f'<tspan fill="#00ff9c">daniel@carroll</tspan><tspan fill="#94a3b8">:</tspan><tspan fill="#22d3ee">~</tspan><tspan fill="#94a3b8">$ </tspan>'
    plen = len("daniel@carroll:~$ ")
    full = plen + len(cmd)
    dur = max(0.2, len(cmd) * speed)
    wpx = full * CW + 4
    cid = f"c{int(delay*100)}_{int(y)}"
    return (f'<clipPath id="{cid}"><rect x="{x-2}" y="{y-20}" height="28" width="{plen*CW:.0f}">'
            f'<animate attributeName="width" from="{plen*CW:.0f}" to="{wpx:.0f}" begin="{delay:.2f}s" dur="{dur:.2f}s" fill="freeze" calcMode="discrete" values="' +
            ";".join(f"{(plen+k)*CW:.0f}" for k in range(len(cmd)+1)) + f'"/></rect></clipPath>'
            f'<g opacity="0"><animate attributeName="opacity" to="1" begin="{max(0,delay-0.35):.2f}s" dur="0.01s" fill="freeze"/>'
            f'<text x="{x}" y="{y}" clip-path="url(#{cid})" font-family=\'{FONT}\' font-size="18">{p}<tspan fill="#ffffff">{esc(cmd)}</tspan></text></g>'), delay + dur + 0.25

def show(x, y, markup, delay, size=18, extra=""):
    return (f'<g opacity="0"><animate attributeName="opacity" to="1" begin="{delay:.2f}s" dur="0.25s" fill="freeze"/>'
            f'<text x="{x}" y="{y}" xml:space="preserve" font-family=\'{FONT}\' font-size="{size}" {extra}>{markup}</text></g>')

body = []
s, t = typed(40, y, "", "./boot --user daniph04", 0.6); body.append(s)
y += 30
for msg in ["mounted /projects", "loaded backtester (fidelity ≤ 0.4%)", "connected to github.com/daniph04"]:
    body.append(show(40, y, f'<tspan fill="#94a3b8">[ </tspan><tspan fill="#00ff9c">OK</tspan><tspan fill="#94a3b8"> ]</tspan><tspan fill="#d1fae5"> {esc(msg)}</tspan>', t)); t += 0.28; y += 28
y += 22
s, t = typed(40, y, "", "neofetch", t + 0.2); body.append(s)
y += 40
ascii = ['████████      ████████      ██      ██', '██      ██    ██      ██    ██      ██', '██      ██    ████████      ██████████', '██      ██    ██            ██      ██', '████████      ██            ██      ██']
ay = y + 6
pix = ["####   ####   #   #",
       "#   #  #   #  #   #",
       "#   #  ####   #####",
       "#   #  #      #   #",
       "####   #      #   #"]
P = 16
for r, row in enumerate(pix):
    for c, ch in enumerate(row):
        if ch == "#":
            d = t + 0.02 * (r + c)
            body.append(f'<rect x="{44 + c*P}" y="{ay + r*P}" width="{P-2}" height="{P-2}" rx="2" fill="#00ff9c" opacity="0"><animate attributeName="opacity" to="1" begin="{d:.2f}s" dur="0.2s" fill="freeze"/></rect>')
body.append(f'<rect x="40" y="{ay-4}" width="{len(pix[0])*P+6}" height="{len(pix)*P+6}" fill="#00ff9c" opacity="0" filter="url(#glow)"><animate attributeName="opacity" values="0;0.07;0.03" begin="{t+0.6:.2f}s" dur="2s" fill="freeze"/></rect>')
info = [
  ("", '<tspan fill="#00ff9c" font-weight="700">daniel</tspan><tspan fill="#ffffff">@</tspan><tspan fill="#00ff9c" font-weight="700">carroll</tspan>'),
  ("", '<tspan fill="#3f6b57">-------------------------</tspan>'),
  ("OS", "Human v21 · Madrid build, Wisconsin runtime"),
  ("Host", "Carroll University · IT + AI ’27"),
  ("Kernel", "Python · TypeScript · SQL"),
  ("Stack", "Next.js · React · Supabase · Vercel"),
  ("Focus", "product · applied AI · quant trading"),
  ("Rank", "IMC Prosperity 4 · #750/18,803 (top 4%) · #9 Spain"),
  ("OSS", "prosperity-fidelity · 3 PRs to prosperity4btest"),
  ("Langs", "es · en · de (B2)"),
]
iy = y
for i, (k, v) in enumerate(info):
    mk = v if not k else f'<tspan fill="#00ff9c" font-weight="700">{k}</tspan><tspan fill="#94a3b8">: </tspan><tspan fill="#d1fae5">{esc(v)}</tspan>'
    body.append(show(390, iy + i * 27, mk, t + 0.35 + 0.09 * i, size=17))
iy += len(info) * 27 + 6
cols = ["#ff5f57", "#febc2e", "#28c840", "#22d3ee", "#818cf8", "#e879f9", "#00ff9c", "#ffffff"]
blocks = "".join(f'<rect x="{390 + j*34}" y="{iy-14}" width="30" height="18" rx="2" fill="{c}"/>' for j, c in enumerate(cols))
body.append(f'<g opacity="0"><animate attributeName="opacity" to="1" begin="{t+0.35+0.09*len(info):.2f}s" dur="0.3s" fill="freeze"/>{blocks}</g>')
t = t + 0.5 + 0.09 * len(info)
py = iy + 46
body.append(show(40, py, '<tspan fill="#00ff9c">daniel@carroll</tspan><tspan fill="#94a3b8">:</tspan><tspan fill="#22d3ee">~</tspan><tspan fill="#94a3b8">$ </tspan><tspan fill="#94a3b8">open </tspan><tspan fill="#00ff9c" text-decoration="underline">daniph04.github.io</tspan>', t))
cur_x = 40 + len("daniel@carroll:~$ open daniph04.github.io ") * CW
body.append(f'<rect x="{cur_x:.0f}" y="{py-16}" width="10" height="20" fill="#00ff9c" opacity="0"><animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;0.01;0.5;0.51;1" dur="1s" begin="{t:.2f}s" repeatCount="indefinite"/></rect>')
H = int(py + 40)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Terminal: daniel@carroll runs neofetch. Daniel Peña Hartwig, IT + AI at Carroll University ’27; Python, TypeScript, SQL; Next.js, React, Supabase, Vercel; product, applied AI and quant trading; IMC Prosperity 4 rank 750 of 18,803 (top 4%) and 9th in Spain; open source: prosperity-fidelity and 3 PRs to prosperity4btest.">
<defs>
  <filter id="glow" x="-10%" y="-30%" width="120%" height="160%"><feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <radialGradient id="vg" cx="50%" cy="45%" r="75%"><stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.85"/></radialGradient>
  <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity="0.28"/></pattern>
  <clipPath id="win"><rect width="{W}" height="{H}" rx="14"/></clipPath>
</defs>
<g clip-path="url(#win)">
<rect width="{W}" height="{H}" fill="#020403"/>
{matrix(W, H)}
<rect width="{W}" height="{H}" fill="url(#vg)"/>
<rect x="0" y="0" width="{W}" height="40" fill="#07110c"/>
<circle cx="24" cy="20" r="6.5" fill="#ff5f57"/><circle cx="46" cy="20" r="6.5" fill="#febc2e"/><circle cx="68" cy="20" r="6.5" fill="#28c840"/>
<text x="{W/2}" y="25" text-anchor="middle" font-family='{FONT}' font-size="13" fill="#6b8f7f">daniel@carroll: ~ — zsh</text>
<line x1="0" y1="40" x2="{W}" y2="40" stroke="#00ff9c" stroke-opacity="0.25"/>
{chr(10).join(body)}
<rect width="{W}" height="{H}" fill="url(#scan)"/>
</g>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="#00ff9c" stroke-opacity="0.35"/>
</svg>'''
open(OUT + "terminal.svg", "w").write(svg)

# ---------- stats.log ----------
W2, H2 = 1280, 190
cards = [
  ("top 4%", "IMC Prosperity 4 · world", "#750 / 18,803 teams · solo"),
  ("#9", "IMC Prosperity 4 · Spain", "5 rounds · algo + manual"),
  ("≤0.4%", "backtest vs official PnL", "prosperity-fidelity · 3/4 rounds"),
]
g = []
for i, (big, l1, l2) in enumerate(cards):
    x = 4 + i * 428
    d = 0.2 + i * 0.25
    g.append(f'''<g opacity="0"><animate attributeName="opacity" to="1" begin="{d:.2f}s" dur="0.5s" fill="freeze"/>
<rect x="{x}" y="4" width="416" height="{H2-8}" rx="12" fill="#03100a" stroke="#00ff9c" stroke-opacity="0.35"/>
<text x="{x+24}" y="38" font-family='{FONT}' font-size="14" fill="#6b8f7f">$ cat stats.log | sed -n {i+1}p</text>
<text x="{x+24}" y="98" font-family='{FONT}' font-size="50" font-weight="800" fill="#00ff9c" filter="url(#glow)">{esc(big)}</text>
<text x="{x+24}" y="134" font-family='{FONT}' font-size="17" fill="#ffffff">{esc(l1)}</text>
<text x="{x+24}" y="160" font-family='{FONT}' font-size="14" fill="#6b8f7f">{esc(l2)}</text></g>''')
svg2 = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W2}" height="{H2}" viewBox="0 0 {W2} {H2}" role="img" aria-label="Stats: top 4% in IMC Prosperity 4 (#750 of 18,803 teams), 9th in Spain, and a replay tool within 0.4% of the official PnL in three of four rounds.">
<defs><filter id="glow" x="-10%" y="-40%" width="120%" height="180%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
{chr(10).join(g)}
</svg>'''
open(OUT + "stats.svg", "w").write(svg2)
print("ok", H)
