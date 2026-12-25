import os, json, time, threading, urllib.request, urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer

TOKEN = os.environ.get("BOT_TOKEN") or os.environ.get("TOKEN") or os.environ.get("TELEGRAM_TOKEN") or os.environ.get("TELEGRAM_BOT_TOKEN")
ADMIN = int(os.environ.get("ADMIN_ID") or "8519245020")
API = f"https://api.telegram.org/bot{TOKEN}"
CHANNEL_USERNAME = "@alaminvai201"
CHANNEL_LINK = "https://t.me/alaminvai201"
ADMIN_PASS = os.environ.get("ADMIN_PASS", "drak1234")  # চাইলে আপনার গোপন পাসওয়ার্ড দিন
USERS = set()
ACTIVITY_LOGS = []

def log_activity(user_id, name, action):
    USERS.add(str(user_id))
    # বাংলাদেশ সময় (UTC + 6 ঘণ্টা)
    bd_time = time.strftime("%I:%M %p", time.gmtime(time.time() + 6 * 3600))
    ACTIVITY_LOGS.insert(0, {
        "user_id": str(user_id),
        "name": name,
        "action": action,
        "time": bd_time
    })
    if len(ACTIVITY_LOGS) > 50:
        ACTIVITY_LOGS.pop()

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
    ("Instagram", "https://play.google.com/store/apps/details?id=com.instagram.android"),
    ("TikTok", "https://play.google.com/store/apps/details?id=com.zhiliaoapp.musically"),
    ("Snapchat", "https://play.google.com/store/apps/details?id=com.snapchat.android"),
    ("imo", "https://play.google.com/store/apps/details?id=com.imo.android.imoim"),
    ("Discord", "https://play.google.com/store/apps/details?id=com.discord"),
    ("X (Twitter)", "https://play.google.com/store/apps/details?id=com.twitter.android"),
    ("LinkedIn", "https://play.google.com/store/apps/details?id=com.linkedin.android"),
    ("Pinterest", "https://play.google.com/store/apps/details?id=com.pinterest"),
    ("Reddit", "https://play.google.com/store/apps/details?id=com.reddit.frontpage"),
    ("Rocket", "https://play.google.com/store/apps/details?id=com.dbbl.mbs.apps.main"),
    ("Upay", "https://play.google.com/store/apps/details?id=bd.com.upay.customer"),
    ("Daraz", "https://play.google.com/store/apps/details?id=com.daraz.android"),
    ("Pathao", "https://play.google.com/store/apps/details?id=com.pathao.user"),
    ("Uber", "https://play.google.com/store/apps/details?id=com.ubercab"),
    ("Foodpanda", "https://play.google.com/store/apps/details?id=com.global.foodpanda.android"),
    ("Ridmik Keyboard", "https://play.google.com/store/apps/details?id=ridmik.keyboard"),
    ("Toffee", "https://play.google.com/store/apps/details?id=com.banglalink.toffee"),
    ("Google Chrome", "https://play.google.com/store/apps/details?id=com.android.chrome"),
    ("Google Maps", "https://play.google.com/store/apps/details?id=com.google.android.apps.maps"),
    ("Google Translate", "https://play.google.com/store/apps/details?id=com.google.android.apps.translate"),
    ("Gmail", "https://play.google.com/store/apps/details?id=com.google.android.gm"),
    ("Google Photos", "https://play.google.com/store/apps/details?id=com.google.android.apps.photos"),
    ("Google Gemini", "https://play.google.com/store/apps/details?id=com.google.android.apps.bard"),
    ("Zoom", "https://play.google.com/store/apps/details?id=us.zoom.videomeetings"),
    ("VLC", "https://play.google.com/store/apps/details?id=org.videolan.vlc"),
    ("MX Player", "https://play.google.com/store/apps/details?id=com.mxtech.videoplayer.ad"),
    ("SHAREit", "https://play.google.com/store/apps/details?id=com.lenovo.anyshare.gps"),
    ("Zapya", "https://play.google.com/store/apps/details?id=com.dewmobile.kuaiya.play"),
    ("Snapseed", "https://play.google.com/store/apps/details?id=com.niksoftware.snapseed"),
    ("VN Video Editor", "https://play.google.com/store/apps/details?id=com.frontrow.vlog"),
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
    ("Minecraft", "https://play.google.com/store/apps/details?id=com.mojang.minecraftpe"),("Free Fire MAX", "https://play.google.com/store/apps/details?id=com.dts.freefiremax"),
    ("PUBG Mobile Lite", "https://play.google.com/store/apps/details?id=com.tencent.iglite"),
    ("Call of Duty Mobile", "https://play.google.com/store/apps/details?id=com.activision.callofduty.shooter"),
    ("Blood Strike", "https://play.google.com/store/apps/details?id=com.netease.newspike"),
    ("Standoff 2", "https://play.google.com/store/apps/details?id=com.axlebolt.standoff2"),
    ("Clash of Clans", "https://play.google.com/store/apps/details?id=com.supercell.clashofclans"),
    ("Clash Royale", "https://play.google.com/store/apps/details?id=com.supercell.clashroyale"),
    ("Brawl Stars", "https://play.google.com/store/apps/details?id=com.supercell.brawlstars"),
    ("Mobile Legends", "https://play.google.com/store/apps/details?id=com.mobile.legends"),
    ("eFootball", "https://play.google.com/store/apps/details?id=jp.konami.pesam"),
    ("EA SPORTS FC Mobile", "https://play.google.com/store/apps/details?id=com.ea.gp.fifamobile"),
    ("Dream League Soccer", "https://play.google.com/store/apps/details?id=com.firsttouchgames.dls7"),
    ("Real Cricket 24", "https://play.google.com/store/apps/details?id=com.nautilus.realcricket"),
    ("Carrom Pool", "https://play.google.com/store/apps/details?id=com.miniclip.carrom"),
    ("Among Us", "https://play.google.com/store/apps/details?id=com.innersloth.spacemafia"),
    ("Stumble Guys", "https://play.google.com/store/apps/details?id=com.kitkagames.fallbuddies"),
    ("Asphalt 9", "https://play.google.com/store/apps/details?id=com.gameloft.android.ANMP.GloftA9HM"),
    ("Hill Climb Racing 2", "https://play.google.com/store/apps/details?id=com.fingersoft.hcr2"),
    ("Car Parking Multiplayer", "https://play.google.com/store/apps/details?id=com.olzhas.carparking.multyplayer"),
    ("Bus Simulator Indonesia", "https://play.google.com/store/apps/details?id=com.maleo.bussimulatorid"),
    ("Traffic Rider", "https://play.google.com/store/apps/details?id=com.skgames.trafficrider"),
    ("Dr. Driving", "https://play.google.com/store/apps/details?id=com.ansangha.drdriving"),
    ("Shadow Fight 2", "https://play.google.com/store/apps/details?id=com.nekki.shadowfight"),
    ("Shadow Fight 3", "https://play.google.com/store/apps/details?id=com.nekki.shadowfight3"),
    ("Sniper 3D", "https://play.google.com/store/apps/details?id=com.fungames.sniper3d"),
    ("Talking Tom Gold Run", "https://play.google.com/store/apps/details?id=com.outfit7.talkingtomgoldrun"),
    ("Plants vs. Zombies", "https://play.google.com/store/apps/details?id=com.ea.game.pvzfree_row"),
    ("Angry Birds 2", "https://play.google.com/store/apps/details?id=com.rovio.baba"),
    ("Fruit Ninja", "https://play.google.com/store/apps/details?id=com.halfbrick.fruitninjafree"),
    ("Granny", "https://play.google.com/store/apps/details?id=com.dvloper.granny"),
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
def is_subscribed(user_id):
    try:
        url = f"{API}/getChatMember?chat_id={CHANNEL_USERNAME}&user_id={user_id}"
        with urllib.request.urlopen(url, timeout=10) as r:
            status = json.load(r).get("result", {}).get("status", "")
            return status in ["member", "administrator", "creator"]
    except Exception as e:
        print("sub check error:", e, flush=True)
        return False

