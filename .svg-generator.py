# Generates the animated terminal SVGs used in the profile README.
# Run: python3 .svg-generator.py   (writes into assets/)
import html, os, random, textwrap

random.seed(7)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets") + "/"
FONT = 'ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace'
G, GRAY, DIM, INK, CYAN = "#00ff9c", "#94a3b8", "#6b8f7f", "#d1fae5", "#22d3ee"


def esc(s):
    return html.escape(s, quote=False)


def cw(size):  # monospace character width
    return size * 0.605


def matrix(w, h, n=26, op=0.16):
    chars = "アカサタナハマヤラワ0123456789ABCDEF<>/{}=+*$#"
    out = []
    for i in range(n):
        x = int(i * w / n + random.uniform(0, 18))
        spans = "".join(f'<tspan x="{x}" dy="20">{esc(random.choice(chars))}</tspan>' for _ in range(random.randint(10, 22)))
        dur, start = random.uniform(7, 16), random.uniform(-h, 0)
        out.append(f'<g opacity="{op:.2f}"><text font-family=\'{FONT}\' font-size="15" fill="{G}">{spans}'
                   f'<animateTransform attributeName="transform" type="translate" from="0 {start:.0f}" to="0 {h + 40:.0f}" dur="{dur:.1f}s" repeatCount="indefinite"/></text></g>')
    return "\n".join(out)


def window(W, H, title, body, label, rain=True):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{html.escape(label)}">
<defs>
  <filter id="glow" x="-10%" y="-30%" width="120%" height="160%"><feGaussianBlur stdDeviation="2.4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <radialGradient id="vg" cx="50%" cy="45%" r="75%"><stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.85"/></radialGradient>
  <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity="0.28"/></pattern>
  <clipPath id="win"><rect width="{W}" height="{H}" rx="14"/></clipPath>
