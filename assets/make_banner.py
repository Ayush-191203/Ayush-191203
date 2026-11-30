"""Profile banner (animated SVG). Run: python assets/make_banner.py

Same words as before; new design: dark premium card, GenAI pipeline visual
(documents -> retrieval -> LLM core -> cited answer) with travelling light pulses.
System fonts only: GitHub serves README SVGs as images (no web-font loading).
"""

W, H = 1280, 320
FONT = "'Segoe UI', Inter, 'SF Pro Display', 'Helvetica Neue', Arial, sans-serif"
MONO = "Consolas, 'JetBrains Mono', 'SF Mono', Menlo, monospace"

chips = ["LangGraph", "hybrid retrieval", "evaluation", "FastAPI", "SvelteKit", "Mumbai, India"]


def chip_row(x: float, y: float) -> str:
    out = []
    for t in chips:
        w = 16 + len(t) * 8.4
        out.append(
            f'<rect x="{x:.1f}" y="{y - 19}" width="{w:.1f}" height="28" rx="14" fill="rgba(255,255,255,0.045)" stroke="rgba(255,255,255,0.13)"/>'
            f'<text x="{x + w / 2:.1f}" y="{y - 0.5}" text-anchor="middle" font-family="{MONO}" font-size="13.5" fill="#c9c7e8">{t}</text>'
        )
        x += w + 9
    return "".join(out)


# ---------------------------------------------------------------- right-hand GenAI visual
CORE = (1040, 158)
DOCS = [(842, 86), (826, 156), (842, 226)]  # document cards (centre points)
ANSWER = (1182, 158)
paths = {
    "p0": f"M{DOCS[0][0] + 34} {DOCS[0][1]} C 930 {DOCS[0][1]}, 960 {CORE[1] - 40}, {CORE[0] - 44} {CORE[1] - 8}",
    "p1": f"M{DOCS[1][0] + 34} {DOCS[1][1]} C 920 {DOCS[1][1]}, 950 {CORE[1]}, {CORE[0] - 46} {CORE[1]}",
    "p2": f"M{DOCS[2][0] + 34} {DOCS[2][1]} C 930 {DOCS[2][1]}, 960 {CORE[1] + 40}, {CORE[0] - 44} {CORE[1] + 8}",
    "p3": f"M{CORE[0] + 46} {CORE[1]} C 1090 {CORE[1]}, 1100 {CORE[1]}, {ANSWER[0] - 58} {CORE[1]}",
}


def doc_card(cx: float, cy: float, i: int) -> str:
    x, y = cx - 30, cy - 24
    lines = "".join(
        f'<rect x="{x + 10}" y="{y + 14 + k * 8}" width="{[38, 30, 34][k]}" height="3.2" rx="1.6" fill="rgba(255,255,255,{0.5 - k * 0.12})"/>'
        for k in range(3)
    )
    return (
        f'<g opacity="{0.95 - i * 0.05}">'
        f'<rect x="{x}" y="{y}" width="60" height="48" rx="9" fill="url(#card)" stroke="rgba(167,139,250,0.45)"/>'
        f'<path d="M{x + 46} {y} L{x + 60} {y + 14}" stroke="rgba(167,139,250,0.45)"/>'
        f"{lines}</g>"
    )


def pulse(pid: str, color: str, begin: float, dur: float = 2.8) -> str:
    return (
        f'<circle r="7" fill="{color}" opacity="0.25" filter="url(#soft)">'
        f'<animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" keyPoints="0;1" keyTimes="0;1" calcMode="spline" keySplines="0.4 0 0.2 1"><mpath href="#{pid}"/></animateMotion></circle>'
        f'<circle r="3.2" fill="#ffffff">'
        f'<animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" keyPoints="0;1" keyTimes="0;1" calcMode="spline" keySplines="0.4 0 0.2 1"><mpath href="#{pid}"/></animateMotion></circle>'
    )