def send_force_sub(chat):
    text = (
        "⚠️ বটটি ব্যবহার করতে হলে আগে নিচের ৩টি ধাপ সম্পন্ন করুন!\n\n"
        "১. প্রথমে 'Create Account / Register' বাটনে ক্লিক করে একটি অ্যাকাউন্ট তৈরি করুন।\n"
        "২. এরপর আমাদের টেলিগ্রাম চ্যানেল জয়েন ও ফেসবুক পেজটি ফলো করুন।\n"
        "৩. সবশেষে 'Joined / Verify' বাটনে ক্লিক করুন।"
    )
    kb = {
        "inline_keyboard": [
            [{"text": "📝 Create Account / Register", "url": "https://bdx075.7asbd66.com/register.html"}],
            [{"text": "📢 Join Telegram Channel", "url": "https://t.me/alaminvai201"}],
            [{"text": "📘 Follow Facebook Page", "url": "https://www.facebook.com/share/1D5HFZaiwR/"}],
            [{"text": "✅ Joined / Verify", "callback_data": "verify_sub"}]
        ]
    }
    send(chat, text, kb)

def send_welcome(chat, name="বন্ধু"):
    text = (
        f"👋 স্বাগতম, {name}!\n\n"
        "🚀 Drak Apps Bot-এ আপনি সব অফিশিয়াল অ্যাপস, গেমস ও প্রিমিয়াম অ্যাপসের লিংক পাবেন।\n\n"
        "• নিচের বাটনগুলো থেকে ক্যাটাগরি বেছে নিন।\n"
        "• অথবা সরাসরি অ্যাপ/গেমের নাম লিখে পাঠান।\n"
        "• কোনো অ্যাপ না পেলে /request অ্যাপের_নাম লিখুন।\n\n"
        "👨‍💻 অ্যাডমিন: @AlaminVaiofficial"
    )
    send(chat, text, MENU)
