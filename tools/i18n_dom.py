#!/usr/bin/env python3
"""Relève les textes affichés à l'écran (outil de développement, nécessite Playwright + Chrome).
    python3 tools/i18n_dom.py   ->  i18n/dom_keys.json
"""
import asyncio, json, os, sys
from pathlib import Path
from playwright.async_api import async_playwright
ROOT = Path(__file__).resolve().parent.parent
CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")
S = {"cfg": {"ally": "WOLF", "start": "2026-12-01", "time1": "19:00", "time2": "21:00", "timesFixed": 1},
     "members": [{"id": f"m{i}", "name": f"Joueur{i}", "added": "", "left": None, "order": i} for i in range(12)]
     + [{"id": "old", "name": "Ancien", "added": "", "left": "2026-12-05", "order": 99}],
     "abs": {"a1": {"id": "a1", "mid": "m3", "from": "2026-12-01", "to": "2026-12-30", "note": "vacances"}}, "days": {}, "subs": {}}
JS = r"""()=>{const out=new Set();const INL=/^(STRONG|EM|B|I|A|BR|KBD|SPAN|S|SMALL|MARK|CODE)$/;
 const skip=el=>{for(let e=el;e&&e!==document.body;e=e.parentElement){if(['SCRIPT','STYLE','TEXTAREA','PRE'].includes(e.tagName)||e.id==='dout')return true}return false};
 for(const el of document.body.querySelectorAll('*')){if(skip(el))continue;
   for(const a of ['placeholder','aria-label','title','alt']){const v=el.getAttribute(a);if(v&&v.trim().length>1)out.add(v.trim())}
   if(['P','LI','H3','H2','DIV','LABEL','SPAN','SMALL','STRONG','TD'].includes(el.tagName)&&el.children.length&&[...el.querySelectorAll('*')].every(c=>INL.test(c.tagName)&&!c.id)){
     const k=el.innerHTML.replace(/\s+/g,' ').trim();if(/\p{L}/u.test(k))out.add(k)}}
 const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while((n=w.nextNode())){if(skip(n.parentElement))continue;const t=n.nodeValue.trim();if(t.length>1&&/\p{L}/u.test(t))out.add(t)}
 return [...out]}"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
        ctx = await b.new_context()
        await ctx.add_init_script("localStorage.setItem('railly-lang','fr');localStorage.setItem('nmsl-trains-v1'," + json.dumps(json.dumps(S)) + ")")
        pg = await ctx.new_page()
        # HTML statique seulement : le script de l'appli est retiré (les textes du code sont relevés par i18n.py)
        src = (ROOT / "src" / "app.html").read_text(encoding="utf-8")
        i = src.rfind("<script>"); j = src.index("</script>", i) + 9
        tmp = Path("/tmp/railly-static.html"); tmp.write_text(src[:i] + src[j:], encoding="utf-8")
        await pg.goto("file://" + str(tmp)); await pg.wait_for_timeout(500)
        keys = set(await pg.evaluate(JS))
        await b.close()
    names = {m["name"] for m in S["members"]} | {"WOLF", "vacances"}
    keys = sorted(k for k in keys if k not in names)
    (ROOT / "i18n" / "dom_keys.json").write_text(json.dumps(keys, ensure_ascii=False, indent=0), encoding="utf-8")
    print(len(keys), "textes à l'écran")
asyncio.run(main())
