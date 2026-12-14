#!/usr/bin/env python3
"""Kosher Tek site backend (stdlib only), listens on 127.0.0.1:8099.
Public:  POST /api/contact   GET /api/products   GET /api/services
Admin:   POST /api/admin/login|logout, GET|PUT /api/admin/data,
         GET /api/admin/messages, POST /api/admin/messages/delete, POST /api/admin/upload
Env: KT_ADMIN_PASS (required for admin), KT_SMTP_USER, KT_SMTP_PASS, KT_MAIL_TO
"""
import base64, hashlib, hmac, json, os, secrets, smtplib, sys, threading, time, uuid
from email.message import EmailMessage
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import market

PORT = int(os.environ.get("KT_PORT", "8099"))
DIR = os.environ.get("KT_DIR", "/var/lib/kt-contact")
LOG = os.path.join(DIR, "messages.jsonl")
DATA = os.path.join(DIR, "data.json")
UPLOADS = os.path.join(DIR, "uploads")
SECRET_FILE = os.path.join(DIR, "secret")
SMTP_USER = os.environ.get("KT_SMTP_USER", "")
SMTP_PASS = os.environ.get("KT_SMTP_PASS", "")
MAIL_TO = os.environ.get("KT_MAIL_TO", SMTP_USER)
ADMIN_PASS = os.environ.get("KT_ADMIN_PASS", "")
SESSION_SECONDS = 12 * 3600
MAX = {"name": 100, "contact": 150, "phone": 30, "email": 120, "subject": 80, "message": 4000}
lock = threading.Lock()
hits, login_fail = {}, {}

DEFAULT = {
    "services": {"android": "מחיר סימלי", "computers": "מחיר סימלי", "software": "מחיר סימלי",
                 "websites": "מחיר סימלי", "shop": "לפי דגם", "request": "מחיר אוטומטי",
                 "apps": "במחיר רצפה", "players": "במחיר רצפה", "translate": "במחיר רצפה", "design": "במחיר רצפה", "scripts": "במחיר רצפה", "pcsoft": "במחיר רצפה"},
    "products": [
        {"id": "m393", "name": "הזמיר",
         "desc": "הנגן הקומפקטי בסדרת הזמיר.\n16GB אחסון (או 64GB לפי בקשה)\n3GB זיכרון ומעבד 8 ליבות\nבלי פנס ובלי מצלמה\nבקופסה: אוזניות, כבל וכיסוי מגן",
         "price": "359 ₪", "status": "order", "image": "/assets/products/zamir-set.jpg",
         "gallery": ["/assets/products/zamir-set.jpg", "/assets/products/zamir-front.jpg"], "tiers": True, "visible": True},
        {"id": "m36plus", "name": "הזמיר פלוס",
         "desc": "הדגם המשודרג בסדרת הזמיר.\n32GB אחסון\nפנס\nמצלמה (אפשר לסגור)\nכפתור ייעודי בצד המכשיר",
         "price": "469 ₪", "status": "order", "image": "/assets/products/zamir-plus-front.jpg",
         "gallery": ["/assets/products/zamir-plus-front.jpg", "/assets/products/zamir-plus-back.jpg"], "tiers": True, "visible": True},
        {"id": "other", "name": "דגמים נוספים", "desc": "יש דגמים נוספים בהזמנה מיוחדת. אפשר לברר זמינות ומחיר.",
         "price": "לפי דגם", "status": "order", "image": "", "visible": True},
    ],
}
# one-time overrides applied when an older data file is upgraded to this catalog version
CATALOG_FORCE = {8: {"m393": {"price": "359 ₪", "status": "order"}, "m36plus": {"price": "469 ₪", "status": "order"}}}
CATALOG = 8  # bump to roll new default products into an existing data file

def secret():
    os.makedirs(DIR, exist_ok=True)
    if not os.path.exists(SECRET_FILE):
        with open(SECRET_FILE, "w") as f:
            f.write(secrets.token_hex(32))
        os.chmod(SECRET_FILE, 0o600)
    return open(SECRET_FILE).read().strip().encode()

SECRET = None

