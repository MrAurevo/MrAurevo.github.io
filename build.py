"""Writes index.html, 404.html, sitemap.xml and robots.txt."""
from html import escape as e
from pathlib import Path
import hashlib
import json
import re
import catalogue as c

HERE = Path(__file__).parent


def t(en, fr, tag="span"):
    return f'<{tag} lang="en">{e(en, False)}</{tag}><{tag} lang="fr">{e(fr, False)}</{tag}>'


def repo(name):
    return f"https://github.com/{c.owner(name)}/{name}"


def get(name, label="", text=None):
    return (f'<a class="get" href="{repo(name)}/releases/latest" aria-label="Download {e(label)}">'
            f'{text or t("Download", "Télécharger")}</a>')


def shot(key, name, eager=False, chip=""):
    style = ""
    if key in c.CROP:
        x, y, w, whole = c.CROP[key]
        style = f' style="width:{whole / w:.2%};margin:-{y / w:.2%} 0 0 -{x / w:.2%}"'
    img = f'<img src="img/shots/{key}.webp" alt="{e(name)}" loading="{"eager" if eager else "lazy"}"{style}>'
    return (f'<button class="shot" data-shot="{key}" aria-label="{e(name)}: enlarge the screenshot">'
            f'{f"<i>{chip}</i>" if chip else ""}{f"<span>{img}</span>" if style else img}</button>')


def clip(key, name):
    return (f'<video class="clip" src="video/{key}.mp4" poster="video/{key}.webp" width="1280" height="720" '
            f'controls muted loop playsinline preload="none" aria-label="{e(name)}: silent demo video"></video>')


def icon(key):
    return f'<img class="icon" src="img/icons/{key}.webp" alt="" width="40" height="40" loading="lazy">'


def both(x, tag="h3", split=True):
    """An app shown once for both systems, one button each. Windows on the left of the picture, Linux on the right,
    or one whole picture (split=False) when the app looks the same on both."""
    wk, wr, lk, lr, en, fr, den, dfr = x
    sides = [(k, r, s) for k, r, s in ((wk, wr, "Windows"), (lk, lr, "Linux")) if r]
    big = tag == "h2"
    pictures = "".join(shot(k, f"{en}, {s}", False, s) for k, _, s in sides) if split else shot(wk, en, big)
    name = en if en == fr else t(en, fr)
    gets = "".join(get(r, f"{en} for {s}", f"↓ {s}") for _, r, s in sides)
    if len(sides) == 2:
        details = f'<span class="more">{t("Details:", "Détails :")} ' + " · ".join(f'<a href="{repo(r)}">{s}</a>' for _, r, s in sides) + "</span>"
    else:
        details = f'<a href="{repo(sides[0][1])}">{t("Details", "Détails")}</a>'
    return (f'<article><div class="split">{pictures}</div><div class="body"><{tag}>{"" if big else icon(wk or lk)}{name}</{tag}>'
            f'{t(den, dfr, "p")}<p class="acts">{gets}{details}</p></div></article>')


def one(a):
    """An app of one system only: its whole picture, then icon, name and text."""
    k, r, n, en, fr = a
    note = f'<p class="fine">{t(*c.NOTES[k])}</p>' if k in c.NOTES else ""
    if k in c.MORE_SHOTS:
        note += f'<div class="shots">{"".join(shot(s, f"{n}, {what}") for s, what in c.MORE_SHOTS[k])}</div>'
    return (f'<article class="whole">{shot(k, n)}<div class="body"><h3>{icon(k)}{n}</h3>{t(en, fr, "p")}{note}'
            f'<p class="acts">{get(r, n)}<a href="{repo(r)}">{t("Details", "Détails")}</a></p></div></article>')


def web(x):
    """A tool used in the browser: its picture, then a button that opens the page."""
    k, r, url, n, en, fr = x
    return (f'<article class="web">{shot(k, n)}<div class="body"><h3>{icon(k)}{n}</h3>{t(en, fr, "p")}'
            f'<p class="acts"><a class="btn" href="{url}">{t("Open " + n, "Ouvrir " + n)}</a><a href="{repo(r)}">{t("See the code", "Voir le code")}</a></p></div></article>')


def line(x):
    r, n, en, fr = x
    return f'<li><a href="{repo(r)}"><b>{n}</b>{t(en, fr)}</a></li>'


def contact():
    name, domain = c.MAIL.split("@")
    return f'''

<section class="band" id="contact">
  <h2>Contact</h2>
  <p class="sub">{t("A question, a bug, an idea for an app? Write to me in English or in French.", "Une question, un bug, une idée d'app ? Écris-moi en français ou en anglais.")}</p>
  <p class="mail"><a data-name="{name}" data-domain="{domain}">{name} [at] {domain}</a><button data-copy="" aria-label="Copy the email address" hidden>{t("Copy", "Copier")}</button></p>
</section>'''


