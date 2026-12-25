import os, json, time, threading, urllib.request, urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer

TOKEN = os.environ.get("BOT_TOKEN") or os.environ.get("TOKEN") or os.environ.get("TELEGRAM_TOKEN") or os.environ.get("TELEGRAM_BOT_TOKEN")
ADMIN = os.environ.get("ADMIN_ID") or os.environ.get("ADMIN_CHAT_ID") or os.environ.get("OWNER_ID")
API = f"https://api.telegram.org/bot{TOKEN}"

APPS = [
    ("WhatsApp", "https://play.google.com/store/apps/details?id=com.whatsapp"),
    ("Telegram", "https://play.google.com/store/apps/details?id=org.telegram.messenger"),
    ("Facebook", "https://play.google.com/store/apps/details?id=com.facebook.katana"),
    ("Messenger", "https://play.google.com/store/apps/details?id=com.facebook.orca"),
    ("YouTube", "https://play.google.com/store/apps/details?id=com.google.android.youtube"),
    ("CapCut", "https://play.google.com/store/apps/details?id=com.lemon.lvoverseas"),
    ("Canva", "https://play.google.com/store/apps/details?id=com.canva.editor"),
    ("bKash", "https://play.google.com/store/apps/details?id=com.bKash.customerapp"),
    ("Nagad", "https://play.google.com/store/apps/details?id=com.konasl.nagad"),
    ("Google Drive", "https://play.google.com/store/apps/details?id=com.google.android.apps.docs"),
]
GAMES = [
    ("PUBG Mobile", "https://play.google.com/store/apps/details?id=com.tencent.ig"),
    ("Free Fire", "https://play.google.com/store/apps/details?id=com.dts.freefireth"),
    ("Roblox", "https://play.google.com/store/apps/details?id=com.roblox.client"),
    ("Ludo King", "https://play.google.com/store/apps/details?id=com.ludo.king"),
    ("8 Ball Pool", "https://play.google.com/store/apps/details?id=com.miniclip.eightballpool"),
    ("Subway Surfers", "https://play.google.com/store/apps/details?id=com.kiloo.subwaysurf"),
    ("Candy Crush", "https://play.google.com/store/apps/details?id=com.king.candycrushsaga"),
    ("Temple Run 2", "https://play.google.com/store/apps/details?id=com.imangi.templerun2"),
    ("Hill Climb Racing", "https://play.google.com/store/apps/details?id=com.fingersoft.hillclimb"),
    ("Minecraft", "https://play.google.com/store/apps/details?id=com.mojang.minecraftpe"),
]
PREMIUM_APPS = [
    # --- ভিডিও ও ফটো এডিটিং (Pro / Paid Features) ---
    ("Adobe Lightroom", "https://play.google.com/store/apps/details?id=com.adobe.lrmobile"),
    ("Adobe Premiere Rush", "https://play.google.com/store/apps/details?id=com.adobe.premiererush.videoeditor"),
    ("Adobe Photoshop Express", "https://play.google.com/store/apps/details?id=com.adobe.psmobile"),
    ("Alight Motion", "https://play.google.com/store/apps/details?id=com.alightcreative.motion"),
    ("KineMaster", "https://play.google.com/store/apps/details?id=com.nexstreaming.app.kinemasterfree"),
    ("CapCut", "https://play.google.com/store/apps/details?id=com.lemon.lvoverseas"),
    ("InShot", "https://play.google.com/store/apps/details?id=com.camerasideas.instashot"),
    ("Picsart", "https://play.google.com/store/apps/details?id=com.picsart.studio"),
    ("Remini", "https://play.google.com/store/apps/details?id=com.bigwinepot.nwdn.international"),
    ("Facetune", "https://play.google.com/store/apps/details?id=com.lightricks.facetune.free"),
    ("LumaFusion", "https://play.google.com/store/apps/details?id=com.luma_touch.lumafusion"),
    ("PowerDirector", "https://play.google.com/store/apps/details?id=com.cyberlink.powerdirector.DRA140225_01"),
    ("Filmora", "https://play.google.com/store/apps/details?id=com.wondershare.filmorago"),
    ("Canva", "https://play.google.com/store/apps/details?id=com.canva.editor"),
    ("VSCO", "https://play.google.com/store/apps/details?id=com.vsco.cam"),

    # --- প্রোডাক্টিভিটি, অফিস ও এআই (AI) ---
    ("ChatGPT", "https://play.google.com/store/apps/details?id=com.openai.chatgpt"),
    ("Notion", "https://play.google.com/store/apps/details?id=notion.id"),
    ("CamScanner", "https://play.google.com/store/apps/details?id=com.intsig.camscanner"),
    ("Microsoft 365 (Office)", "https://play.google.com/store/apps/details?id=com.microsoft.office.officehubrow"),
    ("Grammarly", "https://play.google.com/store/apps/details?id=com.grammarly.android.keyboard"),
    ("Evernote", "https://play.google.com/store/apps/details?id=com.evernote"),
    ("Nova Launcher Prime", "https://play.google.com/store/apps/details?id=com.teslacoilsw.launcher.prime"),
    ("Tasker", "https://play.google.com/store/apps/details?id=net.dinglisch.android.taskerm"),
    ("KWGT Kustom Widget", "https://play.google.com/store/apps/details?id=org.kustom.widget"),

    # --- বিনোদন, মিউজিক ও স্ট্রিমিং ---
    ("Spotify", "https://play.google.com/store/apps/details?id=com.spotify.music"),
    ("Netflix", "https://play.google.com/store/apps/details?id=com.netflix.mediaclient"),
    ("Amazon Prime Video", "https://play.google.com/store/apps/details?id=com.amazon.avod.thirdpartyclient"),
    ("YouTube Music", "https://play.google.com/store/apps/details?id=com.google.android.apps.youtube.music"),
    ("Hoichoi", "https://play.google.com/store/apps/details?id=com.viewlift.hoichoi"),
    ("Chorki", "https://play.google.com/store/apps/details?id=com.prothomalo.chorki"),
    ("Poweramp Music Player", "https://play.google.com/store/apps/details?id=com.maxmpz.audioplayer"),

    # --- সিকিউরিটি, ভিপিএন ও ইউটিলিটি ---
    ("NordVPN", "https://play.google.com/store/apps/details?id=com.nordvpn.android"),
    ("ExpressVPN", "https://play.google.com/store/apps/details?id=com.expressvpn.vpn"),
    ("Truecaller", "https://play.google.com/store/apps/details?id=com.truecaller"),
    ("SD Maid Pro", "https://play.google.com/store/apps/details?id=eu.thedarken.sdm.unlocker"),
    ("Solid Explorer", "https://play.google.com/store/apps/details?id=pl.solidexplorer2"),
    ("MX Player Pro", "https://play.google.com/store/apps/details?id=com.mxtech.videoplayer.pro"),
    ("1Password", "https://play.google.com/store/apps/details?id=com.agilebits.onepassword"),
    ("Duolingo", "https://play.google.com/store/apps/details?id=com.duolingo"),
    ("Telegram", "https://play.google.com/store/apps/details?id=org.telegram.messenger"),
]
def send(chat, text, kb=None):
    data = {"chat_id": chat, "text": text}
    if kb: data["reply_markup"] = json.dumps(kb)
    req = urllib.request.Request(API + "/sendMessage", data=urllib.parse.urlencode(data).encode())
    try: urllib.request.urlopen(req, timeout=20)
    except Exception as e: print("send error", e, flush=True)

