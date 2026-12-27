"""Writes index.html, and the organisation page in ../MrAurevo-profile if that folder exists."""
from html import escape as e
from pathlib import Path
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


def row(a):
    """An app of one system only: small picture, then text."""
    k, r, n, en, fr = a
    note = f'<p class="fine">{t(*c.NOTES[k])}</p>' if k in c.NOTES else ""
    return (f'<article class="row">{shot(k, n)}<div class="body"><h3>{icon(k)}{n}</h3>{t(en, fr, "p")}{note}'
            f'<p class="acts">{get(r, n)}<a href="{repo(r)}">{t("Details", "Détails")}</a></p></div></article>')


def line(x):
    r, n, en, fr = x
    return f'<li><a href="{repo(r)}"><b>{n}</b>{t(en, fr)}</a></li>'


def contact():
    """The contact form, or nothing while there is no key."""
    if not c.FORM_KEY:
        return ""
    ken, kfr = c.FORM_KEEP
    return f'''

<section class="band" id="contact">
  <h2>Contact</h2>
  <p class="sub">{t("A question, a bug, an idea for an app? Write to me in English or in French.", "Une question, un bug, une idée d'app ? Écris-moi en français ou en anglais.")}</p>
  <form class="contact" action="https://api.web3forms.com/submit" method="post">
    <input type="hidden" name="access_key" value="{e(c.FORM_KEY)}">
    <input type="hidden" name="subject" value="Message from mraurevo.com">
    <input type="checkbox" name="botcheck" class="trap" tabindex="-1" autocomplete="off" aria-hidden="true">
    <label>{t("Name (optional)", "Nom (facultatif)")}<input name="name" autocomplete="name" maxlength="100"></label>
    <label>{t("Your email, for the answer", "Ton e-mail, pour la réponse")}<input type="email" name="email" autocomplete="email" maxlength="200" required></label>
    <label class="wide">{t("Message", "Message")}<textarea name="message" rows="6" maxlength="5000" required></textarea></label>
    <details class="wide fine"><summary>{t("Your email is only used to answer you.", "Ton e-mail sert seulement à te répondre.")} <u>{t("Where does the message go?", "Où va le message ?")}</u></summary>{t(f"It goes through Web3Forms (India, servers in the United States), which keeps it for {ken}, possibly with technical data such as your IP address. Write to me to have it deleted.", f"Il passe par Web3Forms (Inde, serveurs aux États-Unis), qui le garde {kfr}, parfois avec des données techniques comme ton adresse IP. Écris-moi pour le faire supprimer.", "p")}</details>
    <p class="wide acts"><button class="btn">{t("Send", "Envoyer")}</button><span class="state" role="status"></span></p>
  </form>
</section>'''


def visits():
    if not c.COUNTER:
        return ""
    total = f'<span class="visits" data-visits="https://{c.COUNTER}.goatcounter.com/counter/TOTAL.json" hidden>{t("Total:", "Total :")} <b></b></span>' if c.COUNTER_VISIBLE else ""
    return f'<span class="fine">{t("Visits are counted by GoatCounter, without cookies.", "Les visites sont comptées par GoatCounter, sans cookies.")}{total}</span>'


def page():
    ak, ar, an, aen, afr = c.AI_MAIN
    values = {
        "FEATURED": both(c.FEATURED, "h2", False), "HUBS": "\n".join(map(both, c.HUBS)), "NEWS": "\n".join(both(x, split=False) for x in c.NEWS),
        "APPS": "\n".join(map(row, c.APPS)), "LINUX_APPS": "\n".join(map(row, c.LINUX_APPS)),
        "AI_CLIP": clip(ak, an), "AI_TEXT": t(aen, afr, "p"), "AI_REPO": repo(ar),
        "AI_TOOLS": "\n".join(map(line, c.AI_TOOLS)), "SMALL": "\n".join(map(line, c.SMALL)),
        "CONTACT": contact(), "CONTACT_NAV": '\n    <a href="#contact">Contact</a>' if c.FORM_KEY else "",
        "VISITS": visits(),
        "COUNT_SCRIPT": f'\n<script data-goatcounter="https://{c.COUNTER}.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>' if c.COUNTER else "",
        "WALLETS": "\n".join(f'<li><b>{a}</b><span>{n}</span><code>{w}</code><button data-copy="{w}" aria-label="Copy the {a} address on {n}">{t("Copy", "Copier")}</button></li>' for a, n, w in c.WALLETS),
        **{k: getattr(c, k) for k in ("LINUX", "DISCORD", "YOUTUBE", "TIKTOK", "GITHUB", "SITE")},
    }
    html = (HERE / "template.html").read_text(encoding="utf-8")
    for k, v in values.items():
        html = html.replace("{{" + k + "}}", v)
    assert "{{" not in html, "unknown placeholder in template.html"
    return html


RAW = "https://raw.githubusercontent.com/MrAurevo/.github/main/profile"
CHAT = [
    ("AI", "The app is finished. It works perfectly."), ("Human", "Did you open it?"),
    ("AI", "The code is beautiful."), ("Human", "That is not what I asked."),
    ("AI", "Fixed. 214 lines changed."), ("Human", "It was one button."),
    ("AI", "It is a very good button now."), ("Human", "OK. Ship it."),
]


def tile(link, img, alt, width):
    return f'<a href="{link}"><img src="{RAW}/img/{img}.webp" width="{width}%" align="top" alt="{e(alt)}"></a>'