def visits():
    if not c.COUNTER:
        return ""
    return f'<span class="fine">{t("Visits are counted by GoatCounter, without cookies.", "Les visites sont comptées par GoatCounter, sans cookies.")}</span>'


def total():
    """The big number of visits above the footer. The page reads a copy made by .github/workflows/visits.yml."""
    if not (c.COUNTER and c.COUNTER_VISIBLE):
        return ""
    return f'''<p class="visits" data-visits="https://raw.githubusercontent.com/MrAurevo/MrAurevo.github.io/visits/visits.json" hidden>
  <b></b><span class="one">{t("visit", "visite")}</span><span class="many">{t("visits", "visites")}</span>
</p>

'''


def about():
    """Who is behind the site, for search engines."""
    return json.dumps({"@context": "https://schema.org", "@type": "WebSite", "name": "Mr-Aurevo", "alternateName": "MrAurevo", "url": c.SITE + "/", "inLanguage": ["en", "fr"],
                       "publisher": {"@type": "Organization", "name": "Mr-Aurevo", "url": c.SITE + "/", "logo": c.SITE + "/img/avatar.webp", "sameAs": [c.GITHUB, c.YOUTUBE, c.TIKTOK]}})


def fill(name, values):
    html = (HERE / name).read_text(encoding="utf-8")
    for k, v in values.items():
        html = html.replace("{{" + k + "}}", v)
    assert "{{" not in html, f"unknown placeholder in {name}"
    return html


def page():
    ak, ar, an, aen, afr = c.AI_MAIN
    values = {
        "FEATURED": both(c.FEATURED, "h2", False), "HUBS": "\n".join(map(both, c.HUBS)), "NEWS": "\n".join(both(x, split=False) for x in c.NEWS),
        "APPS": "\n".join(map(one, c.APPS)), "LINUX_APPS": "\n".join(map(one, c.LINUX_APPS)),
        "AI_CLIP": clip(ak, an), "AI_TEXT": t(aen, afr, "p"), "AI_REPO": repo(ar), "AI_WEB": web(c.AI_WEB), "VOICE_REPO": repo("describe-a-voice"),
        "AI_TOOLS": "\n".join(map(line, c.AI_TOOLS)), "SMALL": "\n".join(map(line, c.SMALL)),
        "CONTACT": contact(), "ROWS": str(max(len(c.APPS), len(c.LINUX_APPS))), "ROWS_ALL": str(max(len(c.APPS), len(c.LINUX_APPS)) + 2), "ABOUT": about(),
        "VISITS": visits(), "TOTAL": total(),
        "COUNT_SCRIPT": f'\n<script data-goatcounter="https://{c.COUNTER}.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>' if c.COUNTER else "",
        "WALLETS": "\n".join(f'<li><b>{a}</b><span>{n}</span><code>{w}</code><button data-copy="{w}" aria-label="Copy the {a} address on {n}">{t("Copy", "Copier")}</button></li>' for a, n, w in c.WALLETS),
        **{k: getattr(c, k) for k in ("LINUX", "DISCORD", "YOUTUBE", "TIKTOK", "GITHUB", "SITE")},
    }
    return fill("template.html", values)


RAW = "https://raw.githubusercontent.com/MrAurevo/.github/main/profile"
CHAT = [
    ("AI", "The app is finished. It works perfectly."), ("Human", "Did you open it?"),
    ("AI", "The code is beautiful."), ("Human", "That is not what I asked."),
    ("AI", "Fixed. 214 lines changed."), ("Human", "It was one button."),
    ("AI", "It is a very good button now."), ("Human", "OK. Ship it."),
]


def stamp(html):
    """Put a short fingerprint after each style and script, so browsers never mix a new page with old files."""
    for name in ("style.css", "hero.js", "site.js", "duo-draw.js", "duo-scene.js", "duo.js", "lost.js"):
        data = (HERE / name).read_bytes().replace(b"\r\n", b"\n")
        html = re.sub(f'"(/?){re.escape(name)}"', rf'"\g<1>{name}?v={hashlib.sha256(data).hexdigest()[:8]}"', html)
    return html


if __name__ == "__main__":
    (HERE / "index.html").write_text(stamp(page()), encoding="utf-8", newline="\n")
    (HERE / "404.html").write_text(stamp(fill("template-404.html", {"GITHUB": c.GITHUB})), encoding="utf-8", newline="\n")
    pages = "".join(f"  <url><loc>{c.SITE}/{p}</loc></url>\n" for p in ("", "mix-my-ui/", "overwrapped/"))
    (HERE / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{pages}</urlset>\n', encoding="utf-8", newline="\n")
    (HERE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {c.SITE}/sitemap.xml\n", encoding="utf-8", newline="\n")
    print("done")
