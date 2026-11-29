# OTTO: diagnostic 29.11.2026 - testul deep: pe iPad (WebKit) /cote-online/formular a ramas alb la x-nadia.
# Deschide pagini publice, urmareste navigarile (redirectul pe dispozitiv / limba) si daca pagina se incarca.
# Nu trimite nimic: hosturile formularelor sunt blocate, nu se apasa niciun buton de trimitere.
import json, time
from playwright.sync_api import sync_playwright

BLOC = ("hcaptcha", "web3forms", "formsubmit", "fisa-cote", "googletagmanager", "google-analytics",
        "analytics.google", "firestore", "identitytoolkit", "securetoken", "posthog", "facebook")
BASE = "https://otto.info.ro"
CAZURI = [
    # 29.11 runda 2: ipoteza service worker — (motor, disp, limba, start, link, sw, asteptare_inainte_de_click)
    ("webkit", "iPad (gen 7)", "en", "/en/cote-online", "a[href*='/cote-online/formular']", "allow", 0),
    ("webkit", "iPad (gen 7)", "en", "/en/cote-online", "a[href*='/cote-online/formular']", "block", 0),
    ("webkit", "iPad (gen 7)", "en", "/en/cote-online", "a[href*='/cote-online/formular']", "allow", 12000),
    ("webkit", "iPad (gen 7)", "ro", "/cote-online", "a[href*='/cote-online/formular']", "allow", 0),
    ("webkit", "iPad (gen 7)", "ro", "/", None, "allow", 0),
    ("chromium", "iPad (gen 7)", "en", "/en/cote-online", "a[href*='/cote-online/formular']", "allow", 0),
]
CAZURI_VECHI = [
    # (motor, dispozitiv, limba, pagina de start, link de apasat sau None)
    ("webkit", "iPad (gen 7)", "en", "/en/cote-online", "a[href*='/cote-online/formular']"),
    ("webkit", "iPad (gen 7)", "en", "/cote-online/formular", None),
    ("webkit", "iPad (gen 7)", "ro", "/cote-online/formular", None),
    ("webkit", "iPhone 12", "ro", "/cote-online/formular", None),
    ("webkit", "iPhone 12", "en", "/cote-online/formular", None),
    ("webkit", "iPad Pro 11 landscape", "ro", "/cote-online/formular", None),
    ("chromium", "Galaxy Tab S4", "en", "/cote-online/formular", None),
]

def caz(pw, motor, disp, lang, start, link, sw="allow", astept=0):
    br = getattr(pw, motor).launch()
    ctx = br.new_context(**pw.devices[disp], locale="en-GB" if lang == "en" else "ro-RO", service_workers=sw)
    ctx.add_init_script("try{localStorage.setItem('otto_lang','%s');localStorage.setItem('otto_consent','refused')}catch(e){}" % lang)
    ctx.route("**/*", lambda r: r.abort() if any(b in r.request.url for b in BLOC) else r.continue_())
    pg = ctx.new_page()
    nav, errs, cons = [], [], []
    pg.on("framenavigated", lambda f: nav.append(f"{time.time()-t0:.1f}s {f.url.replace(BASE,'')}") if f == pg.main_frame else None)
    pg.on("pageerror", lambda e: errs.append(str(e)[:200]))
    pg.on("console", lambda m: cons.append(m.text[:160]) if m.type == "error" else None)
    t0 = time.time()
    r = {"caz": f"{motor} {disp} {lang} {start} {'+click' if link else ''} sw={sw} astept={astept}"}
    try:
        pg.goto(BASE + start, wait_until="load", timeout=30000)
        if astept: pg.wait_for_timeout(astept)
        r["sw_controleaza"] = pg.evaluate("!!(navigator.serviceWorker && navigator.serviceWorker.controller)")
        if not link and start == "/":
            pg.goto(BASE + "/cote-online/formular", wait_until="commit", timeout=30000)
        if link:
            el = pg.locator(link).first
            r["link"] = el.get_attribute("href")
            el.click(timeout=15000)
        pg.wait_for_timeout(6000)
        r["stare"] = pg.evaluate("({url: location.pathname, titlu: document.title, text: document.body ? document.body.innerText.length : -1, vizibil: document.body ? getComputedStyle(document.body).visibility + '/' + getComputedStyle(document.body).opacity : '', ready: document.readyState})")
        t = time.time(); pg.evaluate("1"); r["raspuns_js_s"] = round(time.time() - t, 2)
        pg.screenshot(path=f"diag-{motor}-{disp.replace(' ','_').replace('(','').replace(')','')}-{lang}-{start.replace('/','_')}.png")
    except Exception as e:
        r["eroare"] = str(e)[:300]
    r["navigari"] = nav[:12]; r["erori_js"] = errs[:5]; r["consola"] = cons[:5]
    br.close()
    return r

with sync_playwright() as pw:
    out = [caz(pw, *c) for c in CAZURI]
print(json.dumps(out, ensure_ascii=False, indent=1))
