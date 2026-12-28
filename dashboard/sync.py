"""Regenerate tutorials.js from the repo's README, then the single-file copy to share.

Run: python3 dashboard/sync.py"""
import json, re
from pathlib import Path

here = Path(__file__).resolve().parent
rows, cat = [], None
for line in (here.parent / "README.md").read_text(encoding="utf-8").splitlines():
    head = re.match(r"#### (?:Build your own `(.+)`|(Uncategorized))", line)
    if head:
        cat = head[1] or head[2]
        continue
    if line.startswith("## "):
        cat = None
    item = re.match(r"\s*\* \[(.*)\]\((\S+?)\)\s*(.*)$", line) if cat else None
    if not item:
        continue
    text, url, tag = item.groups()
    m = re.match(r"\*\*(.+?)\*\*:?\s*(.*)$", text)
    lang, title = (m[1].rstrip(":"), m[2]) if m else ("(any)", text)
    rows.append({"c": cat, "l": lang.strip(), "t": title.strip().strip("_").strip(), "u": url,
                 "k": tag.strip().strip("[]")})
out = ",\n".join(json.dumps(r, ensure_ascii=False) for r in rows)
(here / "tutorials.js").write_text(f"// Generated from README.md by sync.py. Do not edit.\nwindow.TUTORIALS = [\n{out}\n];\n", encoding="utf-8")
print(len(rows), "tutorials")

page = (here / "index.html").read_text(encoding="utf-8")
for name in ("tutorials.js", "content.js"):
    tag = f'<script src="{name}"></script>'
    assert page.count(tag) == 1, tag
    code = (here / name).read_text(encoding="utf-8").replace("</script", "<\\/script")
    page = page.replace(tag, f"<script>\n{code}</script>")
(here / "build-your-own-x.html").write_text(page, encoding="utf-8")
print("build-your-own-x.html", len(page) // 1024, "KB")
