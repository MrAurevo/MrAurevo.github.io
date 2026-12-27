"""Everything the site and the organisation page show. Edit here, then run: python build.py"""

# Repositories already transferred to the MrAurevo organisation. The others are linked at their
# old address, which GitHub redirects after the transfer: links work before, during and after.
MOVED = [
    "overwrapped", "UnitConvert", "PixClean", "Canary", "QrTools", "TimeTools", "LocalDock",
    "LocalCrypt", "GameChangelog", "SoftTunes", "VoidBlob", "Hub-Reseau", "Hub-Securite",
    "Hub-Systeme", "Hub-Utilitaires", "Dashboard", "ViewKit", "PluriView-Releases",
    "GamingView-Releases", "CryptoView-Releases", "AI-Interact", "install-receipt", "pidtown",
    "Mr-X-Sentinel", "agent-aftercare", "agent-did-what", "stop-asking-me", "if-my-pc-dies",
    "pc-blame", "describe-a-voice",
    "Forge-Linux", "Diskloom-Linux", "Patchroll-Linux", "Primer-Linux", "Relay-Linux", "Runspill-Linux",
    "Slagbin-Linux", "Vault-Linux", "Hub-Dev-Linux", "Hub-Reseau-Linux", "Hub-Securite-Linux",
    "Hub-Systeme-Linux", "Hub-Utilitaires-Linux", "Dashboard-Linux", "CryptoView-Linux",
    "GamingView-Linux", "PluriView-Linux", "Linux-Command", "FakeVPS",
]


def owner(repo):
    return "MrAurevo" if repo in MOVED else "Mr-Aurevo-X"


# Apps that exist on both systems, shown once: picture split in two, one button each.
# Windows picture and repository, Linux picture and repository, English name, French name, English, French.
# An app of the family that exists only on Linux has None on the Windows side.
FEATURED = ("dashboard", "Dashboard", "linux-dashboard", "Dashboard-Linux", "Dashboard", "Dashboard",
            "Your PC at a glance: processor, graphics card, memory, fans, storage, battery and network, live. It reads the sensors and never changes a setting.",
            "Ton PC d'un coup d'œil : processeur, carte graphique, mémoire, ventilateurs, stockage, batterie et réseau, en direct. Il lit les capteurs et ne change aucun réglage.")

HUBS = [
    ("hub-systeme", "Hub-Systeme", "hub-systeme-linux", "Hub-Systeme-Linux", "System", "Système",
     "Processes and disks. Cleanup, memory and clean uninstall on Windows. Health, services, packages and logs on Linux.",
     "Processus et disques. Ménage, mémoire et désinstallation propre sur Windows. Santé, services, paquets et journaux sur Linux."),
    ("hub-reseau", "Hub-Reseau", "hub-reseau-linux", "Hub-Reseau-Linux", "Network", "Réseau",
     "Traffic, live. Firewall, DNS, connections and Wi-Fi profiles on Windows. Network scan, diagnostics and VPN on Linux.",
     "Le trafic en direct. Pare-feu, DNS, connexions et profils Wi-Fi sur Windows. Scan du réseau, diagnostics et VPN sur Linux."),
    ("hub-securite", "Hub-Securite", "hub-securite-linux", "Hub-Securite-Linux", "Security", "Sécurité",
     "System audit, permissions and certificates. Git repositories on Windows. Hardening and watched files on Linux. Not an antivirus.",
     "Audit du système, droits et certificats. Dépôts Git sur Windows. Durcissement et fichiers surveillés sur Linux. Ce n'est pas un antivirus."),
    ("hub-utilitaires", "Hub-Utilitaires", "hub-utilitaires-linux", "Hub-Utilitaires-Linux", "Utilities", "Utilitaires",
     "Text, passwords, PDF, images and batch rename. Clipboard and archives on Windows. Search, hashes and disk map on Linux.",
     "Texte, mots de passe, PDF, images et renommage en lot. Presse-papiers et archives sur Windows. Recherche, empreintes et carte du disque sur Linux."),
    (None, None, "hub-dev-linux", "Hub-Dev-Linux", "Dev", "Dev",
     "Starts and stops your development servers, shows the open ports, and helps with JSON, .env and diffs.",
     "Lance et arrête tes serveurs de développement, montre les ports ouverts, et aide pour le JSON, les .env et les diffs."),
    (None, None, "linux-command", "Linux-Command", "Linux Command", "Linux Command",
     "An optional launcher: every Linux app on one screen, with its version.",
     "Un lanceur facultatif : toutes les apps Linux sur un écran, avec leur version."),
]

