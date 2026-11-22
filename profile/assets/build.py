"""Generates the profile README graphics. Run: python profile/assets/build.py

Self-hosted SVGs instead of third-party image services, so nothing breaks or rate-limits.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).parent
GOLD, NAVY, DEEP, CREAM, MUTED = "#E8B847", "#0D1B2E", "#081320", "#F8F4EA", "#9AA7B8"
FONT = "Inter, system-ui, -apple-system, 'Segoe UI', sans-serif"
SERIF = "Georgia, 'Times New Roman', serif"

# The Steward mark (from steward-brand/assets/logo/steward-mark.svg), 64x82 units.
MARK = (
    '<rect x="28" y="2" width="8" height="32" rx="4"/>'
    '<rect x="12" y="14" width="40" height="8" rx="4"/>'
    '<rect x="30" y="32" width="4" height="40" rx="2"/>'
    '<rect x="34" y="53" width="13" height="5" rx="2.5"/>'
    '<rect x="34" y="64" width="9" height="5" rx="2.5"/>'
)

REDUCED_MOTION = "@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }"

# slug, name, tagline (2 lines), license, accent, icon
APPS = [
    ("congregation", "Congregation", ("Members, giving, events,", "worship and check-in."), "MIT", "#3B82F6", "people"),
    ("register", "Register", ("Point of sale for bookstores", "and ministry retail."), "MIT", GOLD, "receipt"),
    ("table", "Table", ("Orders for tamale sales and", "ministry food fundraisers."), "AGPL-3.0", "#14B8A6", "bowl"),
    ("vbs", "VBS", ("Vacation Bible School sign-up,", "check-in and attendance."), "MIT", "#F97316", "sun"),
    ("display", "Display", ("Lobby screens, announcements", "and church signage."), "MIT", "#8B5CF6", "screen"),
    ("brand", "Brand", ("Shared tokens, components", "and icons for every app."), "MIT", "#16A34A", "swatch"),
]

ICONS = {  # 48x48 line icons, stroke = accent
    "people": '<circle cx="24" cy="15" r="6"/><path d="M13 36c0-6 5-10 11-10s11 4 11 10"/>'
              '<circle cx="10" cy="20" r="4"/><path d="M3 35c0-4 3-7 7-7"/>'
              '<circle cx="38" cy="20" r="4"/><path d="M45 35c0-4-3-7-7-7"/>',
    "receipt": '<path d="M12 5h24v38l-4-3-4 3-4-3-4 3-4-3-4 3z"/><path d="M18 15h12M18 22h12M18 29h7"/>',
    "bowl": '<path d="M6 24h36c0 9-8 16-18 16S6 33 6 24z"/><path d="M18 18c0-4 4-4 4-8M26 18c0-4 4-4 4-8"/>',
    "sun": '<circle cx="24" cy="24" r="8"/><path d="M24 4v6M24 38v6M4 24h6M38 24h6M10 10l4 4M34 34l4 4M38 10l-4 4M14 34l-4 4"/>',
    "screen": '<rect x="5" y="8" width="38" height="25" rx="3"/><path d="M18 41h12M24 33v8M12 16h14M12 23h22"/>',
    "swatch": '<rect x="5" y="5" width="16" height="16" rx="3"/><rect x="27" y="5" width="16" height="16" rx="3"/>'
              '<rect x="5" y="27" width="16" height="16" rx="3"/><circle cx="35" cy="35" r="8"/>',
}


def svg(w, h, label, body, style=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-label="{escape(label)}"><title>{escape(label)}</title>'
        f"<style>{style}{REDUCED_MOTION}</style>{body}</svg>\n"
    )


def hero():
    style = (
        "@keyframes glow{0%,100%{opacity:.55}50%{opacity:1}}"
        "@keyframes sweep{from{transform:translateX(-420px)}to{transform:translateX(1700px)}}"
        ".glow{animation:glow 6s ease-in-out infinite}"
        ".sweep{animation:sweep 7s cubic-bezier(.6,0,.4,1) infinite}"
    )
    stars = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{CREAM}" opacity="{o}"/>'
        for x, y, r, o in [(120, 60, 1.2, .5), (310, 380, 1, .35), (540, 40, 1.4, .4), (760, 370, 1, .3),
                           (980, 70, 1.2, .45), (1180, 30, 1, .35), (1500, 390, 1.3, .4), (1560, 90, 1, .3)]
    )
    body = (
        f'<defs><linearGradient id="g" x1="0" y1="0" x2="1600" y2="440" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="{DEEP}"/><stop offset=".55" stop-color="{NAVY}"/><stop offset="1" stop-color="{DEEP}"/></linearGradient>'
        f'<radialGradient id="halo" cx=".78" cy=".55" r=".5"><stop offset="0" stop-color="{GOLD}" stop-opacity=".28"/>'
        f'<stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>'
        f'<linearGradient id="shine" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity="0"/>'
        f'<stop offset=".5" stop-color="#FFF3CF" stop-opacity=".9"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient>'
        f'<clipPath id="c"><rect width="1600" height="440" rx="28"/></clipPath></defs>'
        f'<g clip-path="url(#c)"><rect width="1600" height="440" fill="url(#g)"/>'
        f'<rect class="glow" width="1600" height="440" fill="url(#halo)"/>{stars}'
        # oversized mark bleeding off the right edge
        f'<g transform="translate(1110 -40) scale(6.4)" fill="{GOLD}" opacity=".13">{MARK}</g>'
        f'<g transform="translate(1180 120) scale(2.6)" fill="{GOLD}">{MARK}</g>'
        f'<text class="r1" x="110" y="190" font-family="{SERIF}" font-size="112" fill="{CREAM}" letter-spacing="-2">Steward</text>'
        f'<text class="r2" x="114" y="252" font-family="{FONT}" font-size="34" fill="{GOLD}" font-weight="600">'
        f"Open-source church operations, built to last.</text>"
        f'<text class="r3" x="114" y="306" font-family="{FONT}" font-size="24" fill="{MUTED}">'
        f"Free forever when you host it yourself. Built for the people who run the mission.</text>"
        f'<rect x="114" y="350" width="560" height="3" rx="1.5" fill="{GOLD}" opacity=".35"/>'
        f'<rect class="sweep" x="0" y="349" width="320" height="5" fill="url(#shine)"/>'
        f'<text x="114" y="392" font-family="{FONT}" font-size="18" fill="{MUTED}" letter-spacing="4">'
        f"CONGREGATION · REGISTER · TABLE · VBS · DISPLAY</text></g>"
    )
    return svg(1600, 440, "Steward — open-source church operations, built to last.", body, style)


def card(slug, name, lines, lic, accent, icon):
    style = "@keyframes pulse{0%,100%{opacity:.18}50%{opacity:.38}}.p{animation:pulse 5s ease-in-out infinite}"
    body = (
        f'<rect x="1" y="1" width="398" height="218" rx="20" fill="{NAVY}" stroke="{accent}" stroke-opacity=".45" stroke-width="2"/>'
        f'<circle class="p" cx="340" cy="60" r="70" fill="{accent}"/>'
        f'<g transform="translate(316 36)" fill="none" stroke="{accent}" stroke-width="3" stroke-linecap="round" '
        f'stroke-linejoin="round">{ICONS[icon]}</g>'
        f'<text x="30" y="52" font-family="{FONT}" font-size="15" fill="{MUTED}" letter-spacing="3">STEWARD ·</text>'
        f'<text x="30" y="98" font-family="{SERIF}" font-size="42" fill="{CREAM}">{escape(name)}</text>'
        f'<rect x="30" y="114" width="44" height="4" rx="2" fill="{accent}"/>'
        f'<text font-family="{FONT}" font-size="18" fill="{MUTED}"><tspan x="30" y="150">{escape(lines[0])}</tspan>'
        f'<tspan x="30" y="174">{escape(lines[1])}</tspan></text>'
        f'<text x="370" y="200" text-anchor="end" font-family="{FONT}" font-size="13" fill="{accent}" '
        f'letter-spacing="1.5">{lic}</text>'
    )
    return svg(400, 220, f"Steward {name}: {' '.join(lines)}", body, style)


def pillars():
    items = [
        ("01", "Your data stays yours.", ("Self-host it all: your database,", "your Stripe keys, your email.")),
        ("02", "No platform fees.", ("Every dollar for tamales or", "donations goes to your ministry.")),
        ("03", "Open source, always.", ("Audit it, fork it, run it", "forever. No lock-in.")),
    ]
    cols = "".join(
        f'<g transform="translate({40 + i * 520} 0)"><g class="i{i}">'
        f'<text x="0" y="92" font-family="{SERIF}" font-size="64" fill="{GOLD}" opacity=".9">{n}</text>'
        f'<text x="0" y="140" font-family="{FONT}" font-size="32" font-weight="700" fill="{CREAM}">{escape(t)}</text>'
        f'<text font-family="{FONT}" font-size="25" fill="{MUTED}"><tspan x="0" y="182">{escape(a)}</tspan>'
        f'<tspan x="0" y="214">{escape(b)}</tspan></text></g></g>'
        for i, (n, t, (a, b)) in enumerate(items)
    )
    rules = "".join(f'<rect x="{520 * i + 10}" y="50" width="2" height="160" fill="{GOLD}" opacity=".2"/>' for i in (1, 2))
    body = f'<rect width="1600" height="250" rx="24" fill="{NAVY}"/>{rules}{cols}'
    return svg(1600, 250, "Three commitments: your data stays yours, no platform fees, open source always.", body)


def divider(label):
    style = "@keyframes breathe{0%,100%{opacity:.6}50%{opacity:1}}.m{animation:breathe 4s ease-in-out infinite}"
    body = (
        f'<defs><linearGradient id="l" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity="0"/>'
        f'<stop offset="1" stop-color="{GOLD}" stop-opacity=".8"/></linearGradient>'
        f'<linearGradient id="r" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity=".8"/>'
        f'<stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient></defs>'
        f'<rect x="0" y="39" width="560" height="2" fill="url(#l)"/><rect x="1040" y="39" width="560" height="2" fill="url(#r)"/>'
        f'<g class="m" transform="translate(586 14) scale(.62)" fill="{GOLD}">{MARK}</g>'
        f'<text x="640" y="49" font-family="{FONT}" font-size="26" font-weight="700" fill="{GOLD}" letter-spacing="6">'
        f"{escape(label.upper())}</text>"
    )
    return svg(1600, 80, label, body, style)


def footer():
    body = (
        f'<rect width="1600" height="160" rx="24" fill="{NAVY}"/>'
        f'<g transform="translate(110 38) scale(1.05)" fill="{GOLD}">{MARK}</g>'
        f'<text x="200" y="76" font-family="{SERIF}" font-size="34" fill="{CREAM}" font-style="italic">'
        f"Built by volunteers, for volunteers.</text>"
        f'<text x="200" y="114" font-family="{FONT}" font-size="20" fill="{MUTED}">'
        f"Maintained with care for the churches that depend on it.</text>"
    )
    return svg(1600, 160, "Built by volunteers, for volunteers.", body)


def main():
    files = {"hero.svg": hero(), "pillars.svg": pillars(), "footer.svg": footer()}
    files |= {f"card-{a[0]}.svg": card(*a) for a in APPS}
    files |= {f"divider-{k}.svg": divider(t) for k, t in
              [("family", "The family"), ("why", "Why Steward"), ("start", "Get started"), ("build", "Build with us")]}
    for name, text in files.items():
        (OUT / name).write_text(text, encoding="utf-8")
    print(f"wrote {len(files)} files")


if __name__ == "__main__":
    main()
