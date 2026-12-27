"""Writes index.html, and the organisation page in ../MrAurevo-profile if that folder exists."""
from html import escape as e
from pathlib import Path
import catalogue as c

HERE = Path(__file__).parent


def t(en, fr, tag="span"):
    return f'<{tag} lang="en">{e(en, False)}</{tag}><{tag} lang="fr">{e(fr, False)}</{tag}>'


def repo(name):
    return f"https://github.com/{c.owner(name)}/{name}"


def get(name, label="", cls="get"):
    return (f'<a class="{cls}" href="{repo(name)}/releases/latest" aria-label="Download {e(label)}">'
            f'{t("Download", "Télécharger")}</a>')


def shot(key, name, eager=False):
    return (f'<button class="shot" data-shot="{key}" aria-label="{e(name)}: enlarge the screenshot">'
            f'<img src="img/shots/{key}.webp" alt="{e(name)}" loading="{"eager" if eager else "lazy"}"></button>')


def clip(key, name):
    return (f'<video class="clip" src="video/{key}.mp4" poster="video/{key}.webp" width="1280" height="720" '
            f'controls muted loop playsinline preload="none" aria-label="{e(name)}: silent demo video"></video>')


def app(a):
    k, r, n, cat, en, fr = a
    icon = f'<img class="icon" src="img/icons/{k}.webp" alt="" width="40" height="40" loading="lazy">' if (HERE / f"img/icons/{k}.webp").exists() else ""
    return (f'<article data-cat="{cat}">{shot(k, n)}<div class="body"><h3>{icon}{n}</h3>{t(en, fr, "p")}'
            f'<p class="acts">{get(r, n)}<a href="{repo(r)}">{t("Details", "Détails")}</a></p></div></article>')


def hub(h):
    k, r, en, fr, den, dfr = h
    return (f'<article>{shot(k, en)}<div class="body"><h3><img class="icon" src="img/icons/{k}.webp" alt="" width="40" height="40" loading="lazy">'
            f'{t(en, fr)}</h3>{t(den, dfr, "p")}<p class="acts">{get(r, "PC Command " + en)}<a href="{repo(r)}">{t("Details", "Détails")}</a></p></div></article>')


def line(x):
    r, n, en, fr = x
    return f'<li><a href="{repo(r)}"><b>{n}</b>{t(en, fr)}</a></li>'


def page():
    fk, fr_, fn, fen, ffr = c.FEATURED
    ak, ar, an, aen, afr = c.AI_MAIN
    values = {
        "FEATURED_SHOT": shot(fk, fn, True), "FEATURED_TEXT": t(fen, ffr, "p"),
        "FEATURED_GET": get(fr_, fn, "btn"), "FEATURED_REPO": repo(fr_),
        "HUBS": "\n".join(map(hub, c.HUBS)), "APPS": "\n".join(map(app, c.APPS)),
        "FILTERS": "".join(f'<button data-filter="{k}" aria-pressed="false">{t(en, fr)}</button>' for k, en, fr in c.CATEGORIES),
        "AI_CLIP": clip(ak, an), "AI_TEXT": t(aen, afr, "p"), "AI_REPO": repo(ar),
        "AI_TOOLS": "\n".join(map(line, c.AI_TOOLS)), "SMALL": "\n".join(map(line, c.SMALL)),
        "WALLETS": "\n".join(f'<li><b>{a}</b><span>{n}</span><code>{w}</code><button data-copy="{w}" aria-label="Copy the {a} address on {n}">{t("Copy", "Copier")}</button></li>' for a, n, w in c.WALLETS),
        **{k: getattr(c, k) for k in ("LINUX", "DISCORD", "YOUTUBE", "TIKTOK", "GITHUB", "SITE")},
    }
    html = (HERE / "template.html").read_text(encoding="utf-8")
    for k, v in values.items():
        html = html.replace("{{" + k + "}}", v)
    assert "{{" not in html, "unknown placeholder in template.html"
    return html


def badge(r):
    return f'<img src="https://img.shields.io/github/v/release/{c.owner(r)}/{r}?style=flat-square&label=&color=b3261e" alt="latest version">'


def table(rows):
    out = ["| App | What it does | Download |", "|---|---|---|"]
    return "\n".join(out + [f"| **[{n}]({repo(r)})** | {d} | [{badge(r)}]({repo(r)}/releases/latest) |" for r, n, d in rows])


def readme():
    by = lambda cat: [(r, n, en) for _, r, n, k, en, _ in c.APPS if k == cat]
    parts = [
        f'<p align="center"><a href="{c.SITE}"><img src="https://raw.githubusercontent.com/MrAurevo/.github/main/profile/banner.jpg" width="100%" alt="Mr-Aurevo. Free apps for Windows and Linux. Made with AI, tested by a human."></a></p>',
        f'<p align="center"><b><a href="{c.SITE}">Website</a></b> · <a href="{c.YOUTUBE}">YouTube</a> · <a href="{c.TIKTOK}">TikTok</a> · <a href="{c.DISCORD}">Discord</a> · <a href="{c.LINUX}">Linux apps</a></p>',
        "Free desktop apps that run on your own PC. No account, no telemetry, and the source code is open.",
        "## Windows apps",
        table([(c.FEATURED[1], c.FEATURED[2], "Processor, graphics card, memory, fans, storage and network, live.")]
              + [(r, f"PC Command {en}", d) for _, r, en, _, d, _ in c.HUBS]),
    ]
    for k, en, _ in c.CATEGORIES:
        parts += [f"### {en}", table(by(k))]
    parts += [
        "The installers are not signed, so Windows SmartScreen may show a warning. Most releases include a `SHA256SUMS.txt` file to check your download.",
        "## For people who work with AI",
        "\n".join(f"- **[{n}]({repo(r)})**: {en}" for r, n, en in [(c.AI_MAIN[1], c.AI_MAIN[2], c.AI_MAIN[3])] + [(r, n, en) for r, n, en, _ in c.AI_TOOLS]),
        "## Small projects",
        "\n".join(f"- **[{n}]({repo(r)})**: {en}" for r, n, en, _ in c.SMALL),
        "## How they are made",
        "AI writes the code. A human brings the ideas, tries every app on a real PC and decides when it is ready.",
        "Found a bug or have an idea? Open an issue in the repository of the app. Please report security problems from its **Security** tab.",
        "## Support",
        f"The apps are free and stay free. If one of them helps you, you can [send a crypto donation]({c.SITE}/#support). It is optional and unlocks nothing.",
    ]
    return "\n\n".join(parts) + "\n"


if __name__ == "__main__":
    (HERE / "index.html").write_text(page(), encoding="utf-8", newline="\n")
    org = HERE.parent / "MrAurevo-profile" / "profile"
    if org.is_dir():
        (org / "README.md").write_text(readme(), encoding="utf-8", newline="\n")
    print("done")