NEWS = [
    ("pluriview", "PluriView-Releases", "linux-pluriview", "PluriView-Linux", "PluriView", "PluriView",
     "News from Belgium, France, Luxembourg, the EU and the world.",
     "L'actualité de Belgique, de France, du Luxembourg, de l'UE et du monde."),
    ("gamingview", "GamingView-Releases", "linux-gamingview", "GamingView-Linux", "GamingView", "GamingView",
     "Games, AI, computing and hardware news.",
     "L'actualité du jeu vidéo, de l'IA, de l'informatique et du matériel."),
    ("cryptoview", "CryptoView-Releases", "linux-cryptoview", "CryptoView-Linux", "CryptoView", "CryptoView",
     "Crypto news and prices in one local reader.",
     "Actualités et cours des cryptomonnaies dans un lecteur local."),
]

# The part of a screenshot shown on a card, so that it can be read: left, top, width of the part, width of the whole picture.
CROP = {
    "hub-systeme": (246, 136, 405, 1200), "hub-systeme-linux": (296, 122, 405, 1190),
    "hub-reseau": (246, 136, 465, 1200), "hub-reseau-linux": (292, 66, 430, 1190),
    "hub-securite": (246, 136, 440, 1200), "hub-securite-linux": (290, 170, 480, 1190),
    "hub-utilitaires": (246, 136, 440, 1200), "hub-utilitaires-linux": (292, 366, 440, 1190),
    "hub-dev-linux": (0, 34, 800, 1190), "linux-command": (0, 30, 880, 1200),
    "pluriview": (276, 210, 670, 1280), "gamingview": (276, 210, 670, 1280), "cryptoview": (276, 210, 670, 1280),
}

# Apps that exist on one system only. key (picture name), repository, name, English, French
APPS = [
    ("qrtools", "QrTools", "QrTools",
     "QR codes for text, links, Wi-Fi and contacts, one by one or in batches.",
     "Codes QR pour du texte, un lien, le Wi-Fi ou un contact, un par un ou en lot."),
    ("unitconvert", "UnitConvert", "UnitConvert",
     "Units and currencies, with European Central Bank rates kept for offline use.",
     "Unités et devises, avec les taux de la Banque centrale européenne gardés hors ligne."),
    ("timetools", "TimeTools", "TimeTools",
     "Timestamp converter, stopwatch with laps, timers and Pomodoro.",
     "Convertisseur d'horodatage, chronomètre, minuteurs et Pomodoro."),
    ("localdock", "LocalDock", "LocalDock",
     "Starts and stops your development servers, and shows every open local port.",
     "Lance et arrête tes serveurs de développement, et montre chaque port local ouvert."),
    ("pixclean", "PixClean", "PixClean",
     "Removes the location and camera data hidden in your photos, without touching the image.",
     "Retire la position et les données d'appareil cachées dans tes photos, sans toucher à l'image."),
    ("localcrypt", "LocalCrypt", "LocalCrypt",
     "Encrypts text and files with AES-256-GCM, and keeps your keys in an encrypted vault.",
     "Chiffre textes et fichiers en AES-256-GCM, et garde tes clés dans un coffre chiffré."),
    ("canary", "Canary", "Canary",
     "Places bait files in your folders and warns you as soon as one changes, to catch ransomware early. Not an antivirus.",
     "Place des fichiers pièges dans tes dossiers et t'alerte dès que l'un d'eux change, pour repérer tôt un rançongiciel. Ce n'est pas un antivirus."),
    ("gamechangelog", "GameChangelog", "GameChangelog",
     "Patch notes and server status for your Steam games.",
     "Notes de mise à jour et état des serveurs de tes jeux Steam."),
    ("softtunes", "SoftTunes", "SoftTunes",
     "Gets Windows ready for a game session and measures FPS. Every change can be undone.",
     "Prépare Windows pour une session de jeu et mesure les FPS. Chaque changement s'annule."),
    ("voidblob", "VoidBlob", "VoidBlob",
     "A little blob on your desktop that reacts to your PC's memory, processor and disk.",
     "Une petite créature sur ton bureau qui réagit à la mémoire, au processeur et au disque."),
]

