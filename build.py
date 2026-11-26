#!/usr/bin/env python3
"""Builds the public site (GitHub Pages) from ../privacy_policy.md: the part between the first and second `---` lines becomes mindtheegg/privacy/index.html.
    python3 build.py        # refuses while a [PLACEHOLDER] is left in the public part
"""
import html, os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
parts = open(os.path.join(here, "..", "privacy_policy.md"), encoding="utf-8").read().split("\n---\n")
body = parts[1].strip()
left = re.findall(r"\[[A-Z ]{4,}\]", body)
if left:
    sys.exit("still to fill in: " + ", ".join(sorted(set(left))))

def inline(s: str) -> str:
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(https?://[^\s<]+[^\s<.,)])", r'<a href="\1">\1</a>', s)
    return re.sub(r"([\w.+-]+@[\w-]+\.[\w.]+)", r'<a href="mailto:\1">\1</a>', s)

out, in_list = [], False
for line in body.split("\n"):
    if line.startswith("- "):
        if not in_list:
            out.append("<ul>"); in_list = True
        out.append("<li>%s</li>" % inline(line[2:]))
        continue
    if in_list:
        out.append("</ul>"); in_list = False
    if line.startswith("## "):
        out.append("<h2>%s</h2>" % inline(line[3:]))
    elif line.strip():
        out.append("<p>%s</p>" % inline(line))
if in_list:
    out.append("</ul>")

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<style>body{font:17px/1.6 -apple-system,Segoe UI,Roboto,sans-serif;max-width:720px;margin:0 auto;padding:24px 16px 64px;color:#1c2333;background:#fff}
h1{font-size:28px;margin:24px 0 8px}h2{font-size:20px;margin:32px 0 8px}a{color:#1658c5}p,li{margin:8px 0}
@media(prefers-color-scheme:dark){body{background:#12151c;color:#e6e9f0}a{color:#7fb0ff}}</style></head>
<body>%s</body></html>
"""
open(os.path.join(here, "mindtheegg", "privacy", "index.html"), "w", encoding="utf-8").write(PAGE % ("Mind the Egg: Privacy Policy", "<h1>Mind the Egg: Privacy Policy</h1>\n" + "\n".join(out)))
print("site built")
