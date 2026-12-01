"""
Builds the KineticUI website (GitHub Pages) from the Markdown docs.

    python tools/build.py

Reads   docs/*.md and CHANGELOG.md
Writes  index.html (landing page), changelog.html, docs/*.html,
        assets/pygments.css

Edit the .md files, run this, commit. No other tools needed: the Markdown
converter below handles exactly what these docs use (headings, paragraphs,
lists, tables, code blocks, quotes, links, bold/italic/code, <details>).
"""

from __future__ import annotations

import html
import re
from pathlib import Path

try:
    from pygments import highlight
    from pygments.formatters import HtmlFormatter
    from pygments.lexers import get_lexer_by_name
    HAVE_PYGMENTS = True
except ImportError:  # still builds, just without colors
    HAVE_PYGMENTS = False

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

SITE = {
    "name": "KineticUI",
    "version": "1.3.2",
    "store": "https://create.roblox.com/store/asset/124356921410313",
    "discord": "https://discord.gg/haRrghsgxS",
    "description": "KineticUI: a keyframe animator for Roblox GUI. Timeline, graph editor, motion paths, UI particles and one-line playback.",
}

# Sidebar order: (markdown file, nav title)
PAGES = [
    ("README.md", "Overview"),
    ("getting-started.md", "Getting started"),
    ("interface.md", "The interface"),
    ("animating.md", "Animating"),
    ("graph-editor.md", "Graph editor"),
    ("motion-paths.md", "Motion paths"),
    ("particles.md", "UI particles"),
    ("exporting.md", "Exporting & runtime API"),
    ("shortcuts.md", "Shortcuts"),
    ("themes.md", "Themes & fonts"),
    ("settings.md", "Settings, saves & backups"),
    ("troubleshooting.md", "Troubleshooting"),
]


def out_name(md_name: str) -> str:
    return "index.html" if md_name == "README.md" else md_name[:-3] + ".html"


# ---------------------------------------------------------------------------
# Markdown -> HTML (the subset these docs use)
# ---------------------------------------------------------------------------

def slugify(text: str) -> str:
    """GitHub-style heading ids."""
    text = re.sub(r"<[^>]+>", "", text)
    text = text.strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def rewrite_link(url: str) -> str:
    """Point .md links at the generated .html pages."""
    if re.match(r"^[a-z]+:", url) or url.startswith("#"):
        return url
    path, _, anchor = url.partition("#")
    if path.endswith("README.md"):
        path = path[: -len("README.md")] + "index.html"
    elif path.endswith("CHANGELOG.md"):
        path = path[: -len("CHANGELOG.md")] + "changelog.html"
    elif path.endswith(".md"):
        path = path[:-3] + ".html"
    return path + ("#" + anchor if anchor else "")


def inline(text: str) -> str:
    codes: list[str] = []

    def keep_code(m: re.Match) -> str:
        codes.append("<code>" + html.escape(m.group(1)) + "</code>")
        return f"\x00{len(codes) - 1}\x00"

    text = re.sub(r"`([^`]+)`", keep_code, text)
    # Raw inline HTML we allow through (<b>, <br>, <kbd>, <img …>).
    allowed: list[str] = []

    def keep_tag(m: re.Match) -> str:
        allowed.append(m.group(0))
        return f"\x01{len(allowed) - 1}\x01"

    text = re.sub(r"</?(?:b|br|kbd|img|sub|sup)\b[^>]*>", keep_tag, text)
    text = html.escape(text, quote=False)
    # Images: ![alt](src)  (before links, which share the [..](..) syntax)
    text = re.sub(
        r"!\[([^\]]*)\]\(([^)\s]+)\)",
        lambda m: f'<img src="{html.escape(m.group(2))}" alt="{m.group(1)}" loading="lazy">',
        text,
    )
    text = re.sub(
        r"\[([^\]]+)\]\(([^)\s]+)\)",
        lambda m: f'<a href="{html.escape(rewrite_link(m.group(2)))}">{m.group(1)}</a>',
        text,
    )
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", text)
    text = re.sub(r"\x01(\d+)\x01", lambda m: allowed[int(m.group(1))], text)
    text = re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], text)
    return text


def code_block(code: str, lang: str) -> str:
    lang = (lang or "").lower()
    if HAVE_PYGMENTS and lang:
        alias = {"luau": "lua", "ps1": "powershell"}.get(lang, lang)
        try:
            lexer = get_lexer_by_name(alias)
            return highlight(code, lexer, HtmlFormatter(nowrap=False, cssclass="highlight")).replace(
                '<div class="highlight"><pre>', '<pre class="highlight"><code>'
            ).replace("</pre></div>", "</code></pre>")
        except Exception:
            pass
    return f"<pre><code>{html.escape(code)}</code></pre>"