LINUX_APPS = [
    # Its releases stay on the Mr-Aurevo-X profile.
    ("crypto-tracker", "linux-flatpak-releases", "Crypto Tracker",
     "Follows your crypto portfolio: transactions, gains and losses, allocation, charts and price alerts.",
     "Suit ton portefeuille crypto : transactions, gains et pertes, répartition, graphiques et alertes de prix."),
    ("forge", "Forge-Linux", "Forge",
     "Extracts zip and tar archives, splits large files and checks SHA-256 sums.",
     "Extrait les archives zip et tar, découpe les gros fichiers et vérifie les empreintes SHA-256."),
    ("relay", "Relay-Linux", "Relay",
     "Saved rsync profiles, with a dry run before every real copy.",
     "Des profils rsync enregistrés, avec un essai à blanc avant la vraie copie."),
    ("diskloom", "Diskloom-Linux", "Diskloom",
     "How much space each Steam game and Proton prefix takes.",
     "La place prise par chaque jeu Steam et chaque préfixe Proton."),
    ("patchroll", "Patchroll-Linux", "Patchroll",
     "Patch notes and news for the games installed in your Steam library.",
     "Notes de mise à jour et actualités des jeux installés de ta bibliothèque Steam."),
    ("primer", "Primer-Linux", "Primer",
     "Proton launch options for each game, and the default audio output.",
     "Options de lancement Proton pour chaque jeu, et sortie audio par défaut."),
    ("runspill", "Runspill-Linux", "Runspill",
     "Steam and Proton logs, hardware temperatures and ping.",
     "Journaux Steam et Proton, températures du matériel et ping."),
    ("slagbin", "Slagbin-Linux", "Slagbin",
     "Cleans shader caches and orphan Proton prefixes, after you confirm.",
     "Nettoie les caches de shaders et les préfixes Proton orphelins, après ta confirmation."),
    ("vault", "Vault-Linux", "Vault",
     "Backs up and restores your game saves, with snapshots.",
     "Sauvegarde et restaure tes parties, avec des instantanés."),
]

# Small print under an app's description.
# More pictures of an app, shown small under its text. key: (picture name, what it shows)
MORE_SHOTS = {
    "crypto-tracker": [("crypto-tracker-transactions", "transactions"), ("crypto-tracker-allocation", "allocation"), ("crypto-tracker-charts", "charts")],
}

NOTES = {
    "crypto-tracker": ("The pictures are examples: the figures are made up.",
                       "Les photos sont à titre d'exemple : les chiffres sont fictifs."),
    "gamechangelog": ("Unofficial app, not affiliated with Valve, Steam, SteamDB or any game publisher.",
                      "Application non officielle, sans aucun lien avec Valve, Steam, SteamDB ni les éditeurs de jeux."),
}

AI_MAIN = ("ai-interact", "AI-Interact", "AI-Interact",
           "See what your AI assistants do, check it, undo it, and make them work together. For Claude Code, Codex and others. Source code only for now.",
           "Vois ce que font tes assistants IA, vérifie-le, annule-le et fais-les travailler ensemble. Pour Claude Code, Codex et d'autres. Code source seulement pour l'instant.")

# repository, name, English, French
AI_TOOLS = [
    ("agent-aftercare", "agent-aftercare",
     "Six skills for after the work: what the AI did, what it forgot, how to undo it.",
     "Six skills pour l'après : ce que l'IA a fait, ce qu'elle a oublié, comment l'annuler."),
    ("pc-blame", "pc-blame",
     "Finds what changed just before your PC started to misbehave.",
     "Trouve ce qui a changé juste avant que ton PC se mette à dérailler."),
    ("if-my-pc-dies", "if-my-pc-dies",
     "Lists what you would lose if your PC died tonight.",
     "Liste ce que tu perdrais si ton PC mourait ce soir."),
    ("describe-a-voice", "describe-a-voice",
     "Describe a voice in words, get it, and make it speak offline.",
     "Décris une voix avec des mots, obtiens-la et fais-la parler hors ligne."),
]

SMALL = [
    ("install-receipt", "Install Receipt",
     "A receipt after every install: what the program really added to your PC.",
     "Un ticket après chaque installation : ce que le programme a vraiment ajouté."),
    ("pidtown", "Pidtown",
     "Your PC as a 3D city, where every running program is a building.",
     "Ton PC en ville 3D, où chaque programme ouvert est un immeuble."),
    ("overwrapped", "Overwrapped",
     "Send a message that has to be unwrapped by hand, in the browser.",
     "Envoie un message à déballer à la main, dans le navigateur."),
    ("Mr-X-Sentinel", "Mr-X-Sentinel",
     "A Discord protection bot you host yourself, with a web dashboard.",
     "Un bot de protection Discord à héberger soi-même, avec un tableau de bord web."),
    ("FakeVPS", "FakeVPS",
     "A fake Ubuntu server on your own Linux PC, to rehearse before renting a real one.",
     "Un faux serveur Ubuntu sur ton PC Linux, pour répéter avant d'en louer un vrai."),
]

