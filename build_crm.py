"""Check CRM style sheets + prompts and build crm/titles.js (style names).

Usage:
  python build_crm.py --export          # write crm/source/NNN.txt (title, desc, original prompt) for style authors
  python build_crm.py --check 003 004   # lint only these ids
  python build_crm.py                   # lint all 100, then write crm/titles.js
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CRM = ROOT / "crm"
STYLES = json.loads((ROOT / "data" / "styles.json").read_text(encoding="utf-8"))


def lint(sid):
    problems = []
    css_path, prompt_path = CRM / "styles" / f"{sid}.css", CRM / "prompts" / f"{sid}.md"
    if not css_path.exists():
        problems.append("css missing")
    else:
        css = css_path.read_text(encoding="utf-8")
        body = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
        if len(body.strip().splitlines()) < 40:
            problems.append("css under 40 lines — tokens only?")
        if ":root" not in body:
            problems.append("no :root token block")
        if body.count("{") != body.count("}"):
            problems.append(f"unbalanced braces {body.count('{')}/{body.count('}')}")
        if "@import" in body:
            problems.append("@import not allowed")
        external = [u for u in re.findall(r"url\(\s*['\"]?([^'\")]+)", body) if not u.startswith(("data:", "#", "%23"))]  # %23 = "#" fragment ref inside a data: SVG
        if external:
            problems.append(f"external url(): {external[0][:60]}")
        if not re.search(r"\.fx\b|\.fx-(a|b|c|over)\b", body):
            problems.append("fx layers unused")
    if not prompt_path.exists():
        problems.append("prompt missing")
    else:
        text = prompt_path.read_text(encoding="utf-8")
        words = len(text.split())
        if not 330 <= words <= 800:
            problems.append(f"prompt {words} words (want 380–650)")
        for needle in ("Dashboard", "Customers", "Pipeline", "Northwind"):
            if needle not in text:
                problems.append(f"prompt lacks '{needle}'")
        if not re.search(r"#[0-9a-fA-F]{3,8}\b", text):
            problems.append("prompt has no hex colours")
    return problems


def export_sources():
    out = CRM / "source"
    out.mkdir(parents=True, exist_ok=True)
    for s in STYLES:
        (out / f"{s['id']}.txt").write_text(
            f"# {s['id']} · {s['title']}\n\n## Description\n{s['desc']}\n\n## Original prompt\n{s['prompt']}\n", encoding="utf-8")
    print(f"exported {len(STYLES)} source files to {out}")


def main():
    args = sys.argv[1:]
    if "--export" in args:
        return export_sources()
    check_only = "--check" in args
    ids = [a for a in args if re.fullmatch(r"\d{3}", a)] or [s["id"] for s in STYLES]
    bad = 0
    for sid in ids:
        problems = lint(sid)
        if problems:
            bad += 1
            print(f"{sid}: " + "; ".join(problems))
    print(f"{len(ids) - bad}/{len(ids)} ok")
    if bad:
        sys.exit(1)
    if not check_only:
        zh = json.loads((ROOT / "data" / "titles_zh.json").read_text(encoding="utf-8"))
        assert set(zh) == {s["id"] for s in STYLES}, "data/titles_zh.json must cover every id"
        titles = [{"id": s["id"], "title": zh[s["id"]], "en": s["title"]} for s in STYLES]
        (CRM / "titles.js").write_text(
            "window.STYLES = " + json.dumps(titles, ensure_ascii=False) + ";\n", encoding="utf-8")
        print("wrote crm/titles.js (style names for the switcher and index.html)")


if __name__ == "__main__":
    main()
