# OTTO: diagnostic - de ce atingerile nu deschid nimic pe /culori in WebKit (28.11.2026).
# Inregistreaza evenimentele (touch/pointer/mouse/click) si schimbarile din pagina la fiecare atingere.
# Nu trimite nimic: doar deschide pagini publice si atinge lupa / un card / un rezultat.
import json, sys, time
from playwright.sync_api import sync_playwright

BLOC = ("hcaptcha", "web3forms", "formsubmit", "googletagmanager", "google-analytics",
        "analytics.google", "firestore", "identitytoolkit", "securetoken", "posthog", "facebook")
SPY = """
(() => {
  window.__ev = [];
  const log = (t, e) => { const el = e.target; window.__ev.push(t + ' -> ' + (el && el.tagName ? el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + (el.className && typeof el.className === 'string' ? '.' + el.className.split(' ').slice(0,2).join('.') : '') : String(el)) + (e.defaultPrevented ? ' [PREVENTED]' : '')); };
  ['touchstart','touchend','pointerdown','pointerup','mouseover','mouseenter','mousemove','mousedown','mouseup','click','focusin'].forEach(t =>
    document.addEventListener(t, e => log(t, e), true));
  ['touchend','click','mouseup'].forEach(t => document.addEventListener(t, e => { if (e.defaultPrevented) window.__ev.push('  (bubble) ' + t + ' PREVENTED'); }, false));
  new MutationObserver(ms => { window.__ev.push('  mutatii: ' + ms.length + ' (' + [...new Set(ms.map(m => m.type + ':' + (m.target.id || m.target.className || m.target.nodeName)))].slice(0,4).join(', ') + ')'); })
    .observe(document.documentElement, { subtree: true, childList: true, attributes: true, attributeFilter: ['style','class','hidden'] });
})();
"""

def run(engine, device_name, pw):
    br = getattr(pw, engine).launch()
    ctx = br.new_context(**pw.devices[device_name], locale="ro-RO")
    ctx.route("**/*", lambda r: r.abort() if any(b in r.request.url for b in BLOC) else r.continue_())
    pg = ctx.new_page()
    pg.set_default_timeout(30000)
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    out = {}
    # Cat de repede raspunde pagina dupa incarcare (daca JS-ul e blocat, evaluate asteapta)
    import time
    for url in ["https://otto.info.ro/culori", "https://otto.info.ro/catalog", "https://otto.info.ro/"]:
        probe = []
        t0 = time.time()
        pg.goto(url, wait_until="commit")
        for i in range(12):
            t = time.time()
            try:
                pg.evaluate("1", timeout=15000) if False else pg.wait_for_function("true", timeout=15000)
                probe.append(f"{t - t0:.1f}s: raspuns in {time.time() - t:.2f}s")
            except Exception as e:
                probe.append(f"{t - t0:.1f}s: BLOCAT >15s")
            pg.wait_for_timeout(1000)
        try:
            info = pg.evaluate("({ready: document.readyState, dom: document.getElementsByTagName('*').length, scripts: [...document.scripts].map(s => s.src.split('/').pop() || 'inline').slice(0,15)})")
        except Exception as e:
            info = "evaluate esuat: " + repr(e)[:200]
        out["raspuns " + url] = {"probe": probe, "info": info}
    for url, actions in [
        ("https://otto.info.ro/culori", ["lupa", "card", "cauta"]),
        ("https://otto.info.ro/catalog", ["lupa"]),
    ]:
        for act in actions:
          try:
            pg.goto(url, wait_until="load", timeout=60000); pg.wait_for_timeout(2500)
            refuz = pg.get_by_role("button", name="Refuz")
            if refuz.count():
                b = refuz.first.bounding_box()
                if b: pg.touchscreen.tap(b["x"] + b["width"]/2, b["y"] + b["height"]/2); pg.wait_for_timeout(500)
            if act == "cauta":
                pg.locator("#decoSearchInput").scroll_into_view_if_needed(); pg.wait_for_timeout(300)
                b = pg.locator("#decoSearchInput").bounding_box(); pg.touchscreen.tap(b["x"]+30, b["y"]+b["height"]/2)
                pg.keyboard.type("stejar", delay=40); pg.wait_for_timeout(1500)
                sel = "#decoSuggest a"
            elif act == "lupa":
                sel = ".otto-search-btn"
            else:
                sel = "a.supplier-card"
            loc = pg.locator(sel).first
            if not loc.count():
                out[f"{url} {act}"] = "LIPSESTE " + sel; continue
            loc.scroll_into_view_if_needed(); pg.wait_for_timeout(400)
            b = loc.bounding_box()
            x, y = b["x"] + b["width"]/2, b["y"] + b["height"]/2
            sub = pg.evaluate("([x,y]) => { const e = document.elementFromPoint(x,y); return e ? e.outerHTML.slice(0,160) : null }", [x, y])
            pg.evaluate(SPY)
            u0 = pg.url
            t = time.time()
            pg.touchscreen.tap(x, y)
            pg.wait_for_timeout(2500)
            out[f"{url} {act} durata_tap"] = round(time.time() - t, 2)
            ev = pg.evaluate("window.__ev || ['(pagina noua - evenimentele s-au pierdut la navigare)']")
            deschis = pg.evaluate("(() => { const a = document.activeElement; return a ? (a.id || a.tagName) : null })()")
            out[f"{url} {act}"] = {"sub_deget": sub, "url_inainte": u0, "url_dupa": pg.url,
                                    "navigat": pg.url != u0, "focus_dupa": deschis, "evenimente": ev[:40]}
          except Exception as e:
            out[f"{url} {act}"] = "EROARE: " + repr(e)[:300]
    out["erori_js"] = errs[:10]
    br.close()
    return out

with sync_playwright() as pw:
    rez = {}
    for eng, dev in [("webkit", "iPhone SE"), ("webkit", "iPad Mini"), ("chromium", "Pixel 7")]:
        try:
            rez[f"{eng} {dev}"] = run(eng, dev, pw)
        except Exception as e:
            rez[f"{eng} {dev}"] = "EROARE: " + repr(e)
    print(json.dumps(rez, ensure_ascii=False, indent=1))