# The trees on the organisation page (English only). Each section: anchor, title, folders. Each folder: name, then its lines:
# icon, repository, name shown, badge ("release", or a word such as "source"), short description.
TREE = [
    ("ai", "AI", [
        ("app", [
            ("🤖", "AI-Interact", "AI-Interact", "source", "see, check and undo what your AI assistants do"),
        ]),
        ("plugin", [
            ("🧰", "agent-aftercare", "agent-aftercare", "source", "six skills for after the work"),
        ]),
        ("skills", [
            ("📋", "agent-did-what", "agent-did-what", "source", "what your AI agent did to your PC"),
            ("🤐", "stop-asking-me", "stop-asking-me", "source", "turns your usual answers into rules"),
            ("🔎", "pc-blame", "pc-blame", "source", "what changed just before your PC broke"),
            ("💾", "if-my-pc-dies", "if-my-pc-dies", "source", "what you would lose if your PC died tonight"),
        ]),
        ("guide", [
            ("🎤", "describe-a-voice", "describe-a-voice", "guide", "describe a voice, get it, use it offline"),
        ]),
    ]),
    ("windows", "Windows", [
        ("pc-command", [
            ("💻", "Hub-Systeme", "System", "release", "cleanup · disk map · memory · processes · uninstall"),
            ("📡", "Hub-Reseau", "Network", "release", "firewall · DNS · live connections · Wi-Fi"),
            ("🔒", "Hub-Securite", "Security", "release", "permissions · certificates · Git · Windows audit"),
            ("🧰", "Hub-Utilitaires", "Utilities", "release", "text · passwords · PDF · archives · images"),
        ]),
        ("everyday", [
            ("📊", "Dashboard", "Dashboard", "release", "CPU · GPU · RAM · fans · storage · network, live"),
            ("📱", "QrTools", "QrTools", "release", "QR codes, one by one or in batches"),
            ("📐", "UnitConvert", "UnitConvert", "release", "units and currencies, also offline"),
            ("⏰", "TimeTools", "TimeTools", "release", "timestamps · stopwatch · timers · Pomodoro"),
            ("⚓", "LocalDock", "LocalDock", "release", "your development servers and open local ports"),
            ("🧾", "install-receipt", "Install Receipt", "release", "a receipt of what every install really added"),
        ]),
        ("privacy", [
            ("📷", "PixClean", "PixClean", "release", "removes the location and camera data in photos"),
            ("🔐", "LocalCrypt", "LocalCrypt", "release", "encrypts text and files (AES-256-GCM)"),
            ("🐤", "Canary", "Canary", "release", "bait files that catch ransomware early"),
        ]),
        ("news", [
            ("📰", "PluriView-Releases", "PluriView", "release", "Belgium · France · Luxembourg · EU · world"),
            ("🎮", "GamingView-Releases", "GamingView", "release", "games · AI · computing · hardware"),
            ("🪙", "CryptoView-Releases", "CryptoView", "release", "crypto news and prices"),
        ]),
        ("games-and-fun", [
            ("📋", "GameChangelog", "GameChangelog", "release", "patch notes for your Steam games (unofficial)"),
            ("⚡", "SoftTunes", "SoftTunes", "release", "gets Windows ready to play, measures FPS"),
            ("🫧", "VoidBlob", "VoidBlob", "release", "a desktop blob that reacts to your PC"),
            ("🌃", "pidtown", "Pidtown", "release", "your PC as a 3D city"),
            ("🎁", "overwrapped", "Overwrapped", "online", "a message to unwrap by hand, in the browser"),
        ]),
    ]),
    ("linux", "Linux", [
        ("hubs", [
            ("💻", "Hub-Systeme-Linux", "System Hub", "release", "health · processes · packages · disks · logs"),
            ("📡", "Hub-Reseau-Linux", "Network Hub", "release", "interfaces · traffic · local scan · VPN"),
            ("🔒", "Hub-Securite-Linux", "Security Hub", "release", "audit · hardening · certificates · permissions"),
            ("🧰", "Hub-Utilitaires-Linux", "Utilities Hub", "release", "search · hashes · PDF · images · disk map"),
            ("🔧", "Hub-Dev-Linux", "Dev Hub", "release", "development servers · ports · JSON · .env"),
            ("🎛️", "Linux-Command", "Linux Command", "release", "every Linux app on one screen (optional)"),
        ]),
        ("everyday", [
            ("📊", "Dashboard-Linux", "Dashboard", "release", "CPU · GPU · RAM · disks · network, live"),
            ("📈", "linux-flatpak-releases", "Crypto Tracker", "release", "your crypto portfolio: gains · charts · alerts"),
            ("📦", "Forge-Linux", "Forge", "release", "extract · split · SHA-256"),
            ("🔁", "Relay-Linux", "Relay", "release", "rsync profiles with a dry run"),
        ]),
        ("news", [
            ("📰", "PluriView-Linux", "PluriView", "release", "Belgium · France · Luxembourg · EU · world"),
            ("🎮", "GamingView-Linux", "GamingView", "release", "games · AI · computing · hardware"),
            ("🪙", "CryptoView-Linux", "CryptoView", "release", "crypto news and prices"),
        ]),
        ("steam-and-proton", [
            ("💽", "Diskloom-Linux", "Diskloom", "release", "disk use per Steam game and Proton prefix"),
            ("📜", "Patchroll-Linux", "Patchroll", "release", "patch notes for your Steam library"),
            ("🎚️", "Primer-Linux", "Primer", "release", "Proton launch options per game"),
            ("🌡️", "Runspill-Linux", "Runspill", "release", "Steam and Proton logs · temperatures · ping"),
            ("🧹", "Slagbin-Linux", "Slagbin", "release", "shader caches and orphan Proton prefixes"),
            ("💾", "Vault-Linux", "Vault", "release", "game save backups with snapshots"),
        ]),
    ]),
    ("self-hosted", "Self-hosted", [
        ("servers", [
            ("👮", "Mr-X-Sentinel", "Mr-X-Sentinel", "release", "a Discord protection bot with a web dashboard"),
            ("🖥️", "FakeVPS", "FakeVPS", "release", "a fake Ubuntu server on your Linux PC, to rehearse"),
        ]),
    ]),
]

