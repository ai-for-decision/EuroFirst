"""Build index.html (a standalone page for GitHub Pages) from src/planner.html.

src/planner.html is written as a page fragment (title, styles, body content, script).
This wraps it in a full HTML document. Run:  python3 build.py
"""
from pathlib import Path

root = Path(__file__).parent
src = (root / "src" / "planner.html").read_text(encoding="utf-8")
cut = src.index("</style>") + len("</style>")
head, body = src[:cut], src[cut:]
head = head.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', "")
base = (
    "<style>"
    ":root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}"
    "body{margin:0}img{max-width:100%}[hidden]{display:none!important}"
    "</style>"
)
icon = (
    "<link rel=\"icon\" href=\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
    "%3Crect width='64' height='64' rx='14' fill='%231c6a5b'/%3E%3Cpath d='M14 44l12-22 8 12 6-8 10 18z' fill='%23fff'/%3E%3C/svg%3E\">"
)
doc = (
    "<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
    "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1, viewport-fit=cover\">\n"
    "<meta name=\"description\" content=\"Interactive first-trip Europe planner: months, trips, day-by-day itineraries, veg food, transport, budget and visa.\">\n"
    + icon + "\n" + base + "\n" + head + "\n</head>\n<body>\n" + body + "\n</body>\n</html>\n"
)
(root / "index.html").write_text(doc, encoding="utf-8")
print("wrote index.html", len(doc), "bytes")