def badge(name, kind):
    # Our own pictures (profile/img/badge-*.svg): GitHub often failed to load the shields.io ones and showed them broken.
    # The version numbers are refreshed every day by scripts/badges.py in the .github repository.
    src = f"{RAW}/img/badges/{name}.svg" if kind == "release" else f"{RAW}/img/badge-{kind}.svg"
    img = f'<img src="{e(src)}" alt="{kind}" align="top">'
    links = {"release": f"{repo(name)}/releases/latest", "online": f"{c.SITE}/{name}/"}
    return f'<a href="{links[kind]}">{img}</a>' if kind in links else img


def tree(root, folders):
    """One section of the organisation page, drawn as folders."""
    out = [f"<b>{root}/</b>"]
    for i, (folder, rows) in enumerate(folders):
        last = i == len(folders) - 1
        out.append(f"{'└' if last else '├'}── <b>{folder}/</b>")
        for j, (icon, r, name, kind, text) in enumerate(rows):
            branch = "└" if j == len(rows) - 1 else "├"
            out.append(f'{" " if last else "│"}   {branch}── {icon} <a href="{repo(r)}">{name}</a>{" " * (18 - len(name))}{badge(r, kind)}  <i>{e(text)}</i>')
    return "<pre>" + "\n".join(out) + "</pre>"


def trees():
    """Every project of the organisation: AI, Windows, Linux and self-hosted, each in its own section."""
    jump = " · ".join(f'<a href="{c.GITHUB}#user-content-{key}">{title}</a>' for key, title, _ in c.TREE)
    parts = ["<pre><b>Human:</b> Show me everything.\n<b>AI:</b> Here you go. I sorted it. You are welcome.</pre>", f"<p><b>{jump}</b></p>"]
    for key, title, folders in c.TREE:
        parts += [f'<h3 id="{key}">{title}</h3>', tree(key, folders)]
    return "\n\n".join(parts)


QUESTIONS = [
    ("How do I install an app?", "Open its page, go to <b>Releases</b>, and download the installer (on Linux, copy the commands). The number next to each name is the latest version, checked once a day: click it to go straight there."),
    ("Windows shows a warning. Is that normal?", "Yes. The installers are not signed, because a certificate is paid every year. SmartScreen may show a warning the first time, and an antivirus may flag an app by mistake. Download only from the releases here, compare the SHA-256 with the one published there, and do not run the file if it differs. Never turn off your antivirus for it. The source code is there if you want to check."),
    ("Is there a warranty?", "No. Everything is provided as is, without warranty of any kind, and you use it at your own risk. To the extent permitted by law, the author is not liable for any damage or loss of data. Only the repositories and releases of MrAurevo are official: the author is not responsible for copies, modified versions or downloads offered anywhere else."),
    ("Who writes the code?", "AI does. A human has the ideas, tests every app and decides when it ships."),
    ("And Linux?", "The Linux apps are in the <b>Linux</b> section above. They are Flatpaks: each release page has the commands to copy and paste."),
    ("I found a bug.", "Open an issue on the page of the app. French and English are both fine."),
]


def readme():
    """The organisation page: a few chosen apps, the full tree, then short answers."""
    tiles = [
        tile(repo("AI-Interact"), "ai-interact", "AI-Interact: see what your AI assistants do, check it, undo it, and make them work together", 100),
        tile(repo("Dashboard"), "dashboard", "Dashboard: your PC at a glance, live", 50),
        tile(c.SITE + "/#apps", "suite", "PC Command: four toolboxes to look after Windows", 50),
        tile(repo("PixClean"), "pixclean", "PixClean: photos that tell nothing", 33.33),
        tile(repo("LocalCrypt"), "localcrypt", "LocalCrypt: files nobody else opens", 33.33),
        tile(repo("SoftTunes"), "softtunes", "SoftTunes: Windows, ready to play", 33.33),
        tile(c.SITE, "windows", "All the Windows apps", 50),
        tile(c.SITE + "/#linux", "linux", "All the Linux apps", 50),
        tile(c.SITE, "website", "Website", 25),
        tile(c.YOUTUBE, "youtube", "YouTube", 25),
        tile(c.TIKTOK, "tiktok", "TikTok", 25),
        tile(c.DISCORD, "discord", "Discord", 25),
    ]
    chat = " ".join(f"{who}: {text}" for who, text in CHAT)
    # The tiles touch each other: no space or line break between them.
    return "\n\n".join([
        f'<p align="center"><a href="{c.SITE}"><img src="{RAW}/banner.webp" width="100%" alt="Mr-Aurevo. Free apps for Windows and Linux. Made with AI, tested by a human."></a></p>',
        f'<p><img src="{RAW}/img/chat.svg" width="100%" alt="{e(chat)}"></p>',
        f'<p>{"".join(tiles)}</p>',
        '<h2 id="apps">All the apps</h2>', trees(),
        "<h2>Good to know</h2>",
        "\n".join(f"<details><summary><b>{q}</b></summary><p>{r}</p></details>" for q, r in QUESTIONS),
        f'<p align="center">Free, no account, no telemetry, open source. <a href="{c.SITE}/#support">Support the work</a></p>',
    ]) + "\n"


if __name__ == "__main__":
    (HERE / "index.html").write_text(page(), encoding="utf-8", newline="\n")
    org = HERE.parent / "MrAurevo-profile" / "profile"
    if org.is_dir():
        (org / "README.md").write_text(readme(), encoding="utf-8", newline="\n")
    print("done")