def handle(msg):
    chat = msg["chat"]["id"]
    name = msg.get("from", {}).get("first_name", "")
    text = (msg.get("text") or "").strip()
    low = text.lower()
    print("msg:", chat, text, flush=True)
    if text:
        log_activity(chat, name, text)
    if not is_subscribed(msg.get("from", {}).get("id", chat)):
      send_force_sub(chat)
      return
    if low.startswith("/start"):
      send_welcome(chat, name)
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
    elif low in ["/talk", "/workspace"]:
        if ADMIN and str(chat) == str(ADMIN):
            kb = {
                "inline_keyboard": [
                    [{"text": "🚀 Open Workspace", "web_app": {"url": "https://drak-apps-bot.onrender.com/workspace"}}]
                ]
            }
            send(chat, "🔒 অ্যাডমিন প্যানেল:\nনিচের বাটনে ক্লিক করে সরাসরি ওয়ার্কস্পেস ওপেন করুন।", kb)
        else:
            send(chat, "⛔ দুঃখিত! এই অপশনটি শুধুমাত্র অ্যাডমিনের জন্য সংরক্ষিত।")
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
        if self.path == "/workspace":
            try:
                with open("templates/index.html", "rb") as f:
                    data = f.read()
                self.send_response(200)
                self.send_header("Content-type", "text/html; charset=utf-8")
                self.end_headers()
                self.wfile.write(data)
            except Exception as e:
                self.send_response(404)
                self.end_headers()
                self.wfile.write(f"Error loading page: {e}".encode("utf-8"))
        elif self.path.startswith("/api/logs"):
            key = self.path.split("key=")[-1] if "key=" in self.path else ""
            if key != ADMIN_PASS:
                self.send_response(401)
                self.end_headers()
                return
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            payload = {
                "logs": ACTIVITY_LOGS,
                "total_users": len(USERS),
                "total_items": len(APPS) + len(GAMES)
            }
            self.wfile.write(json.dumps(payload).encode())
        else:
                self.send_response(200)
                self.end_headers()
                self.wfile.write(b"Bot is running!")
    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length).decode() or "{}")
        if body.get("key") != ADMIN_PASS:
            self.send_response(401)
            self.end_headers()
            return

        resp = {"ok": False}
        if self.path == "/api/reply":
            send(body["user_id"], body["text"])
            resp = {"ok": True}
        elif self.path == "/api/broadcast":
            sent = 0
            for uid in list(USERS):
                try:
                    send(uid, body["text"])
                    sent += 1
                except Exception:
                    pass
            resp = {"ok": True, "sent": sent}
        elif self.path == "/api/add_item":
            item = (body["name"], body["link"])
            if body["type"] == "app":
                APPS.append(item)
            else:
                GAMES.append(item)
            resp = {"ok": True}

        self.send_response(200)
        self.send_header("Content-type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(resp).encode())        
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
                if "callback_query" in u:
                    cb = u["callback_query"]
                    cid = cb["message"]["chat"]["id"]
                    uid = cb["from"]["id"]
                    uname = cb["from"].get("first_name", "বন্ধু")
                    if cb.get("data") == "verify_sub":
                        if is_subscribed(uid):
                            send_welcome(cid, uname)
                        else:
                            urllib.request.urlopen(f"{API}/answerCallbackQuery?callback_query_id={cb['id']}&text=Age%20channel%20e%20join%20korun!&show_alert=true", timeout=10)
                            
    except Exception as e:
        print("poll error", e, flush=True); time.sleep(5)