def load_data():
    try:
        with open(DATA, encoding="utf-8") as f:
            d = json.load(f)
    except Exception:
        d = json.loads(json.dumps(DEFAULT))
    d.setdefault("services", {}); d.setdefault("products", [])
    for k, v in DEFAULT["services"].items():
        d["services"].setdefault(k, v)
    if d.get("catalog", 0) < CATALOG:
        # new built-in products replace the old ones with the same id; stock and price set in the admin panel stay
        old = {p.get("id"): p for p in d["products"]}
        fresh = []
        for p in DEFAULT["products"]:
            q = dict(p)
            if p["id"] in old:
                q["status"] = old[p["id"]].get("status", q["status"])
                q["price"] = old[p["id"]].get("price") or q["price"]
            for ver, force in CATALOG_FORCE.items():
                if d.get("catalog", 0) < ver <= CATALOG and p["id"] in force:
                    q.update(force[p["id"]])
            fresh.append(q)
        ids = {p["id"] for p in fresh}
        d["products"] = fresh + [p for p in d["products"] if p.get("id") not in ids]
        d["catalog"] = CATALOG
    return d

def save_data(d):
    os.makedirs(DIR, exist_ok=True)
    tmp = DATA + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    os.replace(tmp, DATA)

def clip(v, n):
    return str(v if v is not None else "").strip()[:n]

def clean_products(items):
    out = []
    for p in (items or [])[:200]:
        if not isinstance(p, dict):
            continue
        status = p.get("status") if p.get("status") in ("in", "out", "order") else "in"
        img = clip(p.get("image"), 200)
        if img and not (img.startswith("/uploads/") or img.startswith("/assets/products/")):
            img = ""
        gal = [clip(x, 200) for x in (p.get("gallery") or [])[:8] if isinstance(x, str)]
        gal = [x for x in gal if x.startswith("/uploads/") or x.startswith("/assets/products/")]
        out.append({"id": clip(p.get("id"), 40) or uuid.uuid4().hex[:8], "name": clip(p.get("name"), 120),
                    "desc": clip(p.get("desc"), 600), "price": clip(p.get("price"), 60), "status": status,
                    "image": img, "gallery": gal, "tiers": bool(p.get("tiers")), "visible": bool(p.get("visible", True))})
    return out

def clean_services(d):
    out = {}
    for k in DEFAULT["services"]:
        out[k] = clip((d or {}).get(k, DEFAULT["services"][k]), 60)
    return out

def make_token():
    exp = str(int(time.time()) + SESSION_SECONDS)
    sig = hmac.new(SECRET, exp.encode(), hashlib.sha256).hexdigest()
    return exp + "." + sig

def check_token(tok):
    try:
        exp, sig = tok.split(".", 1)
        good = hmac.new(SECRET, exp.encode(), hashlib.sha256).hexdigest()
        return hmac.compare_digest(sig, good) and int(exp) > time.time()
    except Exception:
        return False

def rate(table, ip, limit, window):
    now = time.time()
    with lock:
        recent = [t for t in table.get(ip, []) if now - t < window]
        if len(recent) >= limit:
            table[ip] = recent
            return True
        recent.append(now)
        table[ip] = recent
    return False

# category colour per subject, for the mail's header strip
CATS = [("נגן", "הכשרת נגנים", "#0f4c3a"), ("מחשב", "מחשבים", "#1f5f8b"), ("תוכנה", "תוכנה", "#5b3f8c"),
        ("פיתוח", "פיתוח ועבודות", "#5b3f8c"), ("עיצוב", "עיצוב גרפי", "#b5487a"), ("אתר", "בניית אתרים", "#1f6f6f"),
        ("חנות", "חנות ומוצרים", "#b3690a"), ("הזמנה", "הזמנה מהחנות", "#b3690a")]

def mail_kind(contact):
    c = contact.replace(" ", "").replace("-", "")
    if "@" in c and "." in c.split("@")[-1]:
        return "email", c
    digits = "".join(ch for ch in c if ch.isdigit())
    if 9 <= len(digits) <= 13:
        if digits.startswith("972"):
            digits = "0" + digits[3:]
        return "phone", digits
    return "", ""

