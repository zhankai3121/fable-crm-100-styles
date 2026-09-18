"""Screenshot CRM style previews with headless Edge/Chrome.

Usage:
  python shots.py                 # every style that has crm/styles/NNN.css, dashboard view
  python shots.py 001 002         # only these ids
  python shots.py --view pipeline 001
Outputs crm/thumbs/NNN.jpg (or NNN-<view>.jpg for non-dashboard views).
Requires Pillow for PNG -> JPG downscale; without it the raw PNG is kept.
"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "crm" / "thumbs"
BROWSERS = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
]

try:
    from PIL import Image
except ImportError:
    Image = None


def shoot(browser, sid, view):
    name = sid if view == "dashboard" else f"{sid}-{view}"
    png = OUT / f"{name}.png"
    url = (ROOT / "crm" / "crm.html").as_uri() + f"?s={sid}&embed=1#{view}"
    subprocess.run(
        [browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=1440,900",
         "--virtual-time-budget=3000", f"--user-data-dir={OUT / ('.profile-' + name)}",
         f"--screenshot={png}", url],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90, check=False,
    )
    if not png.exists():
        return f"{name}: no screenshot"
    if Image:
        with Image.open(png) as im:
            im.convert("RGB").resize((960, 600), Image.LANCZOS).save(OUT / f"{name}.jpg", quality=82)
        png.unlink()
    return None


def main():
    args = sys.argv[1:]
    view = "dashboard"
    if "--view" in args:
        i = args.index("--view")
        view = args[i + 1]
        del args[i:i + 2]
    ids = args or sorted(p.stem for p in (ROOT / "crm" / "styles").glob("[0-9][0-9][0-9].css"))
    browser = next((b for b in BROWSERS if Path(b).exists()), None)
    if not browser:
        sys.exit("no Edge/Chrome found")
    OUT.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(4) as pool:
        errors = [e for e in pool.map(lambda s: shoot(browser, s, view), ids) if e]
    # per-shot browser profiles are throwaway
    import shutil
    for sid in ids:  # only our own: other shots.py runs may be in flight
        shutil.rmtree(OUT / f".profile-{sid if view == 'dashboard' else sid + '-' + view}", ignore_errors=True)
    for e in errors:
        print("FAILED", e, file=sys.stderr)
    print(f"{len(ids) - len(errors)}/{len(ids)} shots ({view}){'' if Image else ' — Pillow missing, kept PNG'}")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
