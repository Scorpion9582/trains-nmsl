#!/usr/bin/env python3
"""Traductions de l'appli Railly.

    python3 tools/i18n.py extract   # liste les textes français à traduire -> i18n/keys.json
    python3 tools/i18n.py build     # injecte i18n/<langue>.json dans src/app.html
    python3 tools/i18n.py check     # textes manquants par langue

Le français est la langue source : chaque texte français sert de clé.
i18n/<langue>.json = {"texte français": "traduction", ...}
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "src" / "app.html"
DIR = ROOT / "i18n"
LANGS = ["en", "es", "de", "it", "pt"]
START, END = "/*I18N-START*/", "/*I18N-END*/"


def js_part(s):
    i = s.rfind("<script>")
    return s[i:s.index("</script>", i)]


IGNORE = [r".*\.(html|csv|ics|png|json)$", r"^(application|image|text)/.*", r"^(var|rgba?)\(.*", r".*:\d.*px.*|^font-size.*|^margin.*|^grid-.*",
          r"^[a-z]{2}-[A-Z]{2}$", r"^nmsl/.*", r"^(bar v|ed rep|mini dan|role r[cv]|rep:|px serif|data:image/webp|mailto:|ly|Rail|Railly|Railly –|Scorpion9582|Claude|Last War|OK|Logo|Tag|NMSL|Signal|Halloween|Version|Mode|Enter|Escape|BÊTA)$",
          r"^(Français|English|Español|Deutsch|Italiano|Português)$", r".*@.*\.com$", r"^(Page|Système|Stockage|Membres|Langue|Écran|Version|Appli Android) :$",
          r"^Railly – infos techniques$", r"^synchronisé$", r".*caractères maximum.*", r"^; tag = .*", r"^du jeu mobile.*", r"^une affiche de planning pour l$",
          r"^Tu crées le thème visuel.*", r"^».*", r"^de joueurs$", r"^· appli Android$", r"^Railly – Alliance Train Manager$", r"^<a href=\"#planning\".*", r".*\|\|.*", r"^[a-z]\.[a-z]+$", r".*\)\.\w+.*", r"(?s).*\n.*"]


def call_keys(js):
    """Premier argument littéral des appels T(), F() et TX() (y compris les deux branches d'un ternaire)."""
    keys = set()
    for m in re.finditer(r"(?<![\w$.])(?:T|F|TX)\(", js):
        i, depth, j = m.end(), 1, m.end()
        quote = None
        while j < len(js) and depth:
            ch = js[j]
            if quote:
                if ch == "\\": j += 1
                elif ch == quote: quote = None
            elif ch in "'\"`": quote = ch
            elif ch in "([{": depth += 1
            elif ch in ")]}": depth -= 1
            elif ch == "," and depth == 1: break
            j += 1
        arg = js[i:j]
        for lm in re.finditer(r"'((?:\\.|[^'\\])*)'", arg):
            v = lm.group(1).replace("\\'", "'").replace("\\n", "\n")
            if re.search(r"[A-Za-zÀ-ÿ]{2}", v): keys.add(v)
    return keys


EXTRA = ["conducteur", "actif", "figé", "modifié", "Membre", "Thème", "Du", "Au", "Actif", "Motif", "(page en anglais)", "Tour non effectué, à redonner plus tard", "La place reste vide ce jour-là. Le membre retrouve un tour au même rôle après les 7 prochains jours : le planning et la vignette déjà annoncés ne changent pas."]


def code_keys(s):
    js = js_part(s)
    i, j = js.find(START), js.find(END)
    if i >= 0 and j > i:
        js = js[:i] + js[j:]
    js = re.sub(r"data:image/[a-z]+;base64,[A-Za-z0-9+/=]+", "", js)
    out = set()
    # littéraux '...' et "..."
    for m in re.finditer(r"'((?:\\.|[^'\\\n])*)'|\"((?:\\.|[^\"\\\n])*)\"", js):
        v = (m.group(1) if m.group(1) is not None else m.group(2))
        v = v.replace("\\'", "'").replace('\\"', '"').replace("\\n", "\n")
        for part in re.split(r"<[^>]+>", v):
            out.add(part)
    # morceaux de gabarits `...`
    for m in re.finditer(r"`((?:\\.|[^`\\])*)`", js, re.S):
        body = re.sub(r"\$\{(?:[^{}]|\{[^{}]*\})*\}", "\u0000", m.group(1))
        for part in re.split(r"<[^>]+>|\u0000", body):
            out.add(part.replace("\\'", "'"))
    # textes HTML dans les gabarits, y compris imbriqués : >texte<
    for m in re.finditer(r">([^<>`$\"{};=\n\r(]{2,}?)<", js):
        out.add(m.group(1).replace("\\'", "'"))
    keys = call_keys(js) | set(EXTRA)
    for v in out:
        t = v.strip()
        if len(t) < 2 or not re.search(r"[a-zA-ZÀ-ÿ]", t):
            continue
        if re.fullmatch(r"[A-Z0-9:;_\-]+|[A-Z][a-z]+[A-Z]\w*|H\d|[A-Z]{2,}|\d+ \d+px.*|.*sans-serif.*|.*Barlow.*|M\d.*", t) or "'+" in t or t.startswith("${"):
            continue
        if "<" in t:
            continue
        if re.search(r"[;{}=<>]|=>|\(\)|^[#.\[]|^[a-z]+[A-Z]|^[a-z0-9_-]+$|^https?:|\\u|\$|^\W", t) and not re.search(r"[éèêàùç«»’]| [a-zéè]+ ", t):
            continue
        keys.add(t)
    return keys


def extract():
    keys = set(code_keys(APP.read_text(encoding="utf-8")))
    dom = DIR / "dom_keys.json"   # produit par tools/i18n_dom.py (rendu dans un navigateur)
    if dom.exists():
        keys |= set(json.loads(dom.read_text(encoding="utf-8")))
    ign = set(json.loads((DIR / "ignore.json").read_text(encoding="utf-8"))) if (DIR / "ignore.json").exists() else set()
    keys = sorted(k for k in keys if k not in ign and not any(re.fullmatch(p, k, re.S) for p in IGNORE))
    (DIR / "keys.json").write_text(json.dumps(keys, ensure_ascii=False, indent=0), encoding="utf-8")
    print(len(keys), "textes")


def load(lang):
    p = DIR / f"{lang}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def build():
    keys = json.loads((DIR / "keys.json").read_text(encoding="utf-8"))
    D = {l: load(l) for l in LANGS}
    used = [k for k in keys if any(D[l].get(k) for l in LANGS)]
    vals = {l: [D[l].get(k, "") for k in used] for l in LANGS}
    js = "const I18K=" + json.dumps(used, ensure_ascii=False, separators=(",", ":")) + ",I18V=" + json.dumps(vals, ensure_ascii=False, separators=(",", ":")) + ";"
    js = js.replace("</", "<\\/")
    s = APP.read_text(encoding="utf-8")
    i, j = s.index(START) + len(START), s.index(END)
    APP.write_text(s[:i] + js + s[j:], encoding="utf-8")
    print("injecté :", len(used), "textes,", ", ".join(f"{l} {sum(1 for v in vals[l] if v)}" for l in LANGS))


def check():
    keys = json.loads((DIR / "keys.json").read_text(encoding="utf-8"))
    for l in LANGS:
        d = load(l)
        miss = [k for k in keys if k not in d]
        bad = [k for k in keys if k in d and sorted(re.findall(r"\{\w+\}", k)) != sorted(re.findall(r"\{\w+\}", d[k]))]
        print(l, "manquants", len(miss), "variables incohérentes", len(bad))
        for k in bad[:10]:
            print("   ", k, "=>", d[k])


if __name__ == "__main__":
    {"extract": extract, "build": build, "check": check}[sys.argv[1] if len(sys.argv) > 1 else "check"]()