# Crypto Tracker for Linux stays on the Mr-Aurevo-X profile.
LINUX = "https://github.com/Mr-Aurevo-X/linux-flatpak-releases"
DISCORD = "https://discord.com/users/406891052516114442"
YOUTUBE = "https://www.youtube.com/@MrAurevoYT"
TIKTOK = "https://www.tiktok.com/@mraurevo"
GITHUB = "https://github.com/MrAurevo"
SITE = "https://mraurevo.com"

# Contact address. The page spells it "name [at] domain" and site.js puts it back together, to slow down spam robots.
MAIL = "contact@mraurevo.com"

# Visit counter (goatcounter.com, no cookies): the code in https://CODE.goatcounter.com. Empty: nothing is counted.
COUNTER = "mraurevo"
# Shows the total at the bottom of the page, copied every 3 hours by .github/workflows/visits.yml.
# Also needs "Allow adding visitor counts on your website" in GoatCounter.
COUNTER_VISIBLE = True

# Same addresses as on the Mr-Aurevo-X profile. Never retype one: copy it.
WALLETS = [
    ("BTC", "Bitcoin", "bc1ql2wj4spehf2zu40329lspr9a3thzuy9gyy4xm7"),
    ("ETH", "Ethereum", "0x21daa0434976FDA8C4Ce6fA494602e734f051e21"),
    ("HYPE", "Hyperliquid (EVM)", "0x21daa0434976FDA8C4Ce6fA494602e734f051e21"),
    ("SOL", "Solana", "E1MoayFrzC6Phe4g17Qfswub8hk1ytnp8Db8qguqPdv1"),
    ("USDT", "Tron (TRC-20)", "TKVvKinR4Ksrs2f8AN5NuVeysmizmh42Ch"),
    ("USDC", "Solana", "E1MoayFrzC6Phe4g17Qfswub8hk1ytnp8Db8qguqPdv1"),
    ("BCH", "Bitcoin Cash", "bitcoincash:qrdwzcg372fvahkk0rz7y8mrr0fnaw2ygg5fk6mfke"),
    ("LTC", "Litecoin", "ltc1qmnm2j2nn59ycnhk3x0t33c24fpxlxjxrxha2mj"),
    ("DOGE", "Dogecoin", "D7649yHmrYMCGcfFfoKVxyAAot45HCmAVp"),
    ("XRP", "XRP Ledger", "rEtVrJSb3BTANFKT2aTCS9jUahp74v3U6K"),
    ("XLM", "Stellar", "GDISSPFVTPNKMVMX5OSNJBLS2DYBMP4ZTBPRSORHWXI4NJHFS5KKSBRN"),
]