</defs>
<g clip-path="url(#win)">
<rect width="{W}" height="{H}" fill="#020403"/>
{matrix(W, H, n=max(8, W // 50)) if rain else ""}
<rect width="{W}" height="{H}" fill="url(#vg)"/>
<rect width="{W}" height="40" fill="#07110c"/>
<circle cx="24" cy="20" r="6.5" fill="#ff5f57"/><circle cx="46" cy="20" r="6.5" fill="#febc2e"/><circle cx="68" cy="20" r="6.5" fill="#28c840"/>
<text x="{W / 2}" y="25" text-anchor="middle" font-family='{FONT}' font-size="13" fill="{DIM}">{esc(title)}</text>
<line x1="0" y1="40" x2="{W}" y2="40" stroke="{G}" stroke-opacity="0.25"/>
{body}
<rect width="{W}" height="{H}" fill="url(#scan)"/>
</g>
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="{G}" stroke-opacity="0.35"/>
</svg>'''


def prompt(path="~"):
    return (f'<tspan fill="{G}">daniel@carroll</tspan><tspan fill="{GRAY}">:</tspan>'
            f'<tspan fill="{CYAN}">{esc(path)}</tspan><tspan fill="{GRAY}">$ </tspan>')


def typed(x, y, cmd, delay, size=18, path="~", speed=0.06):
    plen = len(f"daniel@carroll:{path}$ ")
    c = cw(size)
    dur = max(0.2, len(cmd) * speed)
    cid = f"c{int(delay * 100)}_{int(y)}_{int(x)}"
    vals = ";".join(f"{(plen + k) * c:.0f}" for k in range(len(cmd) + 1))
    return (f'<clipPath id="{cid}"><rect x="{x - 2}" y="{y - size - 4}" height="{size + 12}" width="{plen * c:.0f}">'
            f'<animate attributeName="width" begin="{delay:.2f}s" dur="{dur:.2f}s" fill="freeze" calcMode="discrete" values="{vals}"/></rect></clipPath>'
            f'<g opacity="0"><animate attributeName="opacity" to="1" begin="{max(0, delay - 0.35):.2f}s" dur="0.01s" fill="freeze"/>'
            f'<text x="{x}" y="{y}" clip-path="url(#{cid})" font-family=\'{FONT}\' font-size="{size}">{prompt(path)}<tspan fill="#ffffff">{esc(cmd)}</tspan></text></g>'
            ), delay + dur + 0.25


def show(x, y, markup, delay, size=18, extra=""):
    return (f'<g opacity="0"><animate attributeName="opacity" to="1" begin="{delay:.2f}s" dur="0.25s" fill="freeze"/>'
            f'<text x="{x}" y="{y}" xml:space="preserve" font-family=\'{FONT}\' font-size="{size}" {extra}>{markup}</text></g>')


def cursor(x, y, delay, size=18):
    return (f'<rect x="{x:.0f}" y="{y - size + 2}" width="{size * 0.55:.0f}" height="{size + 2}" fill="{G}" opacity="0">'
            f'<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;0.01;0.5;0.51;1" dur="1s" begin="{delay:.2f}s" repeatCount="indefinite"/></rect>')


def write(name, svg):
    open(OUT + name, "w").write(svg)


# ---------------------------------------------------------------- hero terminal
W = 1280
body, y = [], 84
s, t = typed(40, y, "./boot --user daniph04", 0.6); body.append(s)
y += 30
for msg in ["investcircles.com is live", "tenerifenextacademy.com is live", "status: open to work"]:
    body.append(show(40, y, f'<tspan fill="{GRAY}">[ </tspan><tspan fill="{G}">OK</tspan><tspan fill="{GRAY}"> ]</tspan><tspan fill="{INK}"> {esc(msg)}</tspan>', t))
    t += 0.28; y += 28
y += 22
s, t = typed(40, y, "neofetch", t + 0.2); body.append(s)
y += 40
pix = ["####   ####   #   #",
       "#   #  #   #  #   #",
       "#   #  ####   #####",
       "#   #  #      #   #",
       "####   #      #   #"]
P, ay = 16, y + 6
for r, row in enumerate(pix):
    for c, ch in enumerate(row):
        if ch == "#":
            body.append(f'<rect x="{44 + c * P}" y="{ay + r * P}" width="{P - 2}" height="{P - 2}" rx="2" fill="{G}" opacity="0">'
                        f'<animate attributeName="opacity" to="1" begin="{t + 0.02 * (r + c):.2f}s" dur="0.2s" fill="freeze"/></rect>')
info = [
    ("", f'<tspan fill="{G}" font-weight="700">daniel</tspan><tspan fill="#ffffff">@</tspan><tspan fill="{G}" font-weight="700">carroll</tspan>'),
    ("", '<tspan fill="#3f6b57">--------------------</tspan>'),
    ("Uni", "Carroll University · IT + AI · May 2027"),
    ("Home", "Madrid → Waukesha, Wisconsin"),
    ("Code", "Python · TypeScript · SQL"),
    ("Stack", "Next.js · React · Supabase · Vercel"),
    ("Shipped", "investcircles.com · tenerifenextacademy.com"),
    ("Sports", "ski · swimming · triathlon"),
    ("Speaks", "Spanish · English · German (B2)"),
    ("Status", "● open to work"),
]
for i, (k, v) in enumerate(info):
    val_color = G if k == "Status" else INK
    mk = v if not k else f'<tspan fill="{G}" font-weight="700">{k}</tspan><tspan fill="{GRAY}">: </tspan><tspan fill="{val_color}">{esc(v)}</tspan>'
    body.append(show(390, y + i * 27, mk, t + 0.35 + 0.09 * i, size=17))
iy = y + len(info) * 27 + 6
cols = ["#ff5f57", "#febc2e", "#28c840", CYAN, "#818cf8", "#e879f9", G, "#ffffff"]
blocks = "".join(f'<rect x="{390 + j * 34}" y="{iy - 14}" width="30" height="18" rx="2" fill="{c}"/>' for j, c in enumerate(cols))
body.append(f'<g opacity="0"><animate attributeName="opacity" to="1" begin="{t + 0.35 + 0.09 * len(info):.2f}s" dur="0.3s" fill="freeze"/>{blocks}</g>')
t = t + 0.6 + 0.09 * len(info)
y = iy + 50
s, t = typed(40, y, "cat status.txt", t); body.append(s)
y += 30
body.append(show(40, y, f'<tspan fill="{G}">open to work</tspan><tspan fill="{INK}"> · product, solutions and applied AI roles · graduating May 2027</tspan>', t))
t += 0.5
y += 44
s, t = typed(40, y, "open daniph04.github.io", t); body.append(s)
body.append(show(40 + len("daniel@carroll:~$ open daniph04.github.io  ") * cw(18), y, f'<tspan fill="{DIM}"># chat with DANI, my AI</tspan>', t))
body.append(cursor(40 + len("daniel@carroll:~$ open daniph04.github.io  # chat with DANI, my AI ") * cw(18), y, t))
H = int(y + 40)
write("terminal.svg", window(W, H, "daniel@carroll: ~ — zsh", "\n".join(body),
      "Terminal running neofetch: Daniel Peña Hartwig, IT + AI at Carroll University, graduating May 2027. From Madrid, lives in Waukesha, Wisconsin. "
      "Python, TypeScript, SQL; Next.js, React, Supabase, Vercel. Shipped investcircles.com and tenerifenextacademy.com. "
      "Sports: ski, swimming, triathlon. Speaks Spanish, English and German (B2). Open to work in product, solutions and applied AI roles."))

# ---------------------------------------------------------------- buttons
for name, text in [("btn-dani", "chat with DANI"), ("btn-terminal", "terminal mode"),
                   ("btn-linkedin", "linkedin"), ("btn-carroll", "carroll it + ai ’27")]:
    size, padx = 17, 18
    w = int(padx * 2 + cw(size) * (len(text) + 2))
    h = 44
    write(name + ".svg", f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(text)}">
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="9" fill="#020403" stroke="{G}" stroke-opacity="0.55"/>
<text x="{padx}" y="28" xml:space="preserve" font-family='{FONT}' font-size="{size}"><tspan fill="{DIM}">$ </tspan><tspan fill="{G}">{esc(text)}</tspan></text>
</svg>''')

# ---------------------------------------------------------------- project cards
cards = [
    ("investcircles", "InvestCircles",
     "A portfolio app where friends talk about their investments in private circles and choose exactly what the others can see. Web and iOS.",
     "next.js · typescript · supabase · ios", "live · investcircles.com"),
    ("tenerife-next-academy", "Tenerife Next Academy",
     "Website for a football academy in Tenerife, in English and Spanish, with news, a contact form and analytics. I still look after it.",
     "next.js · typescript · mdx · vercel", "live · tenerifenextacademy.com"),
    ("cisco-campus-network", "Campus network",
     "Network for a four-building university campus in Cisco Packet Tracer: nine VLANs, about 520 connections, DHCP and routing between VLANs.",
     "packet tracer · vlans · ipv4 · dhcp", "course project · December 2025"),
    ("imc-prosperity-4", "IMC Prosperity 4",
     "Python trading algorithms for five rounds of IMC Prosperity 4, a global trading competition. Finalist: #750 of 18,803 teams.",
     "python · backtesting · order books", "finalist · top 4%"),
]
for i, (slug, name, desc, tags, status) in enumerate(cards):
    CWD, CH = 640, 340
    d0 = 0.3 + 0.15 * i
    b = []
    s, t = typed(28, 80, f"cat {slug}.txt", d0, size=17, path="~/projects", speed=0.035); b.append(s)
    b.append(show(28, 132, esc(name), t, size=32, extra=f'fill="{G}" font-weight="700" filter="url(#glow)"'))
    lines = textwrap.wrap(desc, 46)
    assert len(lines) <= 3, (slug, lines)
    for j, line in enumerate(lines):
        b.append(show(28, 176 + j * 30, esc(line), t + 0.15 + 0.08 * j, size=20, extra=f'fill="{INK}"'))
    b.append(show(28, 284, esc(tags), t + 0.5, size=16, extra=f'fill="{DIM}"'))
    b.append(show(28, 316, f'<tspan fill="{G}">● </tspan><tspan fill="#ffffff">{esc(status)}</tspan>', t + 0.6, size=17))
    write(f"p-{slug}.svg", window(CWD, CH, f"~/projects/{slug}", "\n".join(b), f"{name}: {desc} {status}.", rain=False))

# ---------------------------------------------------------------- open source
b, y = [], 84
s, t = typed(40, y, "git log --author=daniph04 --oneline", 0.4); b.append(s)
rows = [
    ("repo ", "prosperity-fidelity", "how much can you trust your IMC Prosperity 4 backtest? · MIT"),
    ("PR #6", "prosperity4btest   ", "restore position limits for rounds 0-4 (regression in 5.0.0)"),
    ("PR #7", "prosperity4btest   ", "make `prosperity4btest <algorithm> <days>` work again"),
    ("PR #8", "prosperity4btest   ", "support Prosperity 4 submission logs"),
]
for k, (tag, repo, msg) in enumerate(rows):
    y += 32
    b.append(show(40, y, f'<tspan fill="#febc2e">{esc(tag)}</tspan>  <tspan fill="{G}">{esc(repo)}</tspan>  <tspan fill="{INK}">{esc(msg)}</tspan>', t + 0.12 * k))
H2 = y + 34
write("oss.svg", window(W, H2, "~/open-source — git", "\n".join(b),
      "Open source: prosperity-fidelity, a tool that measures how far a local IMC Prosperity 4 backtest is from the official result (MIT), "
      "and three pull requests to the community backtester prosperity4btest.", rain=False))

# ---------------------------------------------------------------- offline (sports)
b = []
s, t = typed(40, 84, "ls ~/offline", 0.4); b.append(s)
top, colw = 112, W // 3
# ski: mountain + falling snow
x0 = 0
mount = f"M{x0 + 70},{top + 150} L{x0 + 170},{top + 40} L{x0 + 215},{top + 92} L{x0 + 255},{top + 62} L{x0 + 350},{top + 150} Z"
snowcap = f"M{x0 + 150},{top + 63} L{x0 + 170},{top + 40} L{x0 + 190},{top + 63} L{x0 + 178},{top + 57} L{x0 + 170},{top + 66} L{x0 + 161},{top + 57} Z"
flakes = ""
for _ in range(26):
    fx, fd, fdel = random.uniform(x0 + 60, x0 + 360), random.uniform(3, 6), random.uniform(0, 6)
    flakes += (f'<rect x="{fx:.0f}" y="{top}" width="3" height="3" fill="#ffffff" opacity="0.7">'
               f'<animateTransform attributeName="transform" type="translate" values="0 -10;{random.uniform(-14, 14):.0f} 150" dur="{fd:.1f}s" begin="-{fdel:.1f}s" repeatCount="indefinite"/></rect>')
b.append(f'<g><path d="{mount}" fill="none" stroke="{G}" stroke-width="2.5" stroke-linejoin="round"/><path d="{snowcap}" fill="{G}" opacity="0.8"/>{flakes}</g>')
# swimming: moving waves
x1 = colw
wave = lambda yy, amp: " ".join(f"{'M' if k == 0 else 'L'}{x1 - 40 + k * 8},{yy + amp * (1 if (k // 3) % 2 else -1) * (1 if k % 3 == 1 else 0.4):.1f}" for k in range(80))
b.append(f'<clipPath id="swimclip"><rect x="{x1 + 40}" y="{top}" width="{colw - 80}" height="160"/></clipPath>'
         f'<g clip-path="url(#swimclip)">'
         + "".join(f'<path d="{wave(top + 60 + k * 30, 9 - k * 2)}" fill="none" stroke="{G}" stroke-width="{2.5 - k * 0.6:.1f}" opacity="{1 - k * 0.3:.1f}">'
                   f'<animateTransform attributeName="transform" type="translate" values="0 0;-48 0" dur="{1.6 + k * 0.6:.1f}s" repeatCount="indefinite"/></path>' for k in range(3))
         + f'<circle cx="{x1 + colw / 2}" cy="{top + 50}" r="9" fill="#ffffff"><animate attributeName="cy" values="{top + 50};{top + 56};{top + 50}" dur="1.6s" repeatCount="indefinite"/></circle></g>')
# triathlon: swim → bike → run progress
x2 = 2 * colw + 40
segw = (colw - 80) / 3
for k, (lab, col) in enumerate([("swim", CYAN), ("bike", "#febc2e"), ("run", G)]):
    sx = x2 + k * segw
    b.append(f'<rect x="{sx + 4:.0f}" y="{top + 70}" width="{segw - 8:.0f}" height="14" rx="3" fill="none" stroke="{col}" stroke-opacity="0.5"/>'
             f'<rect x="{sx + 4:.0f}" y="{top + 70}" width="0" height="14" rx="3" fill="{col}">'
             f'<animate attributeName="width" values="0;0;{segw - 8:.0f};{segw - 8:.0f};0" keyTimes="0;{k / 3:.2f};{(k + 1) / 3:.2f};0.95;1" dur="6s" repeatCount="indefinite"/></rect>'
             f'<text x="{sx + segw / 2:.0f}" y="{top + 118}" text-anchor="middle" font-family=\'{FONT}\' font-size="17" fill="{col}">{lab}</text>')
b.append(f'<text x="{x2 + (colw - 80) / 2:.0f}" y="{top + 50}" text-anchor="middle" font-family=\'{FONT}\' font-size="15" fill="{DIM}">swim → bike → run</text>')
for k, lab in enumerate(["ski/", "swimming/", "triathlon/"]):
    b.append(show(k * colw + colw / 2, top + 196, esc(lab), t + 0.15 * k, size=22, extra=f'fill="{G}" font-weight="700" text-anchor="middle"'))
H3 = top + 232
write("offline.svg", window(W, H3, "~/offline", "\n".join(b), "Outside of code: ski, swimming and triathlon.", rain=False))

print("ok", H, H2, H3)
