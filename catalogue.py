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
]


def owner(repo):
    return "MrAurevo" if repo in MOVED else "Mr-Aurevo-X"


CATEGORIES = [
    ("tools", "Everyday tools", "Outils du quotidien"),
    ("privacy", "Privacy", "Vie privée"),
    ("news", "News", "Actualités"),
    ("play", "Games and fun", "Jeux et détente"),
]

# key (picture name), repository, name, category, English, French
FEATURED = ("dashboard", "Dashboard", "Dashboard",
            "Your PC at a glance: processor, graphics card, memory, fans, storage, battery and network, live. It reads the sensors and never changes a setting.",
            "Ton PC d'un coup d'œil : processeur, carte graphique, mémoire, ventilateurs, stockage, batterie et réseau, en direct. Il lit les capteurs et ne change aucun réglage.")

HUBS = [
    ("hub-systeme", "Hub-Systeme", "System", "Système",
     "Cleanup, disk map, memory, processes and clean uninstall.",
     "Ménage, carte du disque, mémoire, processus et désinstallation propre."),
    ("hub-reseau", "Hub-Reseau", "Network", "Réseau",
     "Firewall, DNS, live connections, traffic alerts and Wi-Fi profiles.",
     "Pare-feu, DNS, connexions en direct, alertes de trafic et profils Wi-Fi."),
    ("hub-securite", "Hub-Securite", "Security", "Sécurité",
     "File permissions, certificates, Git repositories and a Windows audit. Not an antivirus.",
     "Droits des fichiers, certificats, dépôts Git et audit de Windows. Ce n'est pas un antivirus."),
    ("hub-utilitaires", "Hub-Utilitaires", "Utilities", "Utilitaires",
     "Text, clipboard, passwords, PDF, archives, batch rename and images.",
     "Texte, presse-papiers, mots de passe, PDF, archives, renommage en lot et images."),
]

APPS = [
    ("qrtools", "QrTools", "QrTools", "tools",
     "QR codes for text, links, Wi-Fi and contacts, one by one or in batches.",
     "Codes QR pour du texte, un lien, le Wi-Fi ou un contact, un par un ou en lot."),
    ("unitconvert", "UnitConvert", "UnitConvert", "tools",
     "Units and currencies, with European Central Bank rates kept for offline use.",
     "Unités et devises, avec les taux de la Banque centrale européenne gardés hors ligne."),
    ("timetools", "TimeTools", "TimeTools", "tools",
     "Timestamp converter, stopwatch with laps, timers and Pomodoro.",
     "Convertisseur d'horodatage, chronomètre, minuteurs et Pomodoro."),
    ("localdock", "LocalDock", "LocalDock", "tools",
     "Starts and stops your development servers, and shows every open local port.",
     "Lance et arrête tes serveurs de développement, et montre chaque port local ouvert."),
    ("pixclean", "PixClean", "PixClean", "privacy",
     "Removes the location and camera data hidden in your photos, without touching the image.",
     "Retire la position et les données d'appareil cachées dans tes photos, sans toucher à l'image."),
    ("localcrypt", "LocalCrypt", "LocalCrypt", "privacy",
     "Encrypts text and files with AES-256-GCM, and keeps your keys in an encrypted vault.",
     "Chiffre textes et fichiers en AES-256-GCM, et garde tes clés dans un coffre chiffré."),
    ("canary", "Canary", "Canary", "privacy",
     "Places bait files in your folders and warns you as soon as one changes, to catch ransomware early. Not an antivirus.",
     "Place des fichiers pièges dans tes dossiers et t'alerte dès que l'un d'eux change, pour repérer tôt un rançongiciel. Ce n'est pas un antivirus."),
    ("pluriview", "PluriView-Releases", "PluriView", "news",
     "News from Belgium, France, Luxembourg, the EU and the world, grouped by story.",
     "L'actualité de Belgique, de France, du Luxembourg, de l'UE et du monde, regroupée par sujet."),
    ("gamingview", "GamingView-Releases", "GamingView", "news",
     "A daily digest of games, AI, computing and hardware news.",
     "Le journal du jeu vidéo, de l'IA, de l'informatique et du matériel."),
    ("cryptoview", "CryptoView-Releases", "CryptoView", "news",
     "Crypto news and prices in one local reader.",
     "Actualités et cours des cryptomonnaies dans un lecteur local."),
    ("gamechangelog", "GameChangelog", "GameChangelog", "play",
     "Patch notes and server status for your Steam games.",
     "Notes de mise à jour et état des serveurs de tes jeux Steam."),
    ("softtunes", "SoftTunes", "SoftTunes", "play",
     "Gets Windows ready for a game session and measures FPS. Every change can be undone.",
     "Prépare Windows pour une session de jeu et mesure les FPS. Chaque changement s'annule."),
    ("voidblob", "VoidBlob", "VoidBlob", "play",
     "A little blob on your desktop that reacts to your PC's memory, processor and disk.",
     "Une petite créature sur ton bureau qui réagit à la mémoire, au processeur et au disque."),
]

# Small print under an app's description.
NOTES = {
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
]

# The tree on the organisation page (English only). Each folder: name, then its lines:
# icon, repository, name shown, badge ("release", or a word such as "source"), short description.
TREE = [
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
    ("ai", [
        ("🤖", "AI-Interact", "AI-Interact", "source", "see, check and undo what your AI assistants do"),
        ("🧰", "agent-aftercare", "agent-aftercare", "source", "six skills for after the work"),
        ("🔎", "pc-blame", "pc-blame", "source", "what changed just before your PC broke"),
        ("📋", "agent-did-what", "agent-did-what", "source", "what your AI agent did to your PC"),
        ("🤐", "stop-asking-me", "stop-asking-me", "source", "turns your usual answers into rules"),
        ("💾", "if-my-pc-dies", "if-my-pc-dies", "source", "what you would lose if your PC died tonight"),
        ("🎤", "describe-a-voice", "describe-a-voice", "guide", "describe a voice, get it, use it offline"),
    ]),
    ("self-hosted", [
        ("👮", "Mr-X-Sentinel", "Mr-X-Sentinel", "release", "a Discord protection bot with a web dashboard"),
    ]),
]

LINUX = "https://github.com/Mr-Aurevo-X#user-content-linux"
DISCORD = "https://discord.com/users/406891052516114442"
YOUTUBE = "https://www.youtube.com/@MrAurevoYT"
TIKTOK = "https://www.tiktok.com/@mraurevo"
GITHUB = "https://github.com/MrAurevo"
SITE = "https://mraurevo.com"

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