def mail_html(title, color, body):
    return ('<!doctype html><html dir="rtl" lang="he"><body style="margin:0;background:#f4f1ea;font-family:Arial,sans-serif">'
            '<table width="100%%" cellpadding="0" cellspacing="0" style="background:#f4f1ea;padding:24px 0"><tr><td align="center">'
            '<table width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%%;background:#fff;border-radius:14px;overflow:hidden;border:1px solid #e3dccb">'
            '<tr><td style="background:#0f3d2e;padding:18px 24px;color:#fff;font-size:20px;font-weight:bold;text-align:right">כשר טק</td></tr>'
            '<tr><td style="background:%s;height:6px;font-size:0">&nbsp;</td></tr>'
            '<tr><td style="padding:24px;text-align:right;color:#1d2a24;font-size:15px;line-height:1.7">'
            '<h1 style="margin:0 0 16px;font-size:21px;color:#0f3d2e">%s</h1>%s</td></tr>'
            '<tr><td style="padding:14px 24px;background:#faf8f3;color:#7a7f78;font-size:12px;text-align:right">kosher-tek.com</td></tr>'
            '</table></td></tr></table></body></html>') % (color, title, body)

def send_mail(d):
    if not (SMTP_USER and SMTP_PASS and MAIL_TO):
        return
    from html import escape as e
    cat, color = "פנייה כללית", "#c9a24a"
    for key, name, col in CATS:
        if key in d["subject"]:
            cat, color = name, col
            break
    phone = d.get("phone") or (mail_kind(d["contact"])[1] if mail_kind(d["contact"])[0] == "phone" else "")
    email = d.get("email") or (mail_kind(d["contact"])[1] if mail_kind(d["contact"])[0] == "email" else "")
    tel = mail_kind(phone)[1] if phone and mail_kind(phone)[0] == "phone" else ""
    btn = '<a href="%s" style="display:inline-block;background:%s;color:#fff;text-decoration:none;padding:10px 18px;border-radius:999px;font-weight:bold;margin:0 0 0 8px">%s</a>'
    acts = ""
    if tel:
        wa = "972" + tel[1:] if tel.startswith("0") else tel
        acts += btn % ("tel:" + tel, "#0f3d2e", "התקשר") + btn % ("https://wa.me/" + wa, "#1f8a4c", "וואטסאפ")
    if email:
        acts += btn % ("mailto:" + e(email) + "?subject=" + e("מענה לפנייתך לכשר טק"), "#1f5f8b", "השב במייל")
    row = '<tr><td style="padding:8px 0;color:#7a7f78;width:90px;vertical-align:top">%s</td><td style="padding:8px 0;font-weight:bold">%s</td></tr>'
    body = ('<p style="margin:0 0 14px"><span style="background:%s;color:#fff;border-radius:999px;padding:4px 12px;font-size:13px">%s</span>'
            ' <span style="color:#7a7f78;font-size:13px">%s</span></p>'
            '<table cellpadding="0" cellspacing="0" style="width:100%%;border-top:1px solid #eee">%s%s%s</table>'
            '<div style="margin:18px 0;padding:16px;background:#faf8f3;border-right:4px solid %s;border-radius:8px;white-space:pre-wrap">%s</div>%s') % (
        color, e(cat), e(d.get("time", "")), row % ("שם", e(d["name"])), (row % ("טלפון", e(phone)) if phone else "") + (row % ("מייל", e(email)) if email else "") + (row % ("דרך קשר", e(d["contact"])) if not (phone or email) else ""),
        row % ("נושא", e(d["subject"] or "לא נבחר")), color, e(d["message"]), acts)
    m = EmailMessage()
    m["Subject"] = "פנייה מהאתר · %s · %s" % (cat, d["name"])
    m["From"] = "כשר טק - אתר <%s>" % SMTP_USER
    # "name+site@gmail.com" lands in the same inbox and gives a stable address for a Gmail filter
    to = MAIL_TO
    if to.lower().endswith("@gmail.com") and "+" not in to:
        to = to.replace("@", "+site@", 1)
    m["To"] = to
    if email:
        m["Reply-To"] = email
    m.set_content("שם: %s\nדרך קשר: %s\nנושא: %s\n\n%s\n" % (d["name"], d["contact"], d["subject"], d["message"]))
    m.add_alternative(mail_html("פנייה חדשה מהאתר", color, body), subtype="html")
    msgs = [m]
    # short confirmation to the customer when he left an email (no echo of his text, so it can't be used to spam others)
    if email:
        r = EmailMessage()
        r["Subject"] = "קיבלנו את פנייתך - כשר טק"
        r["From"] = "כשר טק <%s>" % SMTP_USER
        r["To"] = email
        r["Reply-To"] = MAIL_TO
        txt = "שלום %s,\n\nתודה שפנית לכשר טק. קיבלנו את הפנייה, ונחזור אליך בהקדם.\n\nכשר טק · kosher-tek.com" % d["name"][:40]
        r.set_content(txt)
        r.add_alternative(mail_html("קיבלנו את פנייתך", "#c9a24a",
            '<p>שלום %s,</p><p>תודה שפנית לכשר טק. הפנייה התקבלה, ונחזור אליך בהקדם.</p>'
            '<p>כל ההתאמות שחלמתם עליהן, במחירי רצפה.</p>'
            '<p><a href="https://kosher-tek.com/" style="display:inline-block;background:#0f3d2e;color:#fff;text-decoration:none;padding:10px 18px;border-radius:999px;font-weight:bold">לאתר כשר טק</a></p>' % e(d["name"][:40])), subtype="html")
        msgs.append(r)
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=20) as s:
        s.login(SMTP_USER, SMTP_PASS)
        for x in msgs:
            s.send_message(x)

