"""Render the guide Markdown (docs/guide_*.md) to a standalone HTML page for preview and PDF.

Only the subset the guides use: headings, paragraphs, lists (one nesting level via indent), tables,
images, links, bold, inline code, blockquotes, horizontal rules. Stdlib only (pip is blocked here).

python -I tools/guide_html.py docs/guide_ru.md docs/_build/guide_ru.html
"""
import html
import io
import os
import re
import sys

CSS = """
:root { --fg:#1d1d1b; --mute:#5f5e5a; --line:#dedbd4; --bg:#ffffff; --code:#f3f1ec; --acc:#b4470f; }
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--fg); font: 15px/1.55 "Segoe UI", system-ui, sans-serif; }
main { max-width: 900px; margin: 0 auto; padding: 32px 24px 64px; }
h1 { font-size: 30px; margin: 0 0 12px; }
h2 { font-size: 22px; margin: 40px 0 12px; padding-top: 12px; border-top: 1px solid var(--line); page-break-after: avoid; }
h3 { font-size: 17px; margin: 24px 0 8px; page-break-after: avoid; }
p, ul, ol, table, blockquote { margin: 0 0 12px; }
ul, ol { padding-left: 24px; }
li { margin: 3px 0; }
a { color: var(--acc); text-decoration: none; }
code { background: var(--code); padding: 1px 5px; border-radius: 4px; font: 13px Consolas, monospace; }
table { border-collapse: collapse; width: 100%; font-size: 14px; page-break-inside: avoid; }
th, td { border: 1px solid var(--line); padding: 6px 9px; text-align: left; vertical-align: top; }
th { background: var(--code); }
blockquote { border-left: 3px solid var(--acc); padding: 6px 14px; color: var(--mute); background: #faf8f4; }
img { display: block; max-width: 100%; margin: 10px auto 16px; border: 1px solid var(--line); border-radius: 6px; page-break-inside: avoid; }
hr { border: 0; border-top: 1px solid var(--line); margin: 24px 0; }
@page { margin: 14mm 14mm 16mm; }
@media print {
  /* 30.11.2026: no forced page per section and no huge unsplittable blocks — they left half-empty pages */
  body { font-size: 12px; } main { padding: 0; max-width: none; }
  h2 { break-before: auto; margin-top: 22px; } h2, h3 { break-after: avoid; }
  img { max-height: 115mm; width: auto; break-inside: avoid; }
  table { break-inside: auto; } tr { break-inside: avoid; }
  p, li { orphans: 2; widows: 2; }
  a { color: var(--fg); }
}
"""


def slug(text):
    # GitHub-style anchor: lower case, drop punctuation, spaces -> '-'
    t = re.sub(r"<[^>]+>", "", text).strip().lower()
    t = re.sub(r"[^\w\- ]", "", t, flags=re.UNICODE)
    return t.replace(" ", "-")


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", lambda m: "<code>%s</code>" % m.group(1), s)
    s = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", r'<img src="\2" alt="\1">', s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    return s


def fix_links(s, img_prefix):
    s = re.sub(r'src="img/', 'src="%simg/' % img_prefix, s)
    s = re.sub(r'href="(guide_\w+)\.md"', r'href="\1.html"', s)
    s = re.sub(r'href="\.\./README\.md"', 'href="https://github.com/TRUESTALKERyt/cinema-studio-release#readme"', s)
    return s


def render(md):
    out, para, lst, tbl, quote = [], [], None, [], []

    def flush():
        nonlocal para, lst, tbl, quote
        if para:
            out.append("<p>%s</p>" % " ".join(inline(x) for x in para))
            para = []
        if lst:
            tag = lst[0]
            out.append("<%s>%s</%s>" % (tag, "".join("<li>%s</li>" % x for x in lst[1]), tag))
            lst = None
        if tbl:
            rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in tbl if not re.match(r"^\s*\|[\s\-:|]+\|\s*$", r)]
            head, body = rows[0], rows[1:]
            out.append("<table><tr>%s</tr>%s</table>" % (
                "".join("<th>%s</th>" % inline(c) for c in head),
                "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % inline(c) for c in r) for r in body)))
            tbl = []
        if quote:
            out.append("<blockquote>%s</blockquote>" % " ".join(inline(x) for x in quote))
            quote = []

    for raw in md.split("\n"):
        line = raw.rstrip()
        if not line.strip():
            if lst is not None:
                continue  # blank lines inside a list keep the list open
            flush()
            continue
        m = re.match(r"^(#{1,3}) (.*)$", line)
        if m:
            flush()
            n, text = len(m.group(1)), m.group(2)
            out.append('<h%d id="%s">%s</h%d>' % (n, slug(text), inline(text), n))
            continue
        if line.strip() == "---":
            flush()
            out.append("<hr>")
            continue
        if line.startswith("|"):
            if not tbl:
                flush()
            tbl.append(line)
            continue
        if line.startswith(">"):
            if not quote:
                flush()
            quote.append(line.lstrip("> "))
            continue
        m = re.match(r"^(\d+)\. (.*)$", line) or re.match(r"^- (.*)$", line)
        if m:
            tag = "ol" if line[0].isdigit() else "ul"
            if lst is None or lst[0] != tag:
                flush()
                lst = (tag, [])
            lst[1].append(inline(m.group(m.lastindex)))
            continue
        if lst is not None and raw.startswith("   "):
            # indented continuation of the last list item (text or an image)
            lst[1][-1] += "<br>" + inline(line.strip())
            continue
        if lst is not None:
            flush()
        para.append(line)
    flush()
    return "\n".join(out)


def main():
    src, dst = sys.argv[1], sys.argv[2]
    md = io.open(src, encoding="utf-8").read()
    title = re.search(r"^# (.*)$", md, re.M).group(1)
    lang = "ru" if "_ru" in os.path.basename(src) else "en"
    rel = os.path.relpath(os.path.dirname(os.path.abspath(src)), os.path.dirname(os.path.abspath(dst)))
    prefix = "" if rel == "." else rel.replace(os.sep, "/") + "/"
    body = fix_links(render(md), prefix)
    page = ('<!doctype html><html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            "<title>%s</title><style>%s</style></head><body><main>%s</main></body></html>") % (lang, html.escape(title), CSS, body)
    os.makedirs(os.path.dirname(os.path.abspath(dst)), exist_ok=True)
    io.open(dst, "w", encoding="utf-8").write(page)
    print("ok", dst)


if __name__ == "__main__":
    main()
