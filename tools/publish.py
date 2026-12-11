#!/usr/bin/env python3
"""Publie l'appli Railly sur un canal.

    python3 tools/publish.py beta     src/app.html  -> web/beta/index.html + docs/beta/index.html
    python3 tools/publish.py stable   web/beta/index.html (version testée) -> web/index.html + docs/app/index.html

Le canal bêta sert aux tests ; « stable » diffuse à tout le monde la version bêta validée.
L'APK télécharge web/index.html (stable) ou web/beta/index.html (bêta) selon son réglage.
Les copies du site (docs/) reçoivent en plus l'icône et le manifeste pour l'écran d'accueil.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEAD_EXTRA = (
    '<link rel="apple-touch-icon" href="../icon-180.png">\n'
    '<link rel="manifest" href="../manifest.webmanifest">\n'
    '<meta name="apple-mobile-web-app-capable" content="yes">\n'
    '<meta name="mobile-web-app-capable" content="yes">\n'
    '<meta name="apple-mobile-web-app-title" content="Railly">\n'
    '<meta name="theme-color" content="#0d0d1a">\n'
)


def set_channel(html: str, channel: str) -> str:
    out, n = re.subn(r"const CHANNEL='[a-z]+';", f"const CHANNEL='{channel}';", html, count=1)
    if n != 1:
        sys.exit("Repère CHANNEL introuvable dans la page.")
    return out


def check(html: str) -> None:
    ok = (html.startswith("<!DOCTYPE html>") and 'name="train-manager-page"' in html
          and "<title>Trains NMSL</title>" in html and "AndroidBridge" in html and html.strip().endswith("</html>"))
    if not ok:
        sys.exit("Page refusée : les repères attendus par les APK sont absents.")


def write(path: Path, html: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding="utf-8")
    print("écrit", path.relative_to(ROOT))


def main() -> None:
    if len(sys.argv) != 2 or sys.argv[1] not in ("beta", "stable"):
        sys.exit(__doc__)
    channel = sys.argv[1]
    src = ROOT / ("src/app.html" if channel == "beta" else "web/beta/index.html")
    html = set_channel(src.read_text(encoding="utf-8"), channel)
    check(html)
    site = html.replace("</title>", "</title>\n" + HEAD_EXTRA, 1)
    if channel == "beta":
        write(ROOT / "web/beta/index.html", html)
        write(ROOT / "docs/beta/index.html", site)
    else:
        write(ROOT / "web/index.html", html)
        write(ROOT / "docs/app/index.html", site)


if __name__ == "__main__":
    main()
