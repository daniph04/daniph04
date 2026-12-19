# Generates the SVG images used in the profile README and in every project README, in the same style
# as the DANI site (dark background, blue and violet orb, clean cards).
# Run: python3 .svg-generator.py            writes the profile images into assets/
#      python3 .svg-generator.py ../repos   also writes ../repos/<project>/assets/banner.svg and its buttons
import html, os, random, sys, textwrap

random.seed(7)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets") + "/"
SANS = 'Inter,system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif'
MONO = '"JetBrains Mono",ui-monospace,SFMono-Regular,Menlo,Consolas,monospace'
BG, PANEL, PANEL2, LINE, LINE2 = "#0b0c10", "#14161c", "#1a1d24", "#252932", "#333844"
INK, SOFT, MUTE, ACC, ACC2, AMBER = "#ececf1", "#c5c8d0", "#8a909c", "#7dd3fc", "#a78bfa", "#fcd34d"


def esc(s):
    return html.escape(s, quote=False)


def text_w(s, size, mono=False):  # rough width, for sizing pills and buttons
    return len(s) * size * (0.61 if mono else 0.52)


README = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "README.md")).read()


def write(name, svg):  # only the images the profile README shows: cards and sections it dropped are not written
    if name not in README:
        return
    open(OUT + name, "w").write(svg)


ORB_DEFS = '''<radialGradient id="orb" cx="36%" cy="30%" r="94.8%">
  <stop offset="0" stop-color="#ffffff"/><stop offset="0.06" stop-color="#ffffff"/><stop offset="0.16" stop-color="#bdf4ff"/>
  <stop offset="0.48" stop-color="#60a5fa"/><stop offset="1" stop-color="#6d28d9"/></radialGradient>
<linearGradient id="ring" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7dd3fc" stop-opacity="0"/><stop offset="0.7" stop-color="#7dd3fc" stop-opacity="0.9"/><stop offset="1" stop-color="#7dd3fc" stop-opacity="0"/></linearGradient>
<linearGradient id="line" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7dd3fc"/><stop offset="1" stop-color="#a78bfa"/></linearGradient>
<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40"/></filter>
<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>'''


def orb(cx, cy, r, breathe=True, ring=True):
    anim = (f'<animateTransform attributeName="transform" type="scale" values="1;1.045;1" dur="5s" repeatCount="indefinite"/>' if breathe else "")
    rg = ""
    if ring:
        rr = r * 1.13
        rg = (f'<g transform="translate({cx} {cy})"><circle r="{rr:.1f}" fill="none" stroke="#7dd3fc" stroke-opacity="0.18" stroke-width="1.5"/>'
              f'<circle r="{rr:.1f}" fill="none" stroke="url(#ring)" stroke-width="2.5" stroke-dasharray="{rr * 1.6:.0f} {rr * 6.4:.0f}" stroke-linecap="round">'
              f'<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="6s" repeatCount="indefinite"/></circle></g>')
    return (f'<circle cx="{cx}" cy="{cy}" r="{r * 1.25:.0f}" fill="#3b82f6" opacity="0.28" filter="url(#blur)"/>'
            f'<circle cx="{cx + r * 0.5:.0f}" cy="{cy + r * 0.4:.0f}" r="{r:.0f}" fill="#7c3aed" opacity="0.22" filter="url(#blur)"/>'
            + rg +
            f'<g transform="translate({cx} {cy})"><g>{anim}<circle r="{r}" fill="url(#orb)"/></g></g>')


def fade(markup, delay):  # only a small slide: the text must be readable even where SVG animation is paused
    return (f'<g><animateTransform attributeName="transform" type="translate" values="0 8;0 0" begin="0s" dur="{0.4 + delay:.2f}s" '
            f'calcMode="spline" keyTimes="0;1" keySplines="0.2 0.7 0.2 1" fill="freeze"/>{markup}</g>')


def t(x, y, s, size, fill=INK, weight=400, font=SANS, extra=""):
    return f'<text x="{x}" y="{y}" font-family=\'{font}\' font-size="{size}" font-weight="{weight}" fill="{fill}" {extra}>{s}</text>'