def indent_of(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


LIST_RE = re.compile(r"^(\s*)([-*]|\d+\.)\s+(.*)$")


class Doc:
    def __init__(self) -> None:
        self.headings: list[tuple[int, str, str]] = []  # (level, id, text)
        self.title = ""

    def blocks(self, lines: list[str]) -> str:
        out: list[str] = []
        i = 0
        while i < len(lines):
            line = lines[i]
            stripped = line.strip()

            if not stripped:
                i += 1
                continue

            # Fenced code
            fence = re.match(r"^(\s*)```(\w*)\s*$", line)
            if fence:
                pad, lang = len(fence.group(1)), fence.group(2)
                body: list[str] = []
                i += 1
                while i < len(lines) and not lines[i].strip().startswith("```"):
                    body.append(lines[i][pad:] if lines[i][:pad].strip() == "" else lines[i])
                    i += 1
                i += 1
                out.append(code_block("\n".join(body), lang))
                continue

            # Headings
            h = re.match(r"^(#{1,6})\s+(.*)$", stripped)
            if h:
                level, text = len(h.group(1)), h.group(2).strip()
                hid = slugify(text)
                if level == 1 and not self.title:
                    self.title = re.sub(r"<[^>]+>", "", inline(text))
                if level in (2, 3):
                    self.headings.append((level, hid, re.sub(r"<[^>]+>", "", inline(text))))
                link = f'<a class="anchor" href="#{hid}" aria-label="Link to this section">#</a>' if level > 1 else ""
                out.append(f'<h{level} id="{hid}">{inline(text)}{link}</h{level}>')
                i += 1
                continue

            # Horizontal rule
            if re.match(r"^-{3,}$", stripped):
                out.append("<hr>")
                i += 1
                continue

            # Raw HTML block lines
            if stripped.startswith("<") and re.match(r"^</?(details|summary|p|div|img|h1|br)\b", stripped):
                out.append(stripped if not stripped.startswith("<summary") else stripped)
                i += 1
                continue

            # Blockquote
            if stripped.startswith(">"):
                quote: list[str] = []
                while i < len(lines) and lines[i].strip().startswith(">"):
                    quote.append(re.sub(r"^\s*>\s?", "", lines[i]))
                    i += 1
                out.append("<blockquote>" + self.blocks(quote) + "</blockquote>")
                continue

            # Table
            if stripped.startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
                rows: list[str] = []
                while i < len(lines) and lines[i].strip().startswith("|"):
                    rows.append(lines[i].strip())
                    i += 1
                out.append(self.table(rows))
                continue

            # Lists
            m = LIST_RE.match(line)
            if m:
                html_list, i = self.list_block(lines, i)
                out.append(html_list)
                continue

            # Paragraph
            para: list[str] = []
            while i < len(lines):
                l = lines[i]
                s = l.strip()
                if not s or s.startswith(("#", "```", ">", "|")) or LIST_RE.match(l) or re.match(r"^-{3,}$", s):
                    break
                para.append(s)
                i += 1
            text = inline(" ".join(para))
            # A paragraph that is only an image becomes a figure; a following
            # *italic* line in the same paragraph becomes its caption.
            fig = re.match(r'^(<img [^>]+>)\s*(?:<em>(.*)</em>)?$', text)
            if fig:
                caption = f"<figcaption>{fig.group(2)}</figcaption>" if fig.group(2) else ""
                out.append(f'<figure class="shot-figure">{fig.group(1)}{caption}</figure>')
            else:
                out.append("<p>" + text + "</p>")
        return "\n".join(out)

    def table(self, rows: list[str]) -> str:
        def cells(row: str) -> list[str]:
            row = row.replace("\\|", "\x02")
            parts = row.strip().strip("|").split("|")
            return [p.strip().replace("\x02", "|") for p in parts]

        head = cells(rows[0])
        body = [cells(r) for r in rows[2:]]
        th = "".join(f"<th>{inline(c)}</th>" for c in head)
        trs = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
        return f"<table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>"

    def list_block(self, lines: list[str], i: int) -> tuple[str, int]:
        first = LIST_RE.match(lines[i])
        base = len(first.group(1))
        ordered = first.group(2)[0].isdigit()
        items: list[str] = []
        while i < len(lines):
            m = LIST_RE.match(lines[i])
            if not m or len(m.group(1)) != base:
                if m and len(m.group(1)) < base:
                    break
                if not lines[i].strip():
                    # blank line: continue only if the list goes on
                    j = i + 1
                    while j < len(lines) and not lines[j].strip():
                        j += 1
                    if j < len(lines) and (indent_of(lines[j]) > base or (LIST_RE.match(lines[j]) and len(LIST_RE.match(lines[j]).group(1)) == base)):
                        i = j
                        continue
                    break
                break
            content_indent = len(m.group(1)) + len(m.group(2)) + 1
            body = [m.group(3)]
            i += 1
            while i < len(lines):
                l = lines[i]
                if not l.strip():
                    j = i + 1
                    while j < len(lines) and not lines[j].strip():
                        j += 1
                    if j < len(lines) and indent_of(lines[j]) >= content_indent:
                        body.append("")
                        i += 1
                        continue
                    break
                if indent_of(l) >= min(content_indent, base + 2) and not (LIST_RE.match(l) and len(LIST_RE.match(l).group(1)) <= base):
                    body.append(l[min(indent_of(l), content_indent):] if indent_of(l) >= content_indent else l.strip())
                    i += 1
                    continue
                break
            inner = self.blocks(body)
            # Tight items: drop the <p> wrapper of a lone first paragraph.
            inner = re.sub(r"^<p>(.*?)</p>", r"\1", inner, count=1, flags=re.S)
            items.append(f"<li>{inner}</li>")
        tag = "ol" if ordered else "ul"
        return f"<{tag}>" + "".join(items) + f"</{tag}>", i


# ---------------------------------------------------------------------------
# Page template
# ---------------------------------------------------------------------------

def topbar(root: str, active: str) -> str:
    def nav(href: str, label: str, key: str) -> str:
        cls = ' class="active"' if key == active else ""
        return f'<a href="{root}{href}"{cls}>{label}</a>'

    return f"""
<header class="topbar">
  <a class="brand" href="{root}index.html"><img src="{root}assets/icon.png" alt=""> KineticUI <span class="ver">v{SITE['version']}</span></a>
  <button class="menu-toggle" type="button" aria-label="Menu">☰</button>
  <nav class="topnav">
    {nav('docs/getting-started.html', 'Getting started', 'start')}
    {nav('docs/index.html', 'Docs', 'docs')}
    {nav('docs/exporting.html', 'API', 'api')}
    {nav('changelog.html', 'Changelog', 'changelog')}
    <a href="{SITE['discord']}">Discord</a>
    <a class="btn primary" href="{SITE['store']}">Get the plugin</a>
  </nav>
</header>"""


def footer(root: str) -> str:
    return f"""
<footer class="site-footer">
  <div><a href="{root}index.html">Home</a> <a href="{root}docs/index.html">Docs</a> <a href="{root}changelog.html">Changelog</a> <a href="{SITE['store']}">Creator Store</a> <a href="{SITE['discord']}">Discord</a></div>
  <p>KineticUI v{SITE['version']} · A keyframe animator for Roblox GUI · Not affiliated with Roblox Corporation.</p>
</footer>"""


def head(title: str, root: str, description: str) -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:image" content="{root}assets/icon.png">
<meta name="theme-color" content="#00a2ff">
<link rel="icon" type="image/png" href="{root}assets/icon.png">
<link rel="stylesheet" href="{root}assets/style.css">
<link rel="stylesheet" href="{root}assets/pygments.css">
</head>"""


def doc_page(md_path: Path, out_path: Path, root: str, current: str, active_top: str) -> None:
    doc = Doc()
    lines = md_path.read_text(encoding="utf-8").splitlines()
    # Drop the "← Back" footer links; the sidebar and pager replace them.
    lines = [l for l in lines if not re.match(r"^\[←", l.strip())]
    body = doc.blocks(lines)

    side = []
    for md, label in PAGES:
        href = f"{root}docs/{out_name(md)}"
        cls = ' class="active"' if md == current else ""
        side.append(f'<li><a href="{href}"{cls}>{label}</a></li>')
    sidebar = (
        '<aside class="sidebar"><h4>Documentation</h4><ol>' + "".join(side) + "</ol>"
        f'<div class="side-links"><h4>More</h4><ol>'
        f'<li><a href="{root}changelog.html"{" class=\"active\"" if current == "CHANGELOG" else ""}>Changelog</a></li>'
        f'<li><a href="{SITE["store"]}">Creator Store ↗</a></li>'
        f'<li><a href="{SITE["discord"]}">Discord ↗</a></li></ol></div></aside>'
    )

    toc_items = "".join(
        f'<li class="{"sub" if lvl == 3 else ""}"><a href="#{hid}">{text}</a></li>'
        for lvl, hid, text in doc.headings
    )
    toc = f'<aside class="toc"><h4>On this page</h4><ul>{toc_items}</ul></aside>' if doc.headings else '<aside class="toc"></aside>'

    # Previous / next
    pager = ""
    names = [p[0] for p in PAGES]
    if current in names:
        idx = names.index(current)
        prev_html = next_html = "<span></span>"
        if idx > 0:
            md, label = PAGES[idx - 1]
            prev_html = f'<a class="prev" href="{root}docs/{out_name(md)}"><small>Previous</small>← {label}</a>'
        if idx + 1 < len(PAGES):
            md, label = PAGES[idx + 1]
            next_html = f'<a class="next" href="{root}docs/{out_name(md)}"><small>Next</small>{label} →</a>'
        pager = f'<nav class="pager">{prev_html}{next_html}</nav>'

    plain_title = html.unescape(doc.title)  # head() escapes it once
    title = f"{plain_title} · KineticUI" if plain_title and plain_title != "KineticUI" else "KineticUI documentation"
    page = f"""{head(title, root, SITE['description'])}
<body>
{topbar(root, active_top)}
<div class="layout">
{sidebar}
<main class="content">
<button class="btn doc-menu-btn" type="button">☰ Documentation menu</button>
<article>
{body}
</article>
{pager}
</main>
{toc}
</div>
{footer(root)}
<script src="{root}assets/site.js"></script>
</body>
</html>
"""
    out_path.write_text(page, encoding="utf-8")


# ---------------------------------------------------------------------------
# Landing page
# ---------------------------------------------------------------------------

FEATURES = [
    ("Timeline & auto-key", "Move your GUI in the viewport and keys appear. Summary rows, markers and no length limit."),
    ("Graph editor", "Value curves with custom bezier handles. Zoom time and values separately, like Blender."),
    ("Motion paths", "See where things travel, right over your GUI. Drag points to reshape the path."),
    ("Blender shortcuts", "G to grab, S to scale, I to key, T for easing, Shift+D to duplicate, B to box select."),
    ("Key tools", "Reverse, mirror (bounce back), repeat (loop), stagger and stretch the selected keys."),
    ("Modifiers & particles", "Animate UIStroke, UIGradient, UICorner, UIScale and UI Particles with a full emitter editor."),
    ("Typewriter & multi-edit", "One-click typewriter text. Pick several objects and edit them all at once."),
    ("Two kinds of export", "A tiny runtime with loop, speed, reverse, ping-pong and relative playback, or plain TweenService code."),
    ("Safe by default", "Previewing never changes your GUI for good. Autosave backups and recovery are built in."),
]


def landing(doc_cards: str) -> str:
    feats = "".join(f'<div class="card"><div class="ic"></div><h3>{t}</h3><p>{d}</p></div>' for t, d in FEATURES)
    play = code_block(
        """local Anim = require(game.ReplicatedStorage.PopIn)
local gui = game.Players.LocalPlayer.PlayerGui:WaitForChild("ScreenGui")

-- play it once…
Anim.Play(gui)

-- …or loop it at double speed, or play it on a list of cards
Anim.Play(gui, { Looped = true, Speed = 2 })
Anim.PlayBatch({ card1, card2, card3 }, { Stagger = 0.06 })""",
        "lua",
    )
    return f"""{head("KineticUI · Keyframe animator for Roblox GUI", "", SITE['description'])}
<body>
{topbar("", "")}
<section class="hero">
  <img class="logo" src="assets/icon.png" alt="KineticUI icon">
  <h1><span>KineticUI</span></h1>
  <p class="tagline">A keyframe animator for Roblox GUI. Animate on a timeline in Studio, then play it in your game with one line of code.</p>
  <div class="actions">
    <a class="btn primary" href="{SITE['store']}">Get it on the Creator Store</a>
    <a class="btn" href="docs/getting-started.html">Read the docs</a>
  </div>
  <p class="meta">v{SITE['version']} · Roblox Studio plugin · <a href="{SITE['discord']}">Join the Discord</a></p>
</section>
<div class="shot"><div class="frame"><div class="bar"><i></i><i></i><i></i></div><img src="assets/screens/motion-path.webp" alt="KineticUI: a motion path drawn over a Frame in the Roblox Studio viewport, next to the timeline"></div></div>

<section class="section">
  <h2>Everything you need to animate UI</h2>
  <p class="lead">Built for Roblox GUI from the ground up, with the tools animators know.</p>
  <div class="grid features">{feats}</div>
</section>

<section class="section tour">
  <div class="split">
    <div>
      <h2>A real graph editor</h2>
      <p>Every property as a curve. Drag keys, pull bezier handles for custom easing, and zoom time and values separately, just like Blender.</p>
      <ul>
        <li>Per-axis curves for Position, Size and colors</li>
        <li>Bezier presets, or shape your own</li>
        <li>Normalize to compare very different values</li>
      </ul>
      <p><a href="docs/graph-editor.html">Graph editor guide →</a></p>
    </div>
    <div><img src="assets/screens/graph-editor.png" alt="The KineticUI graph editor" loading="lazy"></div>
  </div>
  <div class="split flip">
    <div>
      <h2>Make it yours</h2>
      <p>Seven built-in themes, your own themes made from simple color attributes, and theme packs you can share or sell as DLC. Pick a font that suits you.</p>
      <p><a href="docs/themes.html">Themes &amp; fonts →</a></p>
    </div>
    <div><img src="assets/screens/themes.png" alt="The KineticUI theme gallery" loading="lazy"></div>
  </div>
  <div class="split">
    <div>
      <h2>Home for every animation</h2>
      <p>All your animations saved in the place, with search, details and one-click new animations. Automatic backups mean you never lose work.</p>
      <p><a href="docs/interface.html">Tour the interface →</a></p>
    </div>
    <div><img src="assets/screens/home.png" alt="The KineticUI Home screen" loading="lazy"></div>
  </div>
</section>

<section class="section">
  <div class="split">
    <div>
      <h2>One line to play it</h2>
      <p>Export your animation as a ModuleScript with a tiny built-in player. No dependencies, works on any copy of your GUI.</p>
      <ul>
        <li>Loop, speed, reverse, ping-pong, delay</li>
        <li><b>Relative</b>: one "pop" animation for every button</li>
        <li>Markers fire events you can listen to</li>
        <li>Or export plain TweenService code instead</li>
      </ul>
      <p><a href="docs/exporting.html">Runtime API reference →</a></p>
    </div>
    <div>{play}</div>
  </div>
</section>

<section class="section">
  <h2>Documentation</h2>
  <p class="lead">From your first keyframe to the runtime API.</p>
  <div class="grid">{doc_cards}</div>
</section>

<section class="cta">
  <h2>Start animating</h2>
  <p>Free on the Roblox Creator Store. Questions, ideas and updates on Discord.</p>
  <div class="hero actions" style="padding:0;background:none"><a class="btn primary" href="{SITE['store']}">Get the plugin</a> <a class="btn" href="{SITE['discord']}">Join the Discord</a></div>
</section>
{footer("")}
<script src="assets/site.js"></script>
</body>
</html>
"""


DOC_BLURBS = {
    "getting-started.md": "Install, make your first animation and play it in game.",
    "interface.md": "The Home screen, timeline, tree, toolbar and window modes.",
    "animating.md": "Keys, easing, properties, markers, key tools and typewriter.",
    "graph-editor.md": "Curves, bezier handles and Blender-style zooming.",
    "motion-paths.md": "See and drag movement right in the viewport.",
    "particles.md": "The UI particles editor, presets and burst tracks.",
    "exporting.md": "Play(), options, controllers and TweenService export.",
    "shortcuts.md": "Every key and mouse action on one page.",
    "themes.md": "Built-in themes, fonts and making your own.",
    "settings.md": "Settings, saves, recovery backups and updates.",
    "troubleshooting.md": "Common problems and how to fix them.",
}


def main() -> None:
    if HAVE_PYGMENTS:
        css = HtmlFormatter(style="github-dark").get_style_defs(".highlight")
        css += "\n.highlight { background: transparent !important; }\n.highlight .w { color: inherit; }\n"
        (ROOT / "assets" / "pygments.css").write_text(css, encoding="utf-8")
    else:
        (ROOT / "assets" / "pygments.css").write_text("/* pygments not installed */\n", encoding="utf-8")

    for md, _ in PAGES:
        doc_page(DOCS / md, DOCS / out_name(md), "../", md, "start" if md == "getting-started.md" else "api" if md == "exporting.md" else "docs")
        print("built docs/" + out_name(md))

    doc_page(ROOT / "CHANGELOG.md", ROOT / "changelog.html", "", "CHANGELOG", "changelog")
    print("built changelog.html")

    cards = "".join(
        f'<a class="card" href="docs/{out_name(md)}"><h3>{label}</h3><p>{DOC_BLURBS.get(md, "")}</p></a>'
        for md, label in PAGES
        if md != "README.md"
    )
    (ROOT / "index.html").write_text(landing(cards), encoding="utf-8")
    print("built index.html")


if __name__ == "__main__":
    main()
