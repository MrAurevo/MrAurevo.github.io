"""Copies the official app icons (docs/app-icons) into img/icons. Run it after an icon changes, then build.py. Needs Pillow."""
from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent
SOURCE = HERE.parent / "docs" / "app-icons"
APPS = ["AI-Interact", "CryptoView", "Dashboard", "GameChangelog", "GamingView", "Hub-Reseau", "Hub-Securite",
        "Hub-Systeme", "Hub-Utilitaires", "LocalCrypt", "LocalDock", "PixClean", "PluriView", "QrTools",
        "SoftTunes", "TimeTools", "UnitConvert", "PC-Command"]

for name in APPS:
    icon = Image.open(SOURCE / name / "256.png").convert("RGBA").resize((192, 192), Image.LANCZOS)
    icon.save(HERE / "img" / "icons" / f"{name.lower()}.webp", quality=92, method=6)
print(len(APPS), "icons")