def frame(W, H, body, label, glow=True):
    g = (f'<ellipse cx="{W * 0.82:.0f}" cy="{H * 0.1:.0f}" rx="{W * 0.38:.0f}" ry="{H * 0.55:.0f}" fill="#7dd3fc" opacity="0.07" filter="url(#blur)"/>'
         f'<ellipse cx="{W * 0.95:.0f}" cy="{H * 0.7:.0f}" rx="{W * 0.3:.0f}" ry="{H * 0.5:.0f}" fill="#a78bfa" opacity="0.07" filter="url(#blur)"/>') if glow else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{html.escape(label)}">
<defs>{ORB_DEFS}<clipPath id="clip"><rect width="{W}" height="{H}" rx="22"/></clipPath></defs>
<g clip-path="url(#clip)"><rect width="{W}" height="{H}" fill="{BG}"/>{g}
{body}
</g>
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="22" fill="none" stroke="{LINE}"/>
</svg>'''


# ---------------------------------------------------------------- hero
W, H = 1280, 590
b = []
pill = "Open to work · May 2027"
pw = text_w(pill, 15) + 52
b.append(fade(f'<rect x="72" y="62" width="{pw:.0f}" height="34" rx="17" fill="{PANEL}" stroke="{LINE2}"/>'
              f'<circle cx="92" cy="79" r="5" fill="{ACC}"><animate attributeName="opacity" values="1;0.35;1" dur="2.2s" repeatCount="indefinite"/></circle>'
              + t(106, 84.5, esc(pill), 15, SOFT, 500), 0.1))
b.append(fade(t(72, 152, "IT &amp; AI · CARROLL UNIVERSITY", 15, ACC, 500, MONO, 'letter-spacing="2.5"'), 0.25))
b.append(fade(t(70, 216, "Daniel Peña Hartwig", 60, INK, 700, SANS, 'letter-spacing="-1.5"'), 0.35))
b.append(fade(t(72, 262, "I like understanding how people work and building", 24, SOFT) + t(72, 296, "practical tools that make their tasks easier.", 24, SOFT), 0.5))
facts = ["IT &amp; AI intern at damecode · automation with ten business functions",
         "I build and maintain the Tenerife Next Academy website",
         "Top 4% in IMC Prosperity 4 · open-source prosperity-fidelity"]
for i, f in enumerate(facts):
    y = 352 + i * 34
    b.append(fade(f'<rect x="72" y="{y - 7}" width="14" height="2.5" rx="1.2" fill="url(#line)"/>' + t(100, y, f, 19, MUTE), 0.65 + 0.12 * i))
b.append(orb(1040, 250, 112))
# a DANI-style message box that cycles through example questions
qs = ["What did Daniel do in his internship?", "How does he use AI in his work?", "Where can I see his projects?"]
cyc = 12
qmark = ""
for i, q in enumerate(qs):
    k0, k1, k2, k3 = i / 3, i / 3 + 0.02, (i + 1) / 3 - 0.02, (i + 1) / 3
    qmark += (f'<g opacity="{1 if i == 0 else 0}"><animate attributeName="opacity" values="{'1;1;1;1;0;0' if i == 0 else '0;0;1;1;0;0'}" keyTimes="0;{k0:.3f};{k1:.3f};{k2:.3f};{k3:.3f};1" dur="{cyc}s" begin="0s" repeatCount="indefinite"/>'
              + t(104, 515, f"Ask DANI: “{esc(q)}”", 19, MUTE) + '</g>')
box = (f'<rect x="72" y="476" width="{W - 144}" height="62" rx="24" fill="{PANEL}" stroke="{LINE2}"/>'
       + qmark +
       f'<g transform="translate({W - 172} 507)" fill="none" stroke="{SOFT}" stroke-width="1.8" stroke-linecap="round"><rect x="-4" y="-11" width="8" height="14" rx="4"/><path d="M-9 -1a9 9 0 0 0 18 0M0 8v4"/></g>'
       f'<circle cx="{W - 116}" cy="507" r="20" fill="{INK}"/>'
       f'<path d="M{W - 116} 516V498M{W - 123} 505l7-7 7 7" fill="none" stroke="{BG}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>')
b.append(fade(box, 1.0))
b.append(fade(t(W / 2, 568, "Click to chat with DANI, the assistant on my site", 14, MUTE, 400, SANS, 'text-anchor="middle"'), 1.2))
write("hero.svg", frame(W, H, "\n".join(b),
      "Daniel Peña Hartwig. IT and AI at Carroll University, open to work from May 2027. IT and AI intern at damecode, automation with ten business functions; "
      "builds and maintains the Tenerife Next Academy website; top 4% in IMC Prosperity 4 and author of prosperity-fidelity. Click to chat with DANI."))

# ---------------------------------------------------------------- buttons
def button(name, label, primary=False, icon=False, out=None):
    size, h = 16, 46
    w = int(text_w(label, size) + 44 + (28 if icon else 0))
    fill, stroke, color = (INK, INK, BG) if primary else (PANEL, LINE2, INK)
    x = 22 + (28 if icon else 0)
    ic = ""
    if icon:
        ic = f'<defs>{ORB_DEFS}</defs><circle cx="31" cy="{h / 2}" r="10" fill="url(#orb)"/>'
    (out or write)(name, f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(label)}">
<rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="{h / 2 - 1}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>{ic}
<text x="{(x + w - 22) / 2:.0f}" y="{h / 2 + 5.5}" text-anchor="middle" font-family='{SANS}' font-size="{size}" font-weight="500" fill="{color}">{esc(label)}</text>
</svg>''')