def read_messages():
    out = []
    try:
        with open(LOG, encoding="utf-8") as f:
            for line in f:
                try:
                    out.append(json.loads(line))
                except Exception:
                    pass
    except FileNotFoundError:
        pass
    return out

def write_messages(msgs):
    tmp = LOG + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        for m in msgs:
            f.write(json.dumps(m, ensure_ascii=False) + "\n")
    os.replace(tmp, LOG)

class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass
    def ip(self):
        return self.headers.get("X-Forwarded-For", self.client_address[0]).split(",")[0].strip() or self.client_address[0]
    def reply(self, code, obj, headers=None):
        b = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(b)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Referrer-Policy", "same-origin")
        for k, v in (headers or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(b)
    def body(self, limit=30000):
        n = int(self.headers.get("Content-Length", "0"))
        if n <= 0 or n > limit:
            raise ValueError("size")
        return json.loads(self.rfile.read(n).decode("utf-8"))
    def authed(self):
        for part in (self.headers.get("Cookie") or "").split(";"):
            k, _, v = part.strip().partition("=")
            if k == "kt_admin" and check_token(v):
                return True
        return False
    def cross_site(self):
        # writes must come from our own pages: a foreign Origin is refused even if a browser sent cookies
        o = self.headers.get("Origin")
        if not o:
            return False
        host = (self.headers.get("X-Forwarded-Host") or self.headers.get("Host") or "").lower()
        return o.lower().split("://", 1)[-1].rstrip("/") != host
    def path_only(self):
        return self.path.split("?", 1)[0].rstrip("/")

    def do_GET(self):
        p = self.path_only()
        if p.startswith("/market/p/"):
            return market.profile_page(self, p[len("/market/p/"):])
        if p == "/api/products":
            d = load_data()
            return self.reply(200, [x for x in d["products"] if x.get("visible", True)])
        if p == "/api/services":
            return self.reply(200, load_data()["services"])
        if p.startswith("/api/m/"):
            return market.handle(self, "GET", p)
        if p.startswith("/api/admin/m/"):
            return market.admin(self, "GET", p)
        if p.startswith("/api/admin"):
            if not ADMIN_PASS:
                return self.reply(503, {"error": "admin disabled"})
            if not self.authed():
                return self.reply(401, {"error": "login"})
            if p == "/api/admin/data":
                return self.reply(200, load_data())
            if p == "/api/admin/messages":
                return self.reply(200, list(reversed(read_messages())))
            if p == "/api/admin/me":
                return self.reply(200, {"ok": True})
        return self.reply(404, {"error": "not found"})

    def do_PUT(self):
        p = self.path_only()
        if self.cross_site():
            return self.reply(403, {"error": "origin"})
        if p.startswith("/api/m/"):
            return market.handle(self, "PUT", p)
        if p.startswith("/api/admin/m/"):
            return market.admin(self, "PUT", p)
        if p == "/api/admin/data":
            if not ADMIN_PASS or not self.authed():
                return self.reply(401, {"error": "login"})
            try:
                d = self.body(200000)
            except Exception:
                return self.reply(400, {"error": "bad"})
            new = {"products": clean_products(d.get("products")), "services": clean_services(d.get("services"))}
            with lock:
                save_data(new)
            return self.reply(200, {"ok": True})
        return self.reply(404, {"error": "not found"})

    def do_POST(self):
        p = self.path_only()
        if self.cross_site():
            return self.reply(403, {"error": "origin"})
        if p.startswith("/api/m/"):
            return market.handle(self, "POST", p)
        if p.startswith("/api/admin/m/"):
            return market.admin(self, "POST", p)
        try:
            if p == "/api/contact":
                return self.contact()
            if p == "/api/admin/login":
                return self.login()
            if p == "/api/admin/logout":
                return self.reply(200, {"ok": True}, {"Set-Cookie": "kt_admin=; Path=/; Max-Age=0; HttpOnly; Secure; SameSite=Strict"})
            if p in ("/api/admin/messages/delete", "/api/admin/upload"):
                if not ADMIN_PASS or not self.authed():
                    return self.reply(401, {"error": "login"})
                return self.messages_delete() if p.endswith("delete") else self.upload()
        except ValueError:
            return self.reply(400, {"error": "bad"})
        return self.reply(404, {"error": "not found"})

    def contact(self):
        ip = self.ip()
        d = self.body(20000)
        if d.get("website"):
            return self.reply(200, {"ok": True})
        c = {k: clip(d.get(k), mx) for k, mx in MAX.items()}
        if c["email"] and not mail_kind(c["email"])[0] == "email":
            c["email"] = ""
        if not c["contact"]:
            c["contact"] = " · ".join(x for x in (c["phone"], c["email"]) if x)
        if not c["name"] or not c["contact"] or not c["message"]:
            return self.reply(400, {"error": "missing"})
        if rate(hits, ip, 8, 3600):
            return self.reply(429, {"error": "slow down"})
        c.update({"id": uuid.uuid4().hex[:10], "time": time.strftime("%Y-%m-%d %H:%M:%S"), "ip": ip})
        try:
            os.makedirs(DIR, exist_ok=True)
            with lock, open(LOG, "a", encoding="utf-8") as f:
                f.write(json.dumps(c, ensure_ascii=False) + "\n")
        except Exception:
            return self.reply(500, {"error": "save failed"})
        try:
            send_mail(c)
        except Exception:
            pass
        return self.reply(200, {"ok": True})

    def login(self):
        if not ADMIN_PASS:
            return self.reply(503, {"error": "admin disabled"})
        ip = self.ip()
        if rate(login_fail, ip, 10, 900):
            return self.reply(429, {"error": "slow down"})
        d = self.body(2000)
        if not hmac.compare_digest(clip(d.get("password"), 200).encode(), ADMIN_PASS.encode()):
            time.sleep(1)
            return self.reply(401, {"error": "wrong"})
        ck = "kt_admin=%s; Path=/; Max-Age=%d; HttpOnly; Secure; SameSite=Strict" % (make_token(), SESSION_SECONDS)
        return self.reply(200, {"ok": True}, {"Set-Cookie": ck})

    def messages_delete(self):
        d = self.body(5000)
        ids = set(str(x) for x in d.get("ids", []))
        with lock:
            msgs = [m for m in read_messages() if m.get("id") not in ids]
            write_messages(msgs)
        return self.reply(200, {"ok": True})

    def upload(self):
        d = self.body(4_500_000)
        raw = base64.b64decode(str(d.get("data", "")).split(",")[-1], validate=False)
        if len(raw) < 100 or len(raw) > 3_000_000:
            return self.reply(400, {"error": "size"})
        if raw[:8] == b"\x89PNG\r\n\x1a\n":
            ext = "png"
        elif raw[:3] == b"\xff\xd8\xff":
            ext = "jpg"
        elif raw[:4] == b"RIFF" and raw[8:12] == b"WEBP":
            ext = "webp"
        else:
            return self.reply(400, {"error": "type"})
        os.makedirs(UPLOADS, exist_ok=True)
        name = uuid.uuid4().hex[:12] + "." + ext
        with open(os.path.join(UPLOADS, name), "wb") as f:
            f.write(raw)
        return self.reply(200, {"url": "/uploads/" + name})

if __name__ == "__main__":
    SECRET = secret()
    os.makedirs(UPLOADS, exist_ok=True)
    market.init(SECRET, DIR)
    ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