cx, cy = CORE
core = f"""
<circle cx="{cx}" cy="{cy}" r="92" fill="url(#coreGlow)"/>
<g>
  <circle cx="{cx}" cy="{cy}" r="62" fill="none" stroke="rgba(167,139,250,0.35)" stroke-width="1.2" stroke-dasharray="3 9"/>
  <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="28s" repeatCount="indefinite"/>
</g>
<g>
  <circle cx="{cx}" cy="{cy}" r="48" fill="none" stroke="url(#ring)" stroke-width="2" stroke-dasharray="70 40 18 40"/>
  <animateTransform attributeName="transform" type="rotate" from="360 {cx} {cy}" to="0 {cx} {cy}" dur="14s" repeatCount="indefinite"/>
</g>
<circle cx="{cx}" cy="{cy}" r="31" fill="url(#coreFill)" stroke="rgba(255,255,255,0.35)"/>
<circle cx="{cx - 10}" cy="{cy - 11}" r="9" fill="rgba(255,255,255,0.35)"/>
<text x="{cx}" y="{cy + 5}" text-anchor="middle" font-family="{MONO}" font-size="14" font-weight="700" fill="#ffffff">LLM</text>
<circle cx="{cx}" cy="{cy}" r="31" fill="none" stroke="#c4b5fd" stroke-width="2" opacity="0">
  <animate attributeName="r" values="31;54" dur="2.8s" repeatCount="indefinite"/>
  <animate attributeName="opacity" values="0.55;0" dur="2.8s" repeatCount="indefinite"/>
</circle>
"""

ax, ay = ANSWER
answer = f"""
<g>
  <rect x="{ax - 56}" y="{ay - 52}" width="112" height="104" rx="14" fill="url(#card)" stroke="rgba(79,214,255,0.5)"/>
  <circle cx="{ax - 38}" cy="{ay - 33}" r="8" fill="rgba(69,224,162,0.18)" stroke="#45e0a2"/>
  <path d="M{ax - 42} {ay - 33} l3 3 l6 -6" stroke="#45e0a2" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="{ax - 24}" y="{ay - 36}" width="58" height="5" rx="2.5" fill="rgba(255,255,255,0.55)"/>
  <rect x="{ax - 42}" y="{ay - 16}" width="84" height="4" rx="2" fill="rgba(255,255,255,0.32)"/>
  <rect x="{ax - 42}" y="{ay - 6}" width="70" height="4" rx="2" fill="rgba(255,255,255,0.32)"/>
  <rect x="{ax - 42}" y="{ay + 4}" width="78" height="4" rx="2" fill="rgba(255,255,255,0.32)"/>
  <g font-family="{MONO}" font-size="11.5" font-weight="700">
    <rect x="{ax - 42}" y="{ay + 18}" width="26" height="18" rx="5" fill="rgba(143,128,255,0.25)" stroke="rgba(143,128,255,0.7)"/>
    <text x="{ax - 29}" y="{ay + 31}" text-anchor="middle" fill="#cfc8ff">[1]</text>
    <rect x="{ax - 11}" y="{ay + 18}" width="26" height="18" rx="5" fill="rgba(79,214,255,0.2)" stroke="rgba(79,214,255,0.7)"/>
    <text x="{ax + 2}" y="{ay + 31}" text-anchor="middle" fill="#bdf2ff">[2]</text>
    <animate attributeName="opacity" values="0.55;1;0.55" dur="2.8s" repeatCount="indefinite"/>
  </g>
</g>
"""