MENU = {"keyboard": [[{"text": "Premium Apps"}, {"text": "Games"}], [{"text": "Request App"}, {"text": "Support"}]], "resize_keyboard": True}

def show_list(chat, title, items):
    if not items:
        send(chat, f"{title}\n\nEkhono kichu add hoyni. /request likhe app er naam pathao, jemon: /request CapCut", MENU)
    else:
        lines = [title, ""] + [f"{i}. {n}\n{l}" for i, (n, l) in enumerate(items, 1)]
        send(chat, "\n\n".join(lines), MENU)

def handle(msg):
    chat = msg["chat"]["id"]
    name = msg.get("from", {}).get("first_name", "")
    text = (msg.get("text") or "").strip()
    low = text.lower()
    print("msg:", chat, text, flush=True)
    if low.startswith("/start"):
        send(chat, "Welcome to Drak Apps! App er naam likhe pathao. Example: CapCut", MENU)
    elif low.startswith("/apps") or low == "premium apps":
        show_list(chat, "Premium Apps List", APPS)
    elif low.startswith("/games") or low == "games":
        show_list(chat, "Premium Games List", GAMES)
    elif low.startswith("/request") or low == "request app":
        app = text[8:].strip() if low.startswith("/request") else ""
        if not app:
            send(chat, "App er naam shoho likho. Example: /request CapCut", MENU)
        else:
            send(chat, "Request pathano hoise. Admin dekhbe.", MENU)
            if ADMIN: send(ADMIN, f"New Request\nApp: {app}\nFrom: {name} ({chat})")
    elif low.startswith("/support") or low == "support":
        send(chat, "Support er jonno ekhane tomar problem likhe pathao, admin er kache chole jabe.", MENU)
        if ADMIN and str(chat) != str(ADMIN):
            send(ADMIN, f"Support message\nFrom: {name} ({chat})")
    elif text:
        found = [(n, l) for n, l in APPS + GAMES if low in n.lower()]
        if found:
            send(chat, "\n\n".join(f"{n}\n{l}" for n, l in found), MENU)
        else:
            send(chat, f"'{text}' ekhono nai. Chaile /request {text} likhe request pathao.", MENU)
            if ADMIN and str(chat) != str(ADMIN):
                send(ADMIN, f"Search (not found): {text}\nFrom: {name} ({chat})")

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.end_headers(); self.wfile.write(b"ok")
    def log_message(self, *a): pass

threading.Thread(target=lambda: HTTPServer(("0.0.0.0", int(os.environ.get("PORT", 10000))), H).serve_forever(), daemon=True).start()
print("Bot starting...", flush=True)
offset = 0
while True:
    try:
        with urllib.request.urlopen(f"{API}/getUpdates?timeout=30&offset={offset}", timeout=40) as r:
            for u in json.load(r).get("result", []):
                offset = u["update_id"] + 1
                if "message" in u: handle(u["message"])
    except Exception as e:
        print("poll error", e, flush=True); time.sleep(5)