button("btn-dani.svg", "Chat with DANI", primary=True, icon=True)
button("btn-work.svg", "Projects and experience")
button("btn-terminal.svg", "Terminal")
button("btn-linkedin.svg", "LinkedIn")

# ---------------------------------------------------------------- section labels
def label(name, text, w=1280):
    write(name, f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="44" viewBox="0 0 {w} 44" role="img" aria-label="{html.escape(text)}">
<defs><linearGradient id="fadeline" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{LINE2}"/><stop offset="1" stop-color="{LINE2}" stop-opacity="0"/></linearGradient></defs>
<text x="4" y="28" font-family='{MONO}' font-size="14" font-weight="500" letter-spacing="2.5" fill="{MUTE}">{esc(text.upper())}</text>
<rect x="{text_w(text, 14, True) + 2.5 * len(text) + 24:.0f}" y="23" width="{w}" height="1" fill="url(#fadeline)"/>
</svg>''')


label("label-work.svg", "Experience and projects")
label("label-offline.svg", "Outside of work")

# ---------------------------------------------------------------- cards
TAG = {"accent": ACC, "violet": "#c4b5fd", "amber": AMBER, "soft": SOFT}
cards = [
    ("damecode", "INTERNSHIP", "accent", "IT &amp; AI intern · damecode", "Jun – Jul 2026 · for Grupo Herencia",
     "Interviewed ten business functions, then built Excel/VBA finance workflows, tender and HR document tools and support reports, with human review.",
     "Details on my site"),
    ("tenerife-next-academy", "LIVE WEBSITE", "accent", "Tenerife Next Academy", "Since Nov 2024 · Next.js · TypeScript · Vercel",
     "Bilingual website for a football training-trip programme. I shape the content and enquiry journey, build it with AI coding tools and keep it running.",
     "Read the case study"),
    ("investcircles", "PRODUCT CASE · ARCHIVED", "amber", "InvestCircles", "Mar – Aug 2026 · Next.js · Supabase · iOS",
     "My idea for discussing investments in private groups, choosing what each group sees. I defined the product and directed an AI-assisted build.",
     "Read the case study"),
    ("imc-prosperity-4", "SIMULATION · TOP 4%", "violet", "IMC Prosperity 4", "2026 · Python · solo entry",
     "Algorithms for five rounds of a simulated trading market. Solo entry as Tomato Cartel: 750th of 18,803. In the last round I dropped six of ten categories.",
     "Read the case study"),
    ("prosperity-fidelity", "OPEN SOURCE", "violet", "prosperity-fidelity", "Python · MIT · 3 open pull requests upstream",
     "Replays an official IMC Prosperity run with the community backtester and shows where trades, positions and PnL start to differ.",
     "View the repository"),
    ("title-odds", "LIVE · OPEN SOURCE", "accent", "Title Odds", "Dec 2026 · Python · JavaScript · NBA data",
     "A quant model for fantasy basketball. It prices players, simulates the season and finds trades with an edge. Backtested on 11 NBA seasons.",
     "Open it"),
    ("cisco-campus-network", "ACADEMIC SIMULATION", "soft", "Campus network", "Dec 2025 · Cisco Packet Tracer",
     "A four-building university network with nine VLANs, about 520 connections, DHCP and routing between VLANs, checked with switch output and ping tests.",
     "Read the case study"),
]
for i, (slug, tag, tone, title, meta, desc, cta) in enumerate(cards):
    CW, CH = 640, 330
    col = TAG[tone]
    b = []
    tw = text_w(tag, 12.5, True) + 1.2 * len(tag)
    b.append(f'<circle cx="{CW - 70}" cy="70" r="70" fill="{col}" opacity="0.10" filter="url(#soft)"/>')
    b.append(orb(CW - 70, 70, 24, breathe=False, ring=False).replace('filter="url(#blur)"', 'filter="url(#soft)"'))
    b.append(fade(f'<rect x="34" y="36" width="{tw + 28:.0f}" height="28" rx="14" fill="none" stroke="{col}" stroke-opacity="0.45"/>'
                  + t(48, 55, esc(tag), 12.5, col, 500, MONO, 'letter-spacing="1.2"'), 0.15))
    b.append(fade(t(34, 124, title, 32, INK, 700, SANS, 'letter-spacing="-0.6"'), 0.25))
    b.append(fade(t(34, 156, esc(meta), 16, MUTE), 0.32))
    lines = textwrap.wrap(desc, 54)
    assert len(lines) <= 3, (slug, lines)
    b.append(fade("".join(t(34, 202 + j * 29, esc(line), 19, SOFT) for j, line in enumerate(lines)), 0.4))
    b.append(fade(t(34, 298, f"{esc(cta)} →", 16, ACC, 500), 0.5))
    write(f"p-{slug}.svg", frame(CW, CH, "\n".join(b), f"{title.replace('&amp;', '&')}. {tag.title()}. {meta}. {desc}", glow=False))

# ---------------------------------------------------------------- outside of work
# Separate cards wrap naturally in the README on a narrow screen. No progress bars:
# these are interests, not claimed skill levels or race results.
def sport_card(slug, title, subtitle, artwork, label, badge=None):
    body = '<path d="M28 181H372" stroke="#252932"/>'
    body += artwork
    body += t(28, 220, title, 28, INK, 650, SANS, 'letter-spacing="-0.7"')
    body += t(28, 251, subtitle, 17, SOFT)
    if badge:
        body += '<rect x="28" y="24" width="155" height="25" rx="12.5" fill="#122532" stroke="#7dd3fc" stroke-opacity="0.35"/>'
        body += t(42, 41, esc(badge), 11.5, ACC, 600, MONO, 'letter-spacing="0.6"')
    write(f'offline-{slug}.svg', frame(400, 280, body, label, glow=False))

ski = '''<defs><linearGradient id="snow" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#1d3345"/><stop offset="1" stop-color="#0b0c10"/></linearGradient></defs>
<circle cx="313" cy="47" r="17" fill="#a78bfa" opacity="0.15"/>
<path d="M25 168L113 70L167 124L222 43L344 168Z" fill="url(#snow)"/>
<path d="M25 168L113 70L167 124M147 147L222 43L344 168" fill="none" stroke="url(#line)" stroke-width="2.5" stroke-linejoin="round"/>
<path d="M197 79L222 43L250 81L229 73L218 83L208 72Z" fill="#c7e9fa" opacity="0.85"/>
<path d="M95 91L113 70L139 96L118 86L111 95L105 87Z" fill="#c7e9fa" opacity="0.65"/>
<path d="M241 101C279 115 205 119 232 135S288 151 254 166" fill="none" stroke="#7dd3fc" stroke-width="2" stroke-linecap="round"/>
<circle cx="241" cy="101" r="4" fill="#bdf4ff"/>
<g fill="#d5e6f4" opacity="0.4"><circle cx="69" cy="51" r="1.7"/><circle cx="156" cy="39" r="1.7"/><circle cx="309" cy="111" r="1.6"/><circle cx="284" cy="27" r="1.6"/></g>'''
sport_card('skiing', 'Skiing', 'Time in the mountains', ski,
           'Skiing. Time in the mountains. Illustration of snowy peaks and a ski trail.')

swim = '''<defs><linearGradient id="pool" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#0c2232"/><stop offset="1" stop-color="#102d43"/></linearGradient></defs>
<path d="M27 169L89 67H337L372 169Z" fill="url(#pool)"/>
<g stroke="#6e9ac4" stroke-opacity="0.45" stroke-dasharray="3 7" stroke-linecap="round" stroke-width="2.2"><path d="M73 169L121 67"/><path d="M173 169L188 67"/><path d="M270 169L255 67"/></g>
<path d="M27 169L89 67M372 169L337 67" stroke="#7dd3fc" stroke-opacity="0.55" fill="none"/>
<path d="M198 115L224 105L244 119M223 105L213 89L190 95" stroke="#bfddf5" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="244" cy="103" r="7" fill="url(#orb)"/>
<path d="M170 127Q183 120 195 127T220 127M213 141Q226 134 239 141T264 141" stroke="#7dd3fc" stroke-opacity="0.7" stroke-width="1.6" fill="none"/>
<path d="M121 152L125 141M227 151L225 140M324 150L320 139" stroke="#0b0c10" stroke-width="4"/>'''
sport_card('swimming', 'Swimming', 'Carroll University', swim,
           'Swimming. NCAA Division III swimmer at Carroll University. Illustration of a swimmer in pool lanes.',
           badge='NCAA DIVISION III')

tri = '''<path d="M83 106H317" stroke="url(#line)" stroke-opacity="0.35" stroke-width="1.5"/>
<g fill="#101820" stroke="#2d4254"><circle cx="80" cy="106" r="39"/><circle cx="200" cy="106" r="39"/><circle cx="320" cy="106" r="39"/></g>
<g fill="none" stroke="#7dd3fc" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
<path d="M57 115Q63 109 69 115T81 115T93 115T105 115M65 103L78 95L88 103M78 95L72 86L61 91"/>
<circle cx="95" cy="94" r="4" fill="#7dd3fc" stroke="none"/>
<circle cx="184" cy="114" r="10"/><circle cx="219" cy="114" r="10"/>
<path d="M184 114L196 95L207 114H184M196 95L219 114L211 91H218M193 91H201"/>
<circle cx="324" cy="85" r="4" fill="#7dd3fc" stroke="none"/>
<path d="M322 96L313 106L300 103M322 96L331 105L342 105M320 99L325 113L338 125M325 113L313 119L307 132"/>
</g>
<g font-family='Inter,system-ui,sans-serif' font-size="11" fill="#8a909c" text-anchor="middle"><text x="80" y="164">SWIM</text><text x="200" y="164">BIKE</text><text x="320" y="164">RUN</text></g>'''
sport_card('triathlon', 'Triathlon', 'Three sports. One challenge.', tri,
           'Triathlon. Three sports, one challenge. Icons for swimming, cycling and running; no proficiency ratings.')

# ---------------------------------------------------------------- one banner and its buttons for each project README
projects = {
    "title-odds": ("LIVE · OPEN SOURCE", "accent", "Title Odds", "Python · JavaScript · runs in your browser",
                   ["A quant model for fantasy basketball.", "It prices players and finds trades with an edge."],
                   [("11", "NBA seasons backtested"), ("1,320", "simulated leagues"), ("+3.2 pts", "title odds from one trade")],
                   [("btn-open", "Open Title Odds", 1), ("btn-video", "Watch the video", 0)]),
    "tenerife-next-academy-case-study": ("LIVE WEBSITE · CASE STUDY", "accent", "Tenerife Next Academy", "Since Nov 2024 · Next.js · TypeScript · Vercel",
                   ["Bilingual website for a football training-trip", "programme, from the first idea to launch."],
                   [("2", "languages"), ("34", "routes, Aug 2026 build"), ("Live", "official website")],
                   [("btn-open", "Visit the website", 1), ("btn-docs", "What I did", 0)]),
    "imc-prosperity-4-case-study": ("SIMULATION · TOP 4%", "violet", "IMC Prosperity 4", "2026 · Python · solo entry as Tomato Cartel",
                   ["Five rounds of algorithmic trading in a", "simulated market, and what the tests got wrong."],
                   [("750th", "of 18,803 entries"), ("5", "rounds"), ("6 of 10", "categories dropped")],
                   [("btn-rounds", "Round by round", 1), ("btn-audit", "Backtest audit", 0)]),
    "prosperity-fidelity": ("OPEN SOURCE · MIT", "violet", "prosperity-fidelity", "Python 3.10+ · command line",
                   ["How much can you trust your", "IMC Prosperity 4 backtest?"],
                   [("99.7%", "of fills matched, round 1"), ("4", "official runs replayed"), ("3", "pull requests upstream")],
                   [("btn-install", "Install", 1), ("btn-findings", "What I found", 0)]),
    "investcircles-case-study": ("PRODUCT CASE · ARCHIVED", "amber", "InvestCircles", "Mar – Aug 2026 · Next.js · Supabase · iOS",
                   ["Talk about investments in private groups,", "and choose what each group sees."],
                   [("194", "automated tests passed"), ("2", "platforms: web and iOS"), ("Demo", "data only, no real users")],
                   [("btn-video", "Watch the walkthrough", 1), ("btn-docs", "Product decisions", 0)]),
    "cisco-campus-network-case-study": ("ACADEMIC SIMULATION", "soft", "Campus network", "Dec 2025 · Cisco Packet Tracer",
                   ["A university network with four buildings,", "designed, configured and tested."],
                   [("9", "VLANs"), ("~520", "wired connections"), ("0%", "packet loss in saved pings")],
                   [("btn-pdf", "Open the PDF brief", 1), ("btn-plan", "VLAN plan", 0)]),
}


def banner(tag, tone, title, meta, lines, stats):
    W, H, col = 1280, 440, TAG[tone]
    tw = text_w(tag, 14, True) + 1.4 * len(tag)
    size = 60 if len(title) < 20 else 54
    b = [f'<rect x="72" y="52" width="{tw + 24:.0f}" height="34" rx="17" fill="{PANEL}" stroke="{col}" stroke-opacity="0.45"/>' + t(84 + 2, 74, esc(tag), 14, col, 500, MONO, 'letter-spacing="1.4"'),
         fade(t(70, 156, esc(title), size, INK, 700, SANS, 'letter-spacing="-1.5"'), 0.1),
         t(72, 192, esc(meta), 18, MUTE)]
    b.append(fade("".join(t(72, 240 + 33 * i, esc(x), 25, SOFT) for i, x in enumerate(lines)), 0.25))
    for i, (big, small) in enumerate(stats):
        x, w = 72 + i * 278, 264
        b.append(f'<rect x="{x}" y="306" width="{w}" height="90" rx="16" fill="{PANEL}" stroke="{LINE2}"/>' + t(x + 20, 346, esc(big), 28, INK, 600, SANS, 'letter-spacing="-0.6"') + t(x + 20, 374, esc(small), 15.5, MUTE))
    b.append(orb(1062, 186, 96))
    return frame(W, H, "\n".join(b), f"{title}. {tag.capitalize()}. {meta}. {' '.join(lines)} " + ", ".join(f"{a} {c}" for a, c in stats) + ".")


if len(sys.argv) > 1:
    for repo, (tag, tone, title, meta, lines, stats, buttons) in projects.items():
        folder = os.path.join(sys.argv[1], repo, "docs" if repo == "title-odds" else "", "assets")
        os.makedirs(folder, exist_ok=True)
        save = lambda name, svg: open(os.path.join(folder, name), "w").write(svg)
        save("banner.svg", banner(tag, tone, title, meta, lines, stats))
        for name, text, main in buttons:
            button(name + ".svg", text, primary=bool(main), out=save)
        button("btn-dani.svg", "Chat with DANI" if repo == "title-odds" else "Ask DANI about it", icon=True, out=save)

print("ok")