labels = f"""
<g font-family="{MONO}" font-size="11.5" fill="#8f8cb3" letter-spacing="0.5">
  <text x="{DOCS[1][0] + 4}" y="284" text-anchor="middle">retrieve</text>
  <text x="{cx}" y="284" text-anchor="middle">reason</text>
  <text x="{ax}" y="284" text-anchor="middle">cite</text>
</g>
"""

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Ayush Tikone, AI Engineer, Agentic RAG and Document Intelligence">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#0b0a1a"/><stop offset="0.55" stop-color="#090914"/><stop offset="1" stop-color="#06141c"/>
  </linearGradient>
  <radialGradient id="au1" cx="0.08" cy="0" r="0.55"><stop offset="0" stop-color="#7c6cff" stop-opacity="0.42"/><stop offset="1" stop-color="#7c6cff" stop-opacity="0"/></radialGradient>
  <radialGradient id="au2" cx="1" cy="1" r="0.55"><stop offset="0" stop-color="#22c8ff" stop-opacity="0.24"/><stop offset="1" stop-color="#22c8ff" stop-opacity="0"/></radialGradient>
  <radialGradient id="au3" cx="0.78" cy="0.1" r="0.35"><stop offset="0" stop-color="#e879f9" stop-opacity="0.12"/><stop offset="1" stop-color="#e879f9" stop-opacity="0"/></radialGradient>
  <linearGradient id="name" x1="0" x2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="0.7" stop-color="#e4e0ff"/><stop offset="1" stop-color="#c4b5fd"/></linearGradient>
  <linearGradient id="role" x1="0" x2="1"><stop offset="0" stop-color="#a99dff"/><stop offset="1" stop-color="#4fd6ff"/></linearGradient>
  <linearGradient id="wire" x1="0" x2="1"><stop offset="0" stop-color="#8f80ff" stop-opacity="0.85"/><stop offset="1" stop-color="#4fd6ff" stop-opacity="0.85"/></linearGradient>
  <linearGradient id="ring" x1="0" x2="1"><stop offset="0" stop-color="#a78bfa"/><stop offset="1" stop-color="#22d3ee"/></linearGradient>
  <linearGradient id="card" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a1833"/><stop offset="1" stop-color="#111024"/></linearGradient>
  <radialGradient id="coreFill" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="#b9adff"/><stop offset="0.55" stop-color="#6d5cff"/><stop offset="1" stop-color="#2b1f9c"/></radialGradient>
  <radialGradient id="coreGlow"><stop offset="0" stop-color="#7c6cff" stop-opacity="0.45"/><stop offset="1" stop-color="#7c6cff" stop-opacity="0"/></radialGradient>
  <filter id="soft" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="3"/></filter>
  <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="rgba(255,255,255,0.035)"/></pattern>
  <clipPath id="clip"><rect width="{W}" height="{H}" rx="24"/></clipPath>
</defs>
<g clip-path="url(#clip)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" fill="url(#grid)"/>
  <rect width="{W}" height="{H}" fill="url(#au1)"/>
  <rect width="{W}" height="{H}" fill="url(#au2)"/>
  <rect width="{W}" height="{H}" fill="url(#au3)"/>
  <rect x="0" y="0" width="{W}" height="2" fill="url(#role)" opacity="0.8"/>
</g>
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="23.5" fill="none" stroke="rgba(255,255,255,0.1)"/>

<g font-family="{FONT}">
  <text x="64" y="118" font-size="62" font-weight="800" fill="url(#name)" letter-spacing="-2">Ayush Tikone</text>
  <text x="66" y="164" font-size="25" font-weight="600" fill="#ecebff" letter-spacing="-0.3">AI Engineer <tspan fill="#6f6c96">·</tspan> <tspan fill="url(#role)">Agentic RAG &amp; Document Intelligence</tspan></text>
  <text x="66" y="204" font-size="18" fill="#a9a7c7">I build LLM systems that cite every claim — and measure them instead of guessing.</text>
</g>
{chip_row(66, 258)}

<g fill="none" stroke="url(#wire)" stroke-width="1.6" stroke-linecap="round" opacity="0.75">
  {"".join(f'<path id="{k}" d="{d}"/>' for k, d in paths.items())}
</g>
{"".join(doc_card(x, y, i) for i, (x, y) in enumerate(DOCS))}
{core}
{answer}
{pulse("p0", "#a99dff", 0)}{pulse("p1", "#a99dff", 0.9)}{pulse("p2", "#a99dff", 1.8)}{pulse("p3", "#4fd6ff", 1.4, 2.2)}
{labels}
</svg>"""

if __name__ == "__main__":
    import pathlib

    out = pathlib.Path(__file__).parent / "banner.svg"
    out.write_text(svg, encoding="utf-8")
    print(out, len(svg) // 1024, "KB")
