# -*- coding: utf-8 -*-
import os, re, html, hashlib
OUT = os.environ.get("KT_OUT", ".")
PHONE_DISPLAY = "055-440-7560"
PHONE_TEL = "0554407560"
EMAIL = "kt3182319@gmail.com"

ICONS = {
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/></svg>',
 "win": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/></svg>',
 "code": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m8 7-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/></svg>',
 "globe": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/></svg>',
 "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3 5 6v6c0 4.5 3 7.5 7 9 4-1.5 7-4.5 7-9V6z"/><path d="m9 12 2 2 4-4"/></svg>',
 "box": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 8l9-5 9 5v8l-9 5-9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/></svg>',
 "chat": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5h16v11H9l-5 4z"/></svg>',
 "lang": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5h9M8.5 3v2M6 5c0 4 2.5 7 6 8M11 5c0 4-3 8-7 9"/><path d="m13 21 4-9 4 9M14.5 18h5"/></svg>',
 "pen": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19l7-7 3 3-7 7z"/><path d="M18 13l-1.5-7.5L2 2l3.5 14.5L13 18z"/><circle cx="11" cy="11" r="2"/></svg>',
 "music": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/></svg>',
 "bolt": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></svg>',
}

def V(path):
    """URL with a content hash, so a changed asset is never served from an old cache."""
    try:
        with open(os.path.join(OUT, path.lstrip("/")), "rb") as f:
            return "/%s?v=%s" % (path.lstrip("/"), hashlib.md5(f.read()).hexdigest()[:8])
    except OSError:
        return path

# Atlas of ROMs (/roms/): paused for now. Set to True and run gen.py to bring it back.
ROMS_ENABLED = False

NAV = [("/", "בית"), ("/services/", "שירותים"), ("/players/", "הכשרת נגנים")] + \
      ([("/roms/", "למפתחים: אטלס רומים")] if ROMS_ENABLED else []) + \
      [("/shop/", "חנות"), ("/contact/", "צור קשר")]

def head(title, desc, path, extra_css=None):
    nav = "".join('<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if h == path else "", t) for h, t in NAV)
    extra = ('<link rel="stylesheet" href="%s">' % V(extra_css)) if extra_css else ""
    return f'''<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#0a3326">
<link rel="canonical" href="https://kosher-tek.com{path}">
<meta property="og:type" content="website"><meta property="og:locale" content="he_IL"><meta property="og:site_name" content="כשר טק">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="https://kosher-tek.com{path}"><meta property="og:image" content="https://kosher-tek.com/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/logo-512.png" sizes="512x512" type="image/png">
<link rel="apple-touch-icon" href="/assets/logo-180.png">
<link rel="stylesheet" href="{V("assets/style.css")}">
{extra}
</head>
<body>
<header class="site"><div class="wrap">
  <a class="brand" href="/"><img src="/assets/logo.svg" alt="" width="40" height="40"><span>כשר טק<small>טכנולוגיה מותאמת לציבור</small></span></a>
  <nav class="main" aria-label="ראשי">{nav}</nav>
</div></header>
<main>
'''

def foot():
    return f'''</main>
<footer class="site"><div class="wrap">
  <div class="cols">
    <div><h4>כשר טק</h4><p>כל ההתאמות שחלמתם עליהן, למכשירים, נגנים ומחשבים: גם מה שיקר מדי אצל אחרים וגם מה שאף אחד לא עושה. והכול במחירי רצפה.</p></div>
    <div><h4>ניווט</h4><ul>{"".join('<li><a href="%s">%s</a></li>' % (h, t) for h, t in NAV)}</ul></div>
    <div><h4>יצירת קשר</h4><ul><li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="/contact/">טופס פנייה</a></li></ul></div>
  </div>
  <div class="legal">© כשר טק</div>
</div></footer>
<script src="{V("assets/site.js")}" defer></script>
</body></html>
'''

SITE = "https://kosher-tek.com"
ORG_JSONLD = """<script type="application/ld+json">{"@context":"https://schema.org","@type":"LocalBusiness","name":"כשר טק","alternateName":["Kosher Tek","kosher-tek","קושר טק","כשר-טק"],
"url":"%s/","logo":"%s/assets/logo-512.png","image":"%s/assets/og.png","telephone":"+972-55-440-7560","email":"%s",
"description":"כל ההתאמות שחלמתם עליהן למכשירים, נגנים ומחשבים, לציבור שומר תורה ומצוות: גם מה שיקר מדי אצל אחרים וגם מה שאף אחד לא עושה. הכול במחירי רצפה.",
"areaServed":"IL","priceRange":"₪",
"disambiguatingDescription":"כשר טק של kosher-tek.com: מתמחים בהכשרת נגני אנדרואיד ובנגני סדרת הזמיר, וגם במחשבים, תוכנות ואתרים. לא מוכרים סמארטפונים ולא מתקינים מערכות סינון לסמארטפונים.",
"knowsAbout":["נגן כשר","הכשרת נגני אנדרואיד","פיתוח אפליקציות אנדרואיד","תוכנות למחשב","MDM","רוט","קושחה","סינון מכשירים","עיצוב גרפי"]}</script>
<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebSite","name":"כשר טק","alternateName":["Kosher Tek","kosher-tek","קושר טק","כשר-טק"],"url":"%s/"}</script>
""" % (SITE, SITE, SITE, EMAIL, SITE)

SVC_BY_TITLE = {"התאמת אנדרואיד": "android", "מחשבים ו-Office": "computers", "התאמת מחשבים והתקנת Office": "computers",
                "תוכנות בהתאמה אישית": "software", "בניית אתרים": "websites", "חנות": "shop"}

def card(icon, title, text, bullets=None, price="מחיר סימלי", link=None, svc=None, as_link=False):
    svc = svc or SVC_BY_TITLE.get(title)
    sattr = ' data-svc="%s"' % svc if svc else ""
    b = "".join("<li>%s</li>" % x for x in bullets) if bullets else ""
    ul = "<ul>%s</ul>" % b if b else ""
    pp = f'<p><span class="price"{sattr}>{price}</span></p>' if price else ""
    inner = f'<div class="ico">{ICONS[icon]}</div><h3>{title}</h3><p>{text}</p>{ul}{pp}'
    if as_link and link:
        return f'<a class="card" href="{link}">{inner}</a>'
    l = '<a class="link" href="%s">לפרטים ←</a>' % link if link else ""
    return f'<article class="card">{inner}{l}</article>'

def write(path, content):
    d = os.path.join(OUT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(content)

# ---------- HOME ----------
CTA_BAND = f'''
<section class="ctaband"><div class="wrap">
  <div>
    <h2>יש לך נגן, מחשב או רעיון? נשמח לשמוע.</h2>
    <p>מספרים מה צריך, ומקבלים הצעה ברורה ומחיר רצפה מראש, בלי התחייבות.</p>
  </div>
  <div class="ctaacts">
    <a class="btn primary" href="/contact/">השארת פרטים</a>
    <a class="ctaline" href="tel:{PHONE_TEL}"><span>טלפון</span>{PHONE_DISPLAY}</a>
    <a class="ctaline" href="mailto:{EMAIL}"><span>מייל</span>{EMAIL}</a>
  </div>
</div></section>
'''

home = head("כשר טק | כל ההתאמות שחלמתם עליהן, במחירי רצפה",
            "נגן כשר, הכשרת נגני אנדרואיד והתאמת מחשבים לציבור שומר תורה ומצוות: כל התאמה שחלמתם עליה, במחירי רצפה: גם כזו שאצל אחרים יקרה מדי וגם כזו שאף אחד לא עושה. ובנוסף תוכנות, אפליקציות ואתרים. " + PHONE_DISPLAY, "/")
home += f'''
<section class="hero"><div class="wrap">
  <div>
    <span class="badge">נגנים · מחשבים · תוכנות · תוספים · עיצוב</span>
    <h1>כל ההתאמות <em>שחלמתם</em> עליהן.<br>במחירי רצפה.</h1>
    <p class="pricebadge">מחירים שאי אפשר להתחרות בהם · גם מה שאף אחד לא עושה</p>
    <p class="lead">נגן כשר, נגני אנדרואיד ומחשבים בדיוק כמו שרציתם: גם התאמות שאצל אחרים יקרות מדי, וגם כאלה שאף אחד לא עושה. בהתאמה מלאה לציבור שומר התורה והמצוות. ובנוסף תוכנות, אפליקציות, אתרים ועיצוב גרפי מקצועי, מהר ובזול.</p>
    <div class="cta"><a class="btn primary" href="/contact/">ספרו לנו מה אתם צריכים</a><a class="btn ghost" href="/services/">מה אפשר לעשות</a></div>
  </div>
  <img class="mark" src="/assets/logo.svg" alt="" width="300" height="300">
</div></section>

<section class="block"><div class="wrap">
  <h2 class="title">מה אנחנו עושים</h2>
  <p class="sub">התאמות שאף אחד לא עושה או שאצל אחרים יקרות מדי, ותוכנות, אפליקציות ואתרים. והכול במחירי רצפה.</p>
  <div class="grid c3">
    {card("music","הכשרת נגני אנדרואיד","ההתמחות המרכזית: נגנים בלי אינטרנט ובלי סרטים, בדיוק עם מה שבחרת. מה שאף אחד לא עושה, במחיר רצפה.",["חסימה וניהול (MDM), רוט וקושחה ייעודית","שלוש גרסאות, ועזרה בבחירה","שיעורים, ספרי קודש וכלים שימושיים"],link="/players/",svc="players")}
    {card("bolt","תוספים","תוכנה קטנה שנכנסת לדפדפן או לתוכנה שכבר יש לכם, ועושה בשנייה מה שלוקח לכם שעה.",["לחיצה אחת במקום עשר","מילוי טפסים והעברת נתונים לבד","כפתורים חדשים באתרים שאתם עובדים בהם"],link="/plugins/",svc="scripts")}
    {card("win","מחשבים: התאמות והסרת אינטרנט","התאמת מחשבים לבית, לעסק ולמוסד, כולל מחשב בלי אינטרנט בכלל.",["הסרת האינטרנט ברמת התוכנה וברמת החומרה","השגה והתקנה של תוכנות מחשב","התקנת Windows ו-Office נקייה"],link="/computers/",svc="computers")}
    {card("phone","אפליקציות אנדרואיד","אפליקציה ייעודית לעסק, למוסד או למכשיר סגור. מוכנה מהר, במחיר שאי אפשר להתחרות בו.",["אפליקציות חדשות מאפס","שיפור והתאמה של אפליקציות קיימות","אפליקציות שעובדות בלי אינטרנט"],link="/apps/",svc="apps")}
    {card("code","תוכנות למחשב","כלי שעושה בדיוק את מה שצריך. מהר וזול, בלי לשלם סכומי עתק למתכנת.",["תוכנות וכלים בהתאמה אישית","אוטומציה לאקסל, לקבצים ולעבודה משרדית","כלים לעסקים, למוסדות ולגמ\"חים"],link="/software/",svc="software")}
    {card("globe","בניית אתרים","אתר תדמית או אתר עסקי: מעוצב, מהיר ומוכן לחיפוש בגוגל, במחיר רצפה.",["מותאם לטלפון ולמחשב","טופס פנייה שמגיע ישר למייל","ממשק לעדכון תכנים בעצמך"],link="/websites/",svc="websites")}
    {card("pen","עיצוב גרפי","מעצבת גרפית מקצועית בצוות: עיצוב שנראה יוקרתי, מדויק ומתאים לציבור, במחיר רצפה.",["לוגו ומיתוג לעסק","מודעות, פרסומות ופליירים","הזמנות, כרטיסי ביקור ותמונות לאתר"],link="/design/",svc="design")}
  </div>
  <p class="more-svc">ועוד: <a href="/translate/">תרגום אפליקציות</a> · <a href="/pc-software/">השגה והתקנה של תוכנות מחשב</a> · <a href="/services/">לכל השירותים והמחירון ←</a></p>
</div></section>

<section class="block plugins" id="plugins"><div class="wrap">
  <h2 class="title">מה כוחו של תוסף?</h2>
  <p class="sub">תוסף הוא תוכנה קטנה שנכנסת לדפדפן או לתוכנה שאתם כבר משתמשים בה, ומוסיפה לה בדיוק את מה שחסר. הוא קטן, אבל הוא יכול לחסוך שעות עבודה בכל יום.</p>
  <div class="grid c3 pwr">
    <article><strong>לחיצה אחת במקום עשר</strong><p>פעולה שחוזרת על עצמה כל יום הופכת לכפתור אחד.</p></article>
    <article><strong>טפסים שממלאים את עצמם</strong><p>שם, כתובת, מספרים ופרטים קבועים נכנסים לבד, בלי טעויות.</p></article>
    <article><strong>נתונים שעוברים לבד</strong><p>מאתר לאקסל, מאקסל למסמך, בלי להעתיק ולהדביק שורה אחרי שורה.</p></article>
    <article><strong>כפתור שחסר לכם באתר</strong><p>האתר או המערכת שאתם עובדים בהם מקבלים בדיוק את הכפתור שתמיד רציתם.</p></article>
    <article><strong>בדיקות ותזכורות</strong><p>התוסף שם לב לבד כשמשהו משתנה, ומזכיר לכם.</p></article>
    <article><strong>מסך נקי</strong><p>מסתירים באתרים את מה שמסיח ולא שייך, ונשאר רק מה שצריך לעבודה.</p></article>
  </div>
  <p class="pwr-end"><strong>שעה של עבודה כל יום יכולה להפוך לשנייה.</strong> ותוסף כזה נבנה מהר, במחיר רצפה. <a href="/contact/?subject=פיתוח">ספרו לנו מה מעייף אתכם בעבודה ←</a></p>
</div></section>

<section class="block alt"><div class="wrap">
  <h2 class="title">נגן אנדרואיד: יותר מנגן, פחות מסמארטפון</h2>
  <p class="sub">כמו פלאפון כשר, רק בלי שיחות ועם מסך מגע: שיעורים, שירים, ספרי קודש, מפות וכלים שימושיים. הכול בלי אינטרנט ובלי סרטים, ורק מה שבחרת.</p>
  <a class="btn primary" href="/shop/">לנגנים ולעזרה בבחירה</a>
</div></section>

<section class="block"><div class="wrap">
  <h2 class="title">איך זה עובד</h2>
  <p class="sub">שלושה צעדים, בלי סיבוכים.</p>
  <ol class="steps">
    <li><strong>משאירים פרטים</strong><br>טופס קצר או שיחת טלפון: מה צריך ועל איזה מכשיר.</li>
    <li><strong>מקבלים הצעה</strong><br>מחיר ברור מראש, בלי הפתעות.</li>
    <li><strong>מקבלים תוצאה</strong><br>עבודה מסודרת, בדוקה ומוכנה לשימוש.</li>
  </ol>
</div></section>
'''
home += CTA_BAND
home += ORG_JSONLD
home += foot()
write("/", home)
# ---------- SERVICES ----------
s = head("שירותים ומחירון | כשר טק",
         "כל השירותים של כשר טק ומחירון: הכשרת נגני אנדרואיד, מחשבים בלי אינטרנט, השגה והתקנה של תוכנות, אפליקציות ותוכנות, אתרים, תרגום אפליקציות, עיצוב ותוספים.", "/services/")
s += '''<section class="pagehead"><div class="wrap"><h1>השירותים שלנו</h1><p>כל ההתאמות שחלמתם עליהן, במחירי רצפה שאי אפשר להתחרות בהם: גם מה שיקר מדי אצל אחרים וגם מה שאף אחד לא עושה.</p></div></section>
<section class="block"><div class="wrap"><div class="grid c2">'''
s += card("music","הכשרת נגני אנדרואיד","ההתמחות המרכזית: עבודות שאף אחד לא עושה, או שאצל אחרים יקרות מדי. נגנים בלבד, בסמארטפונים אנחנו לא נוגעים.",["חסימה וניהול (MDM), רוט וקושחה ייעודית","הסרת האינטרנט מתוך המערכת","שלוש גרסאות, ובכולן בלי סרטים","שיעורים, ספרי קודש וכלים שימושיים","ושאר התאמות לפי הצורך"],link="/players/",svc="players")
s += card("win","מחשבים: התאמות והסרת אינטרנט","התאמת מחשבים לבית, לעסק ולמוסד, כולל מחשב בלי אינטרנט בכלל.",["הסרת האינטרנט ברמת התוכנה: מערכת בלי רכיבי רשת","הסרת האינטרנט ברמת החומרה: ניתוק פיזי של כרטיס הרשת וה-WiFi","התקנת Windows ו-Office נקייה, דרייברים והגדרות"],link="/computers/",svc="computers")
s += card("box","השגה והתקנה של תוכנות מחשב","צריך תוכנה מסוימת ולא יודע מאיפה להביא או איך להתקין? אנחנו נשיג, נתקין ונגדיר.",["איתור התוכנה המתאימה לצורך","התקנה והגדרה מלאה","התאמה למחשב בלי אינטרנט"],link="/pc-software/",svc="pcsoft")
s += card("phone","אפליקציות אנדרואיד","אפליקציה שעושה בדיוק את מה שצריך, מוכנה מהר עם הכלים המתקדמים ביותר, במחיר שאי אפשר להתחרות בו.",["אפליקציות חדשות מאפס","שיפור והתאמה של אפליקציות קיימות","אפליקציות שעובדות בלי אינטרנט, למכשירים סגורים ולנגנים","אפליקציות לעסקים ולמוסדות"],link="/apps/",svc="apps")
s += card("code","תוכנות למחשב","כלי שחוסך שעות עבודה, מהר ובזול.",["תוכנות וכלים בהתאמה אישית","אוטומציה לאקסל, לקבצים ולעבודה משרדית","ניהול נתונים, דוחות והדפסות","כלים לעסקים, למוסדות ולגמ\"חים"],link="/software/",svc="software")
s += card("globe","בניית אתרים","אתר תדמית או אתר עסקי, מעוצב ומהיר, במחיר רצפה.",["עיצוב אישי שמתאים לעסק ולציבור","מותאם לטלפון ולמחשב","טופס פנייה שמגיע ישר למייל","ממשק לעדכון תכנים, מחירים ומוצרים בעצמך","הקמה בגוגל, כתובת ואחסון"],link="/websites/",svc="websites")
s += card("lang","תרגום אפליקציות","אפליקציה בעברית מלאה ומסודרת, גם כשאין לה גרסה רשמית בעברית.",["תרגום הממשק והתכנים","התאמה לכתיבה מימין לשמאל","גם לאפליקציות שלא נועדו לתרגום"],link="/translate/",svc="translate")
s += card("pen","עיצוב גרפי","מעצבת גרפית מקצועית בצוות. עיצוב נקי, יוקרתי ומדויק, בהתאמה מלאה לציבור ולמותג שלך, במחיר רצפה.",["לוגו ומיתוג מלא לעסק","מודעות, פרסומות ופליירים","הזמנות לשמחות וכרטיסי ביקור","באנרים ותמונות לאתר ולרשתות","עיצוב אריזות ושלטים"],link="/design/",svc="design")
s += card("bolt","תוספים וסקריפטים","תוכנה קטנה שנכנסת לדפדפן או לתוכנה שכבר יש לכם, ועושה בשנייה מה שלוקח שעה.",["לחיצה אחת במקום עשר פעולות","טפסים שממלאים את עצמם","נתונים שעוברים לבד מאתר לאקסל","כפתורים חדשים באתרים ובמערכות"],link="/plugins/",svc="scripts")
s += '''</div></div></section>
<section class="block alt"><div class="wrap">
<h2 class="title">מחירון</h2>
<p class="sub">המחירים מתעדכנים מעת לעת. כל עבודה מקבלת הצעה ברורה מראש.</p>
<div class="plist">''' + "".join('<div><span>%s</span><span class="price" data-svc="%s">במחיר רצפה</span></div>' % x for x in [
    ("הכשרת נגני אנדרואיד", "players"), ("מחשבים: התאמות והסרת אינטרנט", "computers"), ("השגה והתקנה של תוכנות מחשב", "pcsoft"),
    ("אפליקציות אנדרואיד", "apps"), ("תוכנות למחשב", "software"), ("בניית אתרים", "websites"),
    ("תרגום אפליקציות", "translate"), ("עיצוב גרפי", "design"), ("תוספים וסקריפטים", "scripts")]) + '''</div>
</div></section>
'''
s += CTA_BAND
s += foot()
write("/services/", s)
# ---------- LANDING PAGES: one focused page per service ----------
from html import escape as _e
LANDINGS = [
 dict(path="/design/", svc="design", subj="עיצוב", icon="pen",
  title="עיצוב גרפי מקצועי במחיר רצפה | לוגו, מודעות והזמנות | כשר טק",
  desc="מעצבת גרפית מקצועית: לוגו ומיתוג לעסק, מודעות, פליירים, הזמנות לשמחות, כרטיסי ביקור, באנרים ושלטים. עיצוב יוקרתי ומתאים לציבור, במחירי רצפה.",
  h1="עיצוב גרפי <em>שנראה יוקרתי</em>.<br>במחיר רצפה.",
  lead="מעצבת גרפית מקצועית בצוות. עיצוב נקי, מדויק ומכובד, שמתאים לציבור שומר התורה והמצוות ולאופי של העסק או של השמחה שלך.",
  what=[("לוגו ומיתוג","לוגו שזוכרים, צבעים וגופנים קבועים, וכל מה שהעסק צריך כדי להיראות אחיד ומקצועי."),
        ("מודעות ופליירים","מודעה לעיתון, לבית הכנסת או ללוח המודעות: ברורה, בולטת ומושכת את העין."),
        ("הזמנות לשמחות","הזמנות לחתונה, לבר מצווה ולברית, בעיצוב מיוחד ומכובד."),
        ("כרטיסי ביקור","כרטיס שנותן רושם ראשוני טוב, מוכן להדפסה."),
        ("באנרים ותמונות לאתר","תמונות ראשיות, באנרים ותמונות לשיתוף, בגדלים הנכונים."),
        ("אריזות ושלטים","מדבקות, אריזות, שלטים ורול-אפים שמוכנים לבית הדפוס.")],
  who=["בעל עסק שרוצה להיראות מקצועי","מוסד, ישיבה או גמ\"ח","משפחה לקראת שמחה","מי שצריך מודעה דחופה"],
  steps=[("מספרים מה צריך","מה מעצבים, למי, ואיזה סגנון אוהבים. אפשר לצרף דוגמאות."),("מקבלים סקיצה","עיצוב ראשון, ותיקונים עד שזה בדיוק מה שרצית."),("קבצים מוכנים","קבצים סופיים לדפוס ולמסך, באיכות מלאה.")],
  faq=[("כמה סבבי תיקונים יש?","מתקנים עד שהעיצוב מתאים לך. את הפרטים מסכמים מראש בהצעה."),
       ("מקבלים את הקבצים המקוריים?","כן. מקבלים קבצים מוכנים לדפוס ולשימוש באתר וברשתות."),
       ("העיצוב מתאים לציבור?","כן. כל עיצוב נעשה בהתאמה מלאה לציבור שומר התורה והמצוות."),
       ("אפשר עבודה דחופה?","ברוב המקרים כן. ספרו לנו מתי צריך, ונאמר מיד אם זה אפשרי.")]),
 dict(path="/computers/", svc="computers", subj="אחר", icon="win",
  title="מחשב כשר בלי אינטרנט: מחשב נייד ומחשב נייח | כשר טק",
  desc="מחשב כשר בלי אינטרנט, נייד או נייח: מסירים את האינטרנט מהמחשב שלך בתוכנה, בחומרה או בשתיהן, ומתקינים Windows, Office והתוכנות שצריך. לבית, לעסק ולמוסד, בהצעה ברורה מראש.",
  h1="מחשב כשר <em>בלי אינטרנט</em>,<br>בדיוק כמו שצריך.",
  lead="התאמת מחשבים לבית, לעסק ולמוסד: מחשב שעובד מצוין לכל מה שצריך, בלי אינטרנט בכלל. בתוכנה, בחומרה, או בשתיהן.",
  what=[("הסרה ברמת התוכנה","מערכת שאין בה רכיבי רשת. אין דרך פשוטה להחזיר אותם."),
        ("הסרה ברמת החומרה","ניתוק פיזי של כרטיס הרשת וה-WiFi. הכי חזק שיש."),
        ("התקנה נקייה","Windows ו-Office מותקנים מחדש, בלי תוכנות מיותרות."),
        ("דרייברים והגדרות","מדפסת, סורק וכל מה שצריך, מוגדר ועובד בלי אינטרנט."),
        ("תוכנות שצריך","משיגים ומתקינים את התוכנות שאתם עובדים איתן."),
        ("מחשבים למוסדות","כמה מחשבים זהים, באותה הגדרה בדיוק.")],
  who=["בית שרוצה מחשב לעבודה וללימוד בלבד","משרד ועסק","ישיבות ותלמודי תורה","מי שקנה מחשב חדש"],
  steps=[("מספרים על המחשב","איזה מחשב, ומה הוא צריך לעשות."),("בוחרים רמה","תוכנה, חומרה או שתיהן. נמליץ על מה שמתאים."),("מקבלים מחשב מוכן","נקי, עובד ובלי אינטרנט.")],
  faq=[("אפשר בכל זאת להדפיס ולסרוק?","כן. מדפסות וסורקים מוגדרים לעבודה בלי אינטרנט."),
       ("מה ההבדל בין תוכנה לחומרה?","בתוכנה מסירים את רכיבי הרשת מהמערכת. בחומרה מנתקים את הרכיב עצמו, וזו הרמה החזקה ביותר."),
       ("איך מעדכנים תוכנות בלי אינטרנט?","דרך דיסק און קי, או שמביאים אלינו לעדכון."),
       ("אפשר להפוך מחשב שכבר יש לי למחשב כשר?","כן. מספרים לנו איזה מחשב ומה צריך לעשות בו, ומקבלים הצעה ברורה מראש."),
       ("זה מתאים גם למחשב נייד?","כן, גם לנייד וגם לנייח. ההבדל הוא בעיקר בדרך שבה מסירים את רכיבי הרשת, והיא תלויה בדגם."),
       ("מה ההבדל בין מחשב כשר למחשב עם סינון?","במחשב עם סינון האינטרנט קיים, ותוכנה מחליטה מה נפתח. במחשב כשר אצלנו אין אינטרנט בכלל."),
       ("אפשר לעבוד עם Word ו-Excel?","כן. Office מותקן ועובד בלי אינטרנט."),
       ("כמה זה עולה?","תלוי במחשב, ברמת ההסרה ובתוכנות שצריך. נותנים הצעה ברורה מראש, בלי התחייבות.")],
  extra='''<section class="block"><div class="wrap">
<h2 class="title">מחשב כשר: תוכנה, חומרה או שתיהן?</h2>
<p class="sub">אלו שתי הדרכים להוציא את האינטרנט מהמחשב. אפשר לבחור אחת, או לשלב.</p>
<table class="cmp-diff"><thead><tr><th></th><th>הסרה בתוכנה</th><th>הסרה בחומרה</th></tr></thead><tbody>
<tr><td>מה עושים</td><td>מסירים את רכיבי הרשת מתוך המערכת</td><td>מנתקים פיזית את כרטיס הרשת וה-WiFi</td></tr>
<tr><td>כמה זה חזק</td><td>אין דרך פשוטה להחזיר</td><td>הרמה החזקה ביותר</td></tr>
<tr><td>פותחים את המחשב?</td><td>לא</td><td>כן</td></tr>
</tbody></table>
</div></section>
<section class="block alt"><div class="wrap">
<h2 class="title">מחשב נייד כשר ומחשב נייח כשר</h2>
<div class="grid c2">
<article class="card"><h3>מחשב נייד</h3><p>בניידים רבים כרטיס ה-WiFi הוא רכיב נפרד שאפשר להוציא, ובחלק מהדגמים הוא מולחם ללוח. לכן בודקים קודם את הדגם, ואז אומרים מה הדרך שמתאימה לו.</p></article>
<article class="card"><h3>מחשב נייח</h3><p>בנייח יש בדרך כלל חיבור לכבל רשת, ולפעמים גם WiFi. מטפלים בשניהם, כדי שלא יישאר חיבור פתוח.</p></article>
</div>
<p class="more-svc">צריך תוכנה מסוימת במחשב בלי אינטרנט? <a href="/pc-software/">השגה והתקנה של תוכנות ←</a></p>
</div></section>
'''),
 dict(path="/pc-software/", svc="pcsoft", subj="אחר", icon="box",
  title="השגה והתקנה של תוכנות מחשב | כשר טק",
  desc="צריך תוכנה מסוימת ולא יודע מאיפה להביא או איך להתקין? איתור, התקנה והגדרה מלאה, גם למחשב בלי אינטרנט. במחירי רצפה.",
  h1="צריך תוכנה?<br><em>נשיג ונתקין.</em>",
  lead="לא יודע איזו תוכנה מתאימה, מאיפה להביא אותה או איך מתקינים? אנחנו מאתרים, מתקינים ומגדירים, גם במחשב בלי אינטרנט.",
  what=[("איתור התוכנה","נמצא את התוכנה שעושה בדיוק את מה שצריך."),("התקנה והגדרה","מותקנת, מוגדרת ומוכנה לעבודה."),("בלי אינטרנט","התקנה מלאה גם במחשב שאין בו אינטרנט."),("הדרכה קצרה","מסבירים איך עובדים איתה.")],
  who=["מי שעובד במחשב בלי אינטרנט","עסקים ומשרדים","מוסדות","כל מי שלא רוצה להסתבך"],
  steps=[("מספרים מה צריך","מה התוכנה צריכה לעשות."),("ממליצים","איזו תוכנה מתאימה, ובכמה."),("מתקינים","מוכן לעבודה.")],
  faq=[("אם אין תוכנה שמתאימה?","נבנה אחת. ראו תוכנות למחשב בהתאמה אישית."),("זה עובד גם בלי אינטרנט?","כן, זו בדיוק ההתמחות שלנו.")]),
 dict(path="/apps/", svc="apps", subj="פיתוח", icon="phone",
  title="פיתוח אפליקציות אנדרואיד במחירי רצפה | כשר טק",
  desc="פיתוח אפליקציות אנדרואיד לעסקים, למוסדות ולמכשירים סגורים: חדשות מאפס, שיפור קיימות, ואפליקציות שעובדות בלי אינטרנט. מהר ובמחירי רצפה.",
  h1="אפליקציה משלך.<br><em>מהר, ובמחיר רצפה.</em>",
  lead="אפליקציה שעושה בדיוק את מה שצריך, נבנית עם הכלים המתקדמים ביותר, ובמחיר שאי אפשר להתחרות בו.",
  what=[("אפליקציות חדשות","מרעיון לאפליקציה עובדת."),("שיפור קיימות","תיקונים, תוספות והתאמות לאפליקציה שכבר יש."),("בלי אינטרנט","אפליקציות שעובדות במכשירים סגורים ובנגנים."),("לעסקים ולמוסדות","הזמנות, רשימות, ניהול ומידע לחברים.")],
  who=["עסק שרוצה אפליקציה","מוסד, ישיבה או ארגון","בעלי נגנים ומכשירים סגורים","מי שיש לו רעיון"],
  steps=[("מספרים את הרעיון","מה האפליקציה צריכה לעשות."),("הצעה ברורה","מחיר וזמן מראש."),("אפליקציה מוכנה","בודקים יחד ומתקנים עד שזה מושלם.")],
  faq=[("כמה זמן זה לוקח?","אפליקציה פשוטה מוכנה בדרך כלל מהר מאוד. נאמר זמן מדויק בהצעה."),("אפשר לעדכן בהמשך?","כן, תמיד.")]),
 dict(path="/software/", svc="software", subj="פיתוח", icon="code",
  title="תוכנות למחשב בהתאמה אישית | אוטומציה לאקסל | כשר טק",
  desc="תוכנות וכלים למחשב בהתאמה אישית: אוטומציה לאקסל, לקבצים ולעבודה משרדית, ניהול נתונים ודוחות. לעסקים, למוסדות ולגמ\"חים, במחירי רצפה.",
  h1="כלי שחוסך <em>שעות עבודה</em>.<br>מהר ובזול.",
  lead="תוכנה שעושה בדיוק את מה שאתם צריכים, בלי לשלם סכומי עתק למתכנת.",
  what=[("אוטומציה לאקסל","דוחות, חישובים וסידור נתונים בלחיצה."),("קבצים ומסמכים","שינוי שמות, המרות, מיזוג והדפסה בכמויות."),("ניהול נתונים","רשימות, לקוחות, תרומות והלוואות במקום אחד."),("כלים בהתאמה אישית","כל מה שחוזר על עצמו כל יום.")],
  who=["משרדים ועסקים","גמ\"חים ומוסדות","מי שעובד הרבה עם אקסל","כל מי שנמאס לו מעבודה חוזרת"],
  steps=[("מספרים מה מעייף","איזו עבודה חוזרת על עצמה."),("הצעה ברורה","מחיר מראש."),("כלי מוכן","עובד, ובדוק על הנתונים שלכם.")],
  faq=[("זה עובד בלי אינטרנט?","כן, ברוב המקרים."),("זה מסובך לשימוש?","לא. בונים בדיוק לפי איך שאתם עובדים.")]),
 dict(path="/websites/", svc="websites", subj="אתר", icon="globe",
  title="בניית אתרים לעסקים במחירי רצפה | כשר טק",
  desc="בניית אתר תדמית ואתר עסקי: עיצוב אישי, מותאם לטלפון, טופס פנייה למייל, ממשק לעדכון תכנים והקמה בגוגל. במחירי רצפה.",
  h1="אתר לעסק <em>שמביא לקוחות</em>.<br>במחיר רצפה.",
  lead="אתר מעוצב, מהיר ומוכן לחיפוש בגוגל, עם עיצוב גרפי מקצועי מהצוות שלנו.",
  what=[("עיצוב אישי","מותאם לעסק ולציבור, מהמעצבת שלנו."),("טלפון ומחשב","נראה מצוין בכל מסך."),("טופס פנייה","פניות מגיעות ישר למייל."),("עדכון בעצמך","ממשק פשוט לעדכון תכנים, מחירים ומוצרים."),("גוגל","מוכן לחיפוש, עם כתובת ואחסון.")],
  who=["עסקים קטנים","מוסדות וארגונים","בעלי מקצוע","גמ\"חים"],
  steps=[("מספרים על העסק","מה רוצים שיהיה באתר."),("עיצוב","רואים ומתקנים."),("האתר באוויר","מוכן, ומוכר לגוגל.")],
  faq=[("אפשר לעדכן לבד?","כן, יש ממשק פשוט."),("כולל גם לוגו?","אפשר. המעצבת שלנו תעצב לוגו ומיתוג באותה הזדמנות.")]),
 dict(path="/translate/", svc="translate", subj="פיתוח", icon="lang",
  title="תרגום אפליקציות לעברית | כשר טק",
  desc="תרגום אפליקציות לעברית מלאה: ממשק ותכנים, התאמה לכתיבה מימין לשמאל, גם לאפליקציות שאין להן גרסה רשמית בעברית.",
  h1="האפליקציה שלך,<br><em>בעברית מלאה.</em>",
  lead="תרגום מסודר של ממשק ותכנים, גם כשלאפליקציה אין גרסה רשמית בעברית.",
  what=[("תרגום הממשק","כל הכפתורים, התפריטים וההודעות."),("ימין לשמאל","התצוגה מסודרת כמו שצריך."),("גם בלי תמיכה רשמית","גם באפליקציות שלא נועדו לתרגום.")],
  who=["בעלי נגנים","מבוגרים שלא קוראים אנגלית","עסקים"],
  steps=[("שולחים את האפליקציה","או את שמה."),("מתרגמים","ובודקים שהכול נראה טוב."),("מתקינים","מוכן לשימוש.")],
  faq=[("זה עובד באפליקציה שכבר מותקנת?","מקבלים גרסה מתורגמת שמחליפה אותה.")]),
 dict(path="/plugins/", svc="scripts", subj="פיתוח", icon="bolt",
  title="תוספים וסקריפטים לדפדפן ולתוכנות | כשר טק",
  desc="תוסף שנכנס לדפדפן או לתוכנה שכבר יש לכם וחוסך שעות: טפסים שממלאים את עצמם, נתונים שעוברים לאקסל וכפתורים חדשים באתרים. במחירי רצפה.",
  h1="שעה של עבודה כל יום,<br><em>בשנייה אחת.</em>",
  lead="תוסף הוא תוכנה קטנה שנכנסת לדפדפן או לתוכנה שאתם כבר משתמשים בה, ומוסיפה בדיוק את מה שחסר.",
  what=[("לחיצה אחת במקום עשר","פעולה חוזרת הופכת לכפתור."),("טפסים שממלאים את עצמם","בלי הקלדה ובלי טעויות."),("נתונים שעוברים לבד","מאתר לאקסל, מאקסל למסמך."),("כפתור שחסר","בדיוק באתר או במערכת שאתם עובדים בהם.")],
  who=["משרדים","מי שעובד במערכות אינטרנטיות כל יום","עסקים ומוסדות"],
  steps=[("מספרים מה מעייף","איזו פעולה חוזרת."),("בונים","מהר ובזול."),("חוסכים זמן","מהיום הראשון.")],
  faq=[("זה בטוח?","כן. התוסף עושה רק את מה שנבנה לעשות, ואתם רואים בדיוק מה.")]),
 dict(path="/kosher-player/", svc="players", subj="הכשרת נגן", icon="music",
  title="נגן כשר: נגן אנדרואיד בלי אינטרנט ובלי סרטים | כשר טק",
  desc="מה זה נגן כשר, ואיך בוחרים? נגן אנדרואיד בלי אינטרנט ובלי סרטים, בשלוש גרסאות: שמור, שמור עם חנות פנימית, או פתוח להתקנה. נגן חדש מהחנות או הכשרה של הנגן שכבר יש לך, במחירי רצפה.",
  h1="נגן כשר.<br><em>בלי אינטרנט, בלי סרטים.</em>",
  lead="נגן אנדרואיד כשר הוא נגן שהאינטרנט מוסר מתוך המערכת שלו, ואין בו סרטים. נשארים שיעורים, מוזיקה, הקלטה וכלים שימושיים, בדיוק לפי מה שבחרת. אפשר לקנות נגן כשר מוכן, או להכשיר את הנגן שכבר יש לך.",
  what=[("האינטרנט מוסר, לא רק נחסם","WiFi ונתונים מוסרים ברמת המערכת, כך שאין דרך פשוטה להחזיר אותם."),
        ("בלי סרטים","אין נגן וידאו ואין דרך לראות סרטים, גם לא מקבצים."),
        ("שלוש גרסאות","שמור, שמור עם חנות פנימית של אפליקציות מאושרות, או גרסה פתוחה להתקנה מבחוץ."),
        ("שיעורים ותכנים","שיעורים, ספרי קודש ותכנים נטענים מראש לפי הבקשה."),
        ("נגן חדש או נגן שלך","נגני הזמיר מהחנות שלנו מגיעים מוכשרים, ואפשר להכשיר גם נגן שכבר יש לך."),
        ("מחיר רצפה","הצעה ברורה מראש, גם להכשרה של כמה נגנים זהים.")],
  who=["בחורי ישיבה","ילדים ונערים","מבוגרים שרוצים נגן פשוט","מוסדות וישיבות שצריכים כמה נגנים זהים"],
  steps=[("בוחרים","נגן חדש מהחנות, או הנגן שכבר יש לך, וגרסה שמתאימה."),("מכשירים","מסירים את האינטרנט והסרטים ומכניסים את מה שבחרת."),("מקבלים נגן כשר","בדוק ומוכן לשימוש. אפשר לשנות גרסה גם אחר כך.")],
  faq=[("מה ההבדל בין נגן כשר לנגן רגיל?","בנגן כשר האינטרנט מוסר מתוך המערכת ואין סרטים. בנגן רגיל אפשר בדרך כלל לגלוש ולראות סרטים."),
       ("אפשר להכשיר נגן שכבר יש לי?","כן, כמעט כל נגן אנדרואיד. מספרים לנו איזה דגם, ונאמר מה אפשר לעשות ובכמה."),
       ("איזו גרסה מתאימה לי?","הגרסה השמורה מתאימה למי שרוצה רק את הבסיס. החנות הפנימית מוסיפה אפליקציות שנבדקו ואושרו. הגרסה הפתוחה מיועדת לשימוש מתקדם."),
       ("יש משחקים בנגן?","אנחנו לא תומכים במשחקים ולא מכניסים אותם."),
       ("אפשר לקנות נגן כשר מוכן?","כן. נגני הזמיר והזמיר פלוס בחנות שלנו מגיעים מוכשרים, בגרסה שבוחרים.")]),
]
import json as _jsonmod
def _json_dumps(o):
    return _jsonmod.dumps(o, ensure_ascii=False).replace("</", "<\\/")
def landing(L):
    p = head(L["title"], L["desc"], L["path"])
    what = "".join('<li><strong>%s</strong><br>%s</li>' % w for w in L["what"])
    who = "".join('<li>%s</li>' % w for w in L["who"])
    steps = "".join('<li><strong>%s</strong><br>%s</li>' % s for s in L["steps"])
    faq = "".join('<details class="faq"><summary>%s</summary><p>%s</p></details>' % f for f in L["faq"])
    faq += '<script type="application/ld+json">%s</script>' % _json_dumps({"@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in L["faq"]]})
    price = L.get("price") or f'<p><span class="price" data-svc="{L["svc"]}">במחיר רצפה</span></p>'
    cta = L.get("cta") or f'<a class="btn primary" href="/contact/?subject={L["subj"]}">לקבלת הצעה</a><a class="btn ghost" href="/services/">לכל השירותים</a>'
    p += f'''<section class="hero lp"><div class="wrap"><div>
  <p class="pricebadge">מחירי רצפה · הצעה ברורה מראש</p>
  <h1>{L["h1"]}</h1><p class="lead">{L["lead"]}</p>
  {price}
  <div class="cta">{cta}</div>
</div><div class="ico lpico">{ICONS[L["icon"]]}</div></div></section>
<section class="block"><div class="wrap"><h2 class="title">מה מקבלים</h2><ul class="feat">{what}</ul></div></section>
{L.get("extra", "")}<section class="block alt"><div class="wrap"><h2 class="title">למי זה מתאים</h2><ul class="feat">{who}</ul></div></section>
<section class="block"><div class="wrap"><h2 class="title">איך זה עובד</h2><ol class="steps">{steps}</ol></div></section>
<section class="block alt"><div class="wrap"><h2 class="title">שאלות נפוצות</h2>{faq}</div></section>
'''
    p += CTA_BAND + foot()
    write(L["path"], p)
for _L in LANDINGS: landing(_L)
# ---------- PLAYER EDITING BLOCKS (shown on the players page) ----------
a = '''<section class="block"><div class="wrap">
<h2 class="title">איך אנחנו נכנסים לנגן</h2>
<p class="sub">שלוש שיטות, לפי הדגם ולפי כמה עמוק צריך להגיע.</p>
<div class="grid c3">'''
a += card("shield","חסימה וניהול (MDM)","הנגן עובר לניהול מלא, בלי פריצה ובלי לפגוע בתוכנה של היצרן.",["חסימת אפליקציות, הגדרות והתקנות","נעילה שקשה מאוד לעקוף","אפשר להוסיף ולהוריד בהמשך"],price="מתאים לרוב הנגנים")
a += card("bolt","רוט ועריכת המערכת","גישה לליבת המערכת: מסירים ומשנים כל מה שצריך, מבפנים.",["הסרת רכיבים מהמערכת עצמה","הסרת האינטרנט, הדפדפנים והחנות לגמרי","עריכה עמוקה של המערכת"],price="לנגנים נתמכים")
a += card("phone","קושחה ייעודית","בונים לנגן מערכת משלו, נקייה וסגורה כבר מההתחלה.",["מערכת שנבנתה מחדש","קובץ מוכן לצריבה","מתאים להכשרת כמה נגנים זהים"],price="לפי דגם")
a += '''</div></div></section>
<section class="block alt"><div class="wrap">
<h2 class="title">למה אף אחד לא עושה את זה?</h2>
<div class="grid c2 whyc">
<article class="card"><h3>כל נגן שונה</h3><p>אין "כפתור הכשרה". כל דגם בנוי אחרת, ומה שעובד באחד שובר את השני. צריך להכיר את הנגן מבפנים.</p></article>
<article class="card"><h3>להסיר, לא רק לחסום</h3><p>חסימה רגילה אפשר לעקוף. כדי שהאינטרנט באמת לא יהיה, מוציאים אותו מתוך המערכת, בלי לפגוע בשמע, בבלוטות' ובשאר הדברים.</p></article>
<article class="card"><h3>כל תוכנה נבדקת</h3><p>תוכנה שנראית תמימה יכולה לפתוח דלת לאינטרנט או לסרטים. לכן כל דבר נבדק על הנגן עצמו לפני שהוא נכנס.</p></article>
<article class="card"><h3>עבודה קטנה, מחיר קטן</h3><p>אצל אחרים זה לא שווה את הזמן, ולכן או שלא יעשו, או שיגבו הרבה. אצלנו זו ההתמחות, ולכן זה מהיר ובמחיר רצפה.</p></article>
</div>
</div></section>
<section class="block"><div class="wrap">
<h2 class="title">מה עוד אפשר לעשות בנגן</h2>
<p class="sub">הנגן מוכשר אצלנו בלי אינטרנט. מכאן, אפשר לבנות כמעט כל שילוב:</p>
<ul class="feat">
<li><strong>הסרת האינטרנט מהנגן</strong>: WiFi ונתונים מוסרים ברמת המערכת, לא רק חסומים</li>
<li><strong>הסרת דפדפנים, חנות אפליקציות ואפליקציות מובנות</strong> שאין בהן צורך</li>
<li><strong>חסימת מצלמה, גלריה והעברת קבצים</strong>, או כל שילוב אחר</li>
<li><strong>שיעורים ותכנים</strong> שנטענים מראש</li>
<li><strong>נגן לילד או לנער</strong> עם מה שמתאים לו בלבד</li>
<li><strong>הכשרת כמה נגנים זהים</strong> לישיבות, למוסדות ולעסקים</li>
<li><strong>אפליקציה ייעודית</strong> שנבנית במיוחד לנגן שלך</li>
<li><strong>ושאר התאמות</strong>: אם יש צורך מסוים, כנראה שאפשר לעשות אותו</li>
</ul>
</div></section>
'''
PLAYER_EDIT = a
write("/android/", '''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><title>הכשרת נגני אנדרואיד | כשר טק</title>
<link rel="canonical" href="https://kosher-tek.com/players/"><meta http-equiv="refresh" content="0;url=/players/"></head>
<body><p><a href="/players/">לדף הכשרת נגני אנדרואיד</a></p></body></html>''')
# ---------- SHOP PRODUCTS: one indexable page per player ----------
# Prices: fill "price" with a number in shekels (e.g. 450) to show it on the page and to Google.
# Keep it in step with the price set in the admin panel (/admin/).
SHOP_PRODUCTS = [
 dict(slug="zamir", pid="m393", name="הזמיר", price=359, status="order",
      lead="הנגן הקומפקטי בסדרת הזמיר: נגן אנדרואיד כשר, בלי אינטרנט ובלי סרטים.",
      specs=["16GB אחסון (או 64GB לפי בקשה)", "3GB זיכרון ומעבד 8 ליבות", "בלי פנס ובלי מצלמה", "בקופסה: אוזניות, כבל וכיסוי מגן"],
      images=["/assets/products/zamir-set.jpg", "/assets/products/zamir-front.jpg"]),
 dict(slug="zamir-plus", pid="m36plus", name="הזמיר פלוס", price=469, status="order",
      lead="הדגם המשודרג בסדרת הזמיר: נגן אנדרואיד כשר עם פנס ומצלמה שאפשר לסגור.",
      specs=["32GB אחסון", "פנס", "מצלמה (אפשר לסגור)", "כפתור ייעודי בצד המכשיר"],
      images=["/assets/products/zamir-plus-front.jpg", "/assets/products/zamir-plus-back.jpg"]),
]
SHOP_COMMON = ["אנדרואיד, מסך מגע 4 אינץ' וגוף מתכת", "רמקול מובנה ושקע לאוזניות", "Bluetooth ורדיו FM", "הקלטה",
               "כרטיס זיכרון להרחבה", "סוללה ליותר מ-20 שעות שמיעה", "מגיע מוכשר, בלי אינטרנט ובלי סרטים"]
_STATUS_TXT = {"in": "במלאי", "out": "אזל מהמלאי", "order": "אפשר להזמין"}
_AVAIL = {"in": "https://schema.org/InStock", "out": "https://schema.org/OutOfStock", "order": "https://schema.org/BackOrder"}

def _shop_static_cards():
    out = ""
    for P in SHOP_PRODUCTS:
        price = ('<span class="pprice">%s ₪</span>' % P["price"]) if P["price"] else ""
        out += ('<article class="card product"><div class="pimgwrap"><img class="pimg" src="%s" alt="%s" loading="lazy"></div>'
                '<div class="ptitle"><h3><a href="/shop/%s/">%s</a></h3>%s</div><p class="plead">%s</p>'
                '<a class="btn primary pcta" href="/shop/%s/">לפרטים</a></article>') % (
                P["images"][0], P["name"], P["slug"], P["name"], price, P["lead"], P["slug"])
    return out

def product_page(P):
    title = "%s: נגן אנדרואיד כשר%s | כשר טק" % (P["name"], (" ב-%s ₪" % P["price"]) if P["price"] else "")
    desc = "%s %s. בשלוש גרסאות: שמור, שמור עם חנות פנימית, או פתוחה להתקנה. %s" % (P["lead"], ", ".join(P["specs"][:3]), _STATUS_TXT[P["status"]] + ".")
    path = "/shop/%s/" % P["slug"]
    ld = {"@context": "https://schema.org", "@type": "Product", "name": P["name"], "description": P["lead"],
          "image": [SITE + u for u in P["images"]], "brand": {"@type": "Brand", "name": "כשר טק"},
          "url": SITE + path}
    if P["price"]:
        ld["offers"] = {"@type": "Offer", "price": str(P["price"]), "priceCurrency": "ILS",
                        "availability": _AVAIL[P["status"]], "url": SITE + path,
                        "seller": {"@type": "Organization", "name": "כשר טק"},
                        # no shipping (pickup only); returns within 7 days
                        "shippingDetails": {"@type": "OfferShippingDetails", "doesNotShip": True,
                                            "shippingDestination": {"@type": "DefinedRegion", "addressCountry": "IL"}},
                        "hasMerchantReturnPolicy": {"@type": "MerchantReturnPolicy", "applicableCountry": "IL",
                                                    "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
                                                    "merchantReturnDays": 7, "returnMethod": "https://schema.org/ReturnInStore"}}
    pg = head(title, desc, path)
    gal = "".join('<img class="pimg" src="%s" alt="%s" loading="lazy" style="max-width:48%%;margin:4px">' % (u, P["name"]) for u in P["images"])
    price = ('<p class="pricebadge">%s ₪</p>' % P["price"]) if P["price"] else '<p class="pricebadge">מחיר רצפה, בהצעה ברורה מראש</p>'
    pg += f'''<section class="pagehead"><div class="wrap"><h1>{P["name"]}: נגן אנדרואיד כשר</h1><p>{P["lead"]}</p></div></section>
<section class="block"><div class="wrap">
<div class="grid c2"><div>{gal}</div><div>
{price}<p><span class="tag">{_STATUS_TXT[P["status"]]}</span></p>
<h2 class="title">מפרט</h2><ul class="feat">{"".join("<li>%s</li>" % x for x in P["specs"] + SHOP_COMMON)}</ul>
<div class="cta"><a class="btn primary" href="/contact/?product={P["name"]}">{"להזמנה" if P["status"] == "in" else "עדכנו אותי כשיחזור" if P["status"] == "out" else "לבירור והזמנה"}</a><a class="btn ghost" href="/shop/">לכל הנגנים</a></div>
</div></div>
<h2 class="title" style="margin-top:44px">שלוש גרסאות</h2>
<ul class="feat"><li><strong>שמור</strong><br>אפליקציות בסיס בלבד, בלי שום התקנה.</li><li><strong>שמור עם חנות פנימית</strong><br>הבסיס, ובנוסף חנות פנימית של אפליקציות שנבדקו ואושרו.</li><li><strong>גרסה פתוחה</strong><br>אפשר להתקין אפליקציות גם מבחוץ. עדיין בלי אינטרנט ובלי סרטים.</li></ul>
<p class="more-svc"><a href="/kosher-player/">מה זה נגן כשר ←</a>{' · <a href="/kosher-player-camera/">נגן כשר עם מצלמה ←</a>' if P["slug"] == "zamir-plus" else ""}</p>
</div></section>
<script type="application/ld+json">{_json_dumps(ld)}</script>
'''
    pg += CTA_BAND + foot()
    write(path, pg)

# ---------- KOSHER PLAYER WITH CAMERA (landing page around the Zamir Plus) ----------
_plus = next(P for P in SHOP_PRODUCTS if P["slug"] == "zamir-plus")
landing(dict(path="/kosher-player-camera/", svc="players", subj="הכשרת נגן", icon="music",
  title="נגן כשר עם מצלמה, בלי אינטרנט ובלי סרטים | כשר טק",
  desc="נגן כשר עם מצלמה: הזמיר פלוס, נגן אנדרואיד עם מסך מגע, מצלמה ופנס, בלי אינטרנט ובלי סרטים. אפשר להזמין גם עם מצלמה סגורה.",
  h1="נגן כשר עם מצלמה.<br><em>בלי אינטרנט, בלי סרטים.</em>",
  lead="הזמיר פלוס הוא נגן אנדרואיד כשר עם מצלמה ופנס. האינטרנט מוסר מתוך המערכת, ומי שלא רוצה מצלמה יכול לבקש שתהיה סגורה.",
  price='<p><span class="price">הזמיר פלוס: %s ₪</span></p>' % _plus["price"],
  cta='<a class="btn primary" href="/shop/zamir-plus/">לפרטים על הזמיר פלוס</a><a class="btn ghost" href="/shop/">לכל הנגנים</a>',
  what=[("מצלמה לבחירתך","פתוחה, או סגורה לפי הבקשה."),("פנס","מובנה בנגן."),
        ("בלי אינטרנט","מוסר ברמת המערכת, לא רק חסום."),("בלי סרטים ובלי משחקים","זה הבסיס בכל הנגנים שלנו."),
        ("מסך מגע 4 אינץ\'","גוף מתכת, רמקול מובנה ושקע לאוזניות."),("32GB אחסון","ואפשר להוסיף כרטיס זיכרון.")],
  extra='''<section class="block"><div class="wrap">
<h2 class="title">עם מצלמה או בלי?</h2>
<p class="sub">בסדרת הזמיר יש שני נגנים כשרים. זה ההבדל ביניהם:</p>
<table class="cmp-diff"><thead><tr><th></th><th><a href="/shop/zamir/" style="color:inherit">הזמיר</a></th><th><a href="/shop/zamir-plus/" style="color:inherit">הזמיר פלוס</a></th></tr></thead><tbody>
<tr><td>מצלמה</td><td>לא</td><td>כן (אפשר לסגור)</td></tr>
<tr><td>פנס</td><td>לא</td><td>כן</td></tr>
<tr><td>אחסון</td><td>16GB (או 64GB לפי בקשה)</td><td>32GB</td></tr>
<tr><td>מחיר</td><td>%s ₪</td><td>%s ₪</td></tr>
</tbody></table>
</div></section>
''' % (SHOP_PRODUCTS[0]["price"], _plus["price"]),
  who=["מי שרוצה נגן כשר וגם לצלם","מי שצריך פנס זמין","מי שרוצה את הדגם המשודרג, גם עם מצלמה סגורה"],
  steps=[("בוחרים גרסה","שמור, שמור עם חנות פנימית, או גרסה פתוחה."),("מחליטים על המצלמה","פתוחה או סגורה."),("מתאמים הזמנה","התשלום אינו באתר. מתאמים הכול ישירות.")],
  faq=[("יש נגן כשר עם מצלמה?","כן. הזמיר פלוס הוא נגן אנדרואיד כשר עם מצלמה, בלי אינטרנט ובלי סרטים."),
       ("אפשר לסגור את המצלמה?","כן. מבקשים את זה בהזמנה."),
       ("יש בנגן משחקים?","אנחנו לא תומכים במשחקים ולא מכניסים אותם."),
       ("יש לי כבר נגן עם מצלמה. אפשר להכשיר אותו?","כמעט כל נגן אנדרואיד אפשר להכשיר, ולבחור אם המצלמה תישאר או תיחסם. מספרים לנו איזה דגם, ונאמר מה אפשר."),
       ("כמה עולה נגן כשר עם מצלמה?","הזמיר פלוס עולה %s ₪." % _plus["price"])]))

# ---------- SHOP ----------
sh = head("חנות נגנים | כשר טק: נגני אנדרואיד מוכשרים",
          "הקו השמור: נגני אנדרואיד מוכשרים בלי אינטרנט ובלי סרטים, בשלוש גרסאות. סדרת הזמיר: הזמיר והזמיר פלוס עם פנס ומצלמה. אנדרואיד, מסך מגע 4 אינץ', Bluetooth ורדיו. מגיעים מוכנים, בלי אינטרנט.", "/shop/")
sh += '''<section class="pagehead"><div class="wrap"><h1>הקו השמור</h1><p>נגני אנדרואיד שנבחרו בקפידה ומגיעים מוכשרים ומוכנים לשימוש. אנחנו לא מוכרים מה שאנחנו לא עומדים מאחוריו.</p></div></section>
<section class="block"><div class="wrap">
<div class="guard"><strong>בכל הנגנים שלנו:</strong> בלי אינטרנט ובלי סרטים. אנחנו לא תומכים במשחקים ולא מכניסים אותם. זה לא תוסף, זה הבסיס.</div>
<div class="intro2">
<div><h2 class="title">מה זה נגן אנדרואיד?</h2>
<p>תחשוב על פלאפון כשר, רק בלי שיחות ועם מסך מגע גדול ונוח. שומעים בו שיעורים ושירים, מקליטים, ויכולים להיות בו גם ספרי קודש, מפות, מחשבון ועוד הרבה דברים שימושיים. הכול עובד בלי אינטרנט.</p>
<p>ההבדל בין נגן טוב לנגן מסוכן הוא איך הכשירו אותו. אצלנו האינטרנט מוסר מתוך המערכת עצמה, כל תוכנה נבדקת על הנגן לפני שהיא נכנסת, ואתה בוחר בדיוק מה יהיה בו.</p></div>
<ul class="pros"><li><strong>בלי אינטרנט</strong>, מוסר מבפנים ולא רק חסום</li><li><strong>בלי סרטים ובלי משחקים</strong></li><li><strong>רק מה שבחרת</strong>, וכל דבר נבדק על הנגן</li><li><strong>אפשר לשנות</strong> אחר כך, אם תצטרך</li></ul>
</div>
<h2 class="title" id="versions">שלוש גרסאות</h2>
<p class="sub">כל נגן בחנות אפשר להזמין בכל אחת מהגרסאות. בוחרים לפי הצורך, מהשמורה ביותר.</p>
<div class="grid c3 tiers">
<article class="card tier"><span class="tnum">1</span><h3>שמור</h3><p>אפליקציות בסיס בלבד, בלי שום התקנה.</p><ul><li>נגן, רדיו, הקלטה ושיעורים</li><li>שעון, מחשבון, לוח שנה וקבצים</li><li>אי אפשר להוסיף אפליקציות</li></ul><span class="tag">השמור ביותר</span></article>
<article class="card tier"><span class="tnum">2</span><h3>שמור עם חנות פנימית</h3><p>כל הבסיס, ובנוסף חנות פנימית נרחבת של אפליקציות שנבדקו ואושרו.</p><ul><li>מבחר רחב של אפליקציות מאושרות</li><li>מתקינים רק מתוך החנות הפנימית</li><li>בלי התקנה מבחוץ ובלי משחקים</li></ul></article>
<article class="card tier"><span class="tnum">3</span><h3>גרסה פתוחה: התקנה מבחוץ</h3><p>לשימוש מתקדם: אפשר להתקין אפליקציות גם מבחוץ.</p><ul><li>התקנת קבצי אפליקציה מבחוץ</li><li>משחקים: אנחנו לא תומכים בהם ולא מכניסים אותם, אבל בפועל אפשר להתקין לבד</li><li>עדיין בלי אינטרנט ובלי סרטים</li></ul></article>
</div>
<div class="quizcta"><div><strong>לא בטוח איזו גרסה מתאימה לך?</strong><span>כמה שאלות פשוטות, ונמליץ על נגן וגרסה.</span></div><button type="button" class="btn primary" id="quizopen">צריך עזרה בבחירת גרסה?</button></div>
<div id="quiz" class="quiz" hidden></div>
<h2 class="title" style="margin-top:44px">מה אפשר שיהיה בנגן</h2>
<p class="sub">דוגמאות למה שאפשר להכניס. כל דבר נבדק אצלנו על הנגן עצמו לפני שהוא נכנס.</p>
<div class="grid c3 catgrid" id="catalog"></div>
<h2 class="title" style="margin-top:44px">הנגנים</h2>
<div class="grid c2" id="products">''' + _shop_static_cards() + '''</div>
<h2 class="title" style="margin-top:44px">השוואה בין הנגנים</h2>
<div class="cmp">
<div class="cmp-both"><h3>בשני הנגנים</h3><ul>
<li>אנדרואיד, מסך מגע 4 אינץ' וגוף מתכת</li><li>רמקול מובנה ושקע לאוזניות</li><li>Bluetooth ורדיו FM</li><li>הקלטה</li>
<li>כרטיס זיכרון להרחבה</li><li>קורא ספרים, שעון ומד צעדים</li><li>סוללה ליותר מ-20 שעות שמיעה</li><li>קבצי שמע: MP3, WAV, FLAC, AAC, OGG</li>
<li>מגיעים מוכשרים, בלי אינטרנט</li></ul></div>
<table class="cmp-diff"><thead><tr><th>מה שונה</th><th>הזמיר</th><th>הזמיר פלוס</th></tr></thead><tbody>
<tr><td>אחסון</td><td>16GB (או 64GB לפי בקשה)</td><td>32GB</td></tr>
<tr><td>פנס</td><td>לא</td><td>כן</td></tr>
<tr><td>מצלמה</td><td>לא</td><td>כן (אפשר לסגור)</td></tr>
</tbody></table>
</div>
<div class="note" style="margin-top:24px">התשלום אינו מתבצע באתר. אחרי יצירת קשר נתאם הכול ישירות.</div></div></section>
'''
sh += foot()
write("/shop/", sh)
for _P in SHOP_PRODUCTS: product_page(_P)

# ---------- PLAYER KASHERING (a player the customer already has) ----------
_i = sh.index('<div class="intro2">'); _j = sh.index('<h2 class="title" style="margin-top:44px">הנגנים</h2>')
_core = sh[_i:_j]
_v = _core.index('<h2 class="title" id="versions">')
_levels = PLAYER_EDIT[:PLAYER_EDIT.index('<h2 class="title">מה עוד אפשר לעשות בנגן</h2>')]
_poss = PLAYER_EDIT[PLAYER_EDIT.index('<h2 class="title">מה עוד אפשר לעשות בנגן</h2>'):]
_core = _core[:_v] + '</div></section>\n' + _levels + '<section class="block"><div class="wrap">\n' + _core[_v:] + _poss.replace('</div></section>', '', 1)
_core = _core.replace("כל נגן בחנות אפשר להזמין בכל אחת מהגרסאות. בוחרים לפי הצורך, מהשמורה ביותר.", "את הנגן שלך אפשר להכשיר בכל אחת מהגרסאות. בוחרים לפי הצורך, מהשמורה ביותר.")
_core = _core.replace("כמה שאלות פשוטות, ונמליץ על נגן וגרסה.", "כמה שאלות פשוטות, ונמליץ על הגרסה שמתאימה לך.")
_core = _core.replace('<div id="quiz" class="quiz" hidden></div>', '<div id="quiz" class="quiz" data-mode="kasher" hidden></div>')
pl = head("הכשרת נגנים: נגן אנדרואיד כשר בלי אינטרנט | כשר טק",
          "נגן כשר בדיוק כמו שצריך: הכשרת נגני אנדרואיד מכל הדגמים, במחירי רצפה: חסימה וניהול (MDM), רוט וקושחה ייעודית, בלי אינטרנט ובלי סרטים, בשלוש גרסאות ועם כל מה שתרצה שיהיה בנגן. מה שאף אחד לא עושה.", "/players/")
pl += '''<section class="pagehead"><div class="wrap"><h1>הכשרת נגני אנדרואיד: נגן כשר בדיוק כמו שצריך</h1><p>ההתמחות שלנו, במחיר רצפה: עבודות שאף אחד לא עושה, או שאצל אחרים יקרות מדי. יש לך נגן? נכשיר אותו בדיוק לפי מה שאתה צריך: בלי אינטרנט, בלי סרטים, ורק עם מה שבחרת. כל הדגמים. בסמארטפונים אנחנו לא נוגעים.</p></div></section>
<section class="block"><div class="wrap">
<div class="guard"><strong>בכל נגן שאנחנו מכשירים:</strong> האינטרנט מוסר מתוך המערכת, ואין סרטים. אנחנו לא תומכים במשחקים ולא מכניסים אותם.</div>
''' + _core + '''<h2 class="title" style="margin-top:44px">איך זה עובד</h2>
<ol class="steps">
<li><strong>מספרים לנו</strong><br>איזה נגן יש לך ומה אתה רוצה שיהיה בו. השאלון למעלה עושה את זה בדקה.</li>
<li><strong>מביאים או שולחים</strong><br>את הנגן אלינו, ומקבלים מחיר ברור מראש.</li>
<li><strong>מקבלים נגן מוכשר</strong><br>בדוק, מוכן לשימוש, ואפשר לשנות גרסה גם אחר כך.</li>
</ol>
<p class="more-svc">מה זה בעצם נגן כשר, ומה ההבדל בין הגרסאות? <a href="/kosher-player/">כל מה שצריך לדעת על נגן כשר ←</a></p>
<p class="more-svc">צריך גם מצלמה? <a href="/kosher-player-camera/">נגן כשר עם מצלמה ←</a></p>
<p class="more-svc">אין לך נגן? <a href="/shop/">אפשר לקנות נגן מוכשר מהקו השמור שלנו ←</a></p>
</div></section>
'''
pl += CTA_BAND
pl += foot()
write("/players/", pl)

# ---------- FORUM (separate look, not part of the business site) ----------
FORUM = "מלאכת מחשבת"

def fhead(title, path, desc=None):
    idx = desc is not None
    meta = (f'<meta name="description" content="{html.escape(desc)}">\n<link rel="canonical" href="{SITE}{path}">\n<meta property="og:site_name" content="{FORUM}">\n<meta property="og:title" content="{html.escape(title)}">\n<meta property="og:description" content="{html.escape(desc)}">\n<script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebSite","name":"{FORUM}","alternateName":"פורום מלאכת מחשבת","url":"{SITE}/market/"}}</script>') if idx else '<meta name="robots" content="noindex">'
    return f'''<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
{meta}
<meta name="theme-color" content="#14243f">
<link rel="icon" href="{V("assets/forum-icon.svg")}" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@500;700&family=Heebo:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="{V("assets/forum.css")}">
<script src="{V("assets/ask.js")}" defer></script>
</head>
<body class="forum">
<header class="fbar"><div class="fwrap">
  <a class="fbrand" href="/market/"><img src="{V("assets/forum-icon.svg")}" alt="" width="32" height="32">{FORUM}</a>
  <nav><a href="/market/"{' aria-current="page"' if path == "/market/" else ""}>הלוח</a><a href="/market/#/pros">אנשי מקצוע</a><a href="/market/rules/"{' aria-current="page"' if path == "/market/rules/" else ""}>כללי הלוח</a></nav>
  <div id="fuser" class="fuser"></div>
</div></header>
<main class="fmain"><div class="fwrap">
'''

def ffoot():
    return '''</div></main>
<footer class="ffoot"><div class="fwrap">
  <div><span class="fname">'''+FORUM+'''</span> · <span>כל בקשה ואיש מקצוע מאושרים ידנית</span></div>
  <a href="/market/#/contact">צור קשר עם ההנהלה</a>
</div></footer>
</body></html>
'''

# ---------- REQUEST ----------
r = head("בקשות ועבודות | כשר טק", "לוח בקשות ועבודות: מפרסמים מה צריך, ואנשי מקצוע וחברות לוקחים את העבודה.", "/request/")
r += f'''<section class="pagehead"><div class="wrap"><h1>בקשות ועבודות</h1><p>צריך עזרה במשהו? מפרסמים בקשה, ואנשי מקצוע וחברות מהתחום לוקחים אותה. בלי מתווכים ובלי הפתעות.</p></div></section>
<section class="block"><div class="wrap"><div class="grid c3">
<article class="card"><div class="ico">{ICONS["chat"]}</div><h3>מפרסמים בקשה</h3><p>כותבים מה צריך: תוכנה, אתר, עיצוב, כתיבה, התאמת מכשיר, עזרה טכנית או כל עבודה אחרת, ואפשר להוסיף תקציב וזמן רצוי.</p></article>
<article class="card"><div class="ico">{ICONS["shield"]}</div><h3>אנשי מקצוע נבחרים</h3><p>הגישה לבקשות פתוחה רק לאנשי מקצוע וחברות שאושרו, כדי לשמור על רמה ועל אמינות.</p></article>
<article class="card"><div class="ico">{ICONS["bolt"]}</div><h3>לוקחים ומבצעים</h3><p>איש מקצוע בוחר בקשה שמתאימה לו, מציע מחיר וזמן, ומתאם ישירות עם מי שביקש. פרטי הקשר נחשפים רק לאחר שהעבודה נלקחה.</p></article>
</div>
<div class="note" style="margin-top:24px"><strong>שלב ראשון.</strong> ההצטרפות, הבקשות וההצעות באישור ידני של הנהלת האתר. בהמשך תיגבה עמלה על עבודות, והכול מפורט בכללי האתר.</div>
<p style="margin-top:20px;display:flex;gap:12px;flex-wrap:wrap"><a class="btn primary" href="/market/">כניסה ללוח</a><a class="btn ghost" style="color:var(--green)" href="/contact/?subject=פיתוח">שליחת בקשה בטופס</a><a class="btn ghost" style="color:var(--green)" href="/contact/?subject=אחר">הצטרפות כאיש מקצוע</a><a class="link" href="/rules/">כללי האתר</a></p></div></section>
'''
r += foot()
write("/request/", r)

# ---------- MARKET ----------
mk = fhead(FORUM + " | פורום ולוח עבודות טכנולוגיה לציבור החרדי", "/market/", "מלאכת מחשבת: פורום ולוח עבודות טכנולוגיה. מפרסמים בקשה לעבודה במחשבים, נגנים, אפליקציות ותוכנות, ואנשי מקצוע מאושרים מגישים הצעות.")
mk += '''<noscript>הלוח דורש JavaScript.</noscript><div id="mk">טוען...</div>
<script src="%s" defer></script>
''' % V("assets/market.js")
mk += ffoot()
write("/market/", mk)

# ---------- BOARD ADMIN (separate from the business admin) ----------
ma = fhead("ניהול | " + FORUM, "/market/admin/")
ma += '''<div id="login" class="box" hidden style="max-width:360px;margin:8vh auto"><h1 style="margin:0 0 10px;font-size:1.3rem">ניהול הלוח</h1>
<label class="f">סיסמה<input type="password" id="pw" autocomplete="current-password"></label>
<button class="btn primary" id="go" type="button" style="margin-top:10px;width:100%">כניסה</button><div id="loginmsg" role="status" class="meta" style="margin-top:8px"></div></div>
<div id="app" hidden>
<div class="ptitle"><h1>ניהול הלוח</h1><button class="btn sm" id="out" type="button">יציאה</button></div>
<section id="boardbox" class="box" hidden></section>
<nav class="tabs" role="tablist">
<button data-tab="users" class="on">משתמשים <span id="ucount"></span></button><button data-tab="mreq">בקשות <span id="rcount"></span></button>
<button data-tab="partners">שותפים <span id="pcount"></span></button><button data-tab="est">הגדרות</button><button data-tab="contact">פניות <span id="kcount"></span></button></nav>
<section class="panel on" id="p-users"><div id="ulist"></div></section>
<section class="panel" id="p-mreq"><div id="rlist"></div></section>
<section class="panel" id="p-partners"><div id="clist"></div></section>
<section class="panel" id="p-contact"><div id="klist"></div></section>
<section class="panel" id="p-est"><div id="elist"></div><div class="act"><button class="btn primary" id="saveest" type="button">שמירה</button></div></section>
</div><div id="status" role="status" aria-live="polite"></div>
<script src="@@JS@@"></script>
<script src="@@INBOX@@"></script>
'''.replace("@@JS@@", V("assets/market-admin.js")).replace("@@INBOX@@", V("assets/market-inbox.js"))
ma += ffoot()
write("/market/admin/", ma)

# ---------- HUB: one private page with a button to every group (not linked from anywhere) ----------
HUB = [
 ("האתר העסקי (כשר טק)", [("האתר", "/"), ("ניהול האתר ופניות", "/admin/"), ("שירותים", "/services/"), ("חנות", "/shop/")] + ([("אטלס רומים", "/roms/")] if ROMS_ENABLED else [])),
 ("הצ'אט של הוועד", [("הצ'אט", "/chat/"), ("כניסת מנהל-על", "/chat/#/dev"), ("ניהול הקהילה", "/chat/#/admin")]),
 ("הפורום מלאכת מחשבת", [("הפורום", "/market/"), ("ניהול הפורום", "/market/admin/"), ("כללי הלוח", "/market/rules/")]),
 ("השרת", [("שולחן עבודה", "/desktop/"), ("ניהול השרת", "/panel/")]),
 ("כלים חיצוניים", [("גיטהאב: האתר", "https://github.com/shmuel-sinay/-atar-"), ("גיטהאב: הצ'אט", "https://github.com/shmuel-sinay/vaad-kmd"),
   ("Google Search Console", "https://search.google.com/search-console"), ("Supabase", "https://supabase.com/dashboard"), ("Netlify", "https://app.netlify.com/")]),
]
hb = '''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>כל המקומות</title>
<style>body{margin:0;font-family:system-ui,"Segoe UI",Arial,sans-serif;background:#f3f4f6;color:#1f2937;line-height:1.6}
main{max-width:760px;margin:0 auto;padding:28px 16px}h1{margin:0 0 18px;font-size:1.5rem}
section{background:#fff;border:1px solid #e5e7eb;border-radius:10px;padding:16px 18px;margin-bottom:14px}
h2{margin:0 0 10px;font-size:1.05rem;color:#4b5563}.b{display:flex;gap:10px;flex-wrap:wrap}
a{display:inline-block;padding:10px 20px;border-radius:8px;background:#1f2937;color:#fff;text-decoration:none;font-weight:600}
a:hover{background:#374151}</style></head><body><main><h1>כל המקומות</h1>'''
for _t, _ls in HUB:
    hb += "<section><h2>%s</h2><div class='b'>%s</div></section>" % (html.escape(_t), "".join('<a href="%s"%s>%s</a>' % (_h, ' target="_blank" rel="noopener"' if _h.startswith("http") else "", html.escape(_n)) for _n, _h in _ls))
hb += "</main></body></html>"
write("/hub/", hb)

# ---------- RULES ----------
RULES = [
 ("1. כללי", [
  "הלוח מיועד לציבור שומר תורה ומצוות, ופועל לפי כללים אלה. השימוש בלוח מהווה הסכמה להם.",
  "הלוח מתווך בין מי שזקוק לשירות לבין אנשי מקצוע וחברות. הצטרפות של אנשי מקצוע וכל בקשה שמתפרסמת כפופות לאישור ידני של מנהל הלוח.",
  "מנהל הלוח רשאי לסרב לבקשה, להסיר תוכן, להשעות או לחסום משתמש, בכל עת, גם בלי לפרט נימוקים.",
  "הלוח אינו פעיל בשבתות ובמועדים. פניות שיתקבלו בימים אלה יטופלו לאחריהם.",
 ]),
 ("2. הרשמה ואישור", [
  "מבקשי עבודה נכנסים מיד עם ההרשמה. כל בקשה שהם מפרסמים מתפרסמת רק לאחר אישור ידני.",
  "יש למסור פרטים נכונים ומלאים. החשבון אישי ואין להעבירו לאחר.",
  "אנשי מקצוע וחברות יאושרו רק לאחר בדיקה של תחום העיסוק והתאמתו לכללי הלוח. הגישה לבקשות הפתוחות ולהצעות מחיר מוגבלת לבעלי אישור.",
  "האחריות על שמירת הסיסמה היא על המשתמש.",
 ]),
 ("3. תחומי עבודה מותרים", [
  "פיתוח תוכנה וכלים, בניית אתרים והתאמתם.",
  "התאמת מכשירים ומחשבים והתקנות תוכנה.",
  "כתיבה, עריכה, הגהה, הקלדה ותרגום של תכנים מתאימים.",
  "עיצוב גרפי ומיתוג בסגנון הולם.",
  "הדרכה, ייעוץ טכנולוגי ושירותי משרד ועסק.",
  "תחום שאינו ברשימה: אפשר לבקש, והחלטת האישור נתונה למנהל הלוח.",
 ]),
 ("4. תוכן ועבודות שאסור לפרסם או לבצע", [
  "תוכן שאינו צנוע או שאינו הולם את הציבור שאליו הלוח מיועד, בטקסט ובתמונה. לא יועלו תמונות של נשים או בנות, או של חלקי גוף.",
  "פריצה, האזנה, מעקב אחר אדם, גניבת מידע או התחזות.",
  "עקיפה או הסרה של סינון וחסימה שהמשתמש או הקהילה בחרו, וכן יצירת גישה לתכנים בלתי מסוננים.",
  "משחקי הימורים והגרלות, ועבודות שמטרתן ריבית אסורה או הונאה.",
  "תוכן העוסק בדתות אחרות, בעבודה זרה או בחילול ערכי היהדות.",
  "תוכן מפלג, לשון הרע, הוצאת שם רע, השמצה, קללות וביטויים גסים. הדיבור בלוח הוא בלשון נקייה ומכובדת.",
  "פרסום עסקי של צד שלישי, קישורים חיצוניים לא מאושרים והפניה לאתרים שאינם מתאימים.",
 ]),
 ("5. בקשות והצעות מחיר", [
  "בקשה תכלול תיאור ברור של הצורך. מנהל הלוח רשאי לערוך, לדחות או להסיר בקשה.",
  "הלוח מציג הערכת מחיר אוטומטית. זו הערכה בלבד, ואינה התחייבות. המחיר הסופי נקבע בין הצדדים.",
  "רק אנשי מקצוע וחברות מאושרים רשאים להציע מחיר או לקחת עבודה.",
  "כל עבודה שנלקחה מסומנת בלוח, ופרטי הקשר של מי שביקש נחשפים רק למי שלקח אותה.",
  "מומלץ לסכם בכתב את היקף העבודה, המחיר ולוח הזמנים לפני תחילת הביצוע.",
 ]),
 ("6. עמלות", [
  "בשלב הנוכחי השימוש בלוח ללא עמלה.",
  "בעתיד תיגבה עמלה על עבודות שנסגרו דרך הלוח. כל מי שמצטרף ומשתמש בלוח מצהיר שהוא מבין זאת ומסכים לכך.",
  "שיעור העמלה ואופן גבייתה יפורסמו מראש ובכתב, ולא יחולו על עבודה שנלקחה לפני הפרסום.",
  "אין לעקוף את הלוח כדי להימנע מעמלה בעבודה שהוכרה דרכו.",
  "אנשי מקצוע שהוכרו כחברים מייסדים פטורים מעמלה לתקופה של שנה מיום ההכרה בהם, והתקופה אינה כוללת שינוי מעמד.",
 ]),
 ("7. פרטיות ושמירת מידע", [
  "פרטי קשר נחשפים רק במקרים הנדרשים לביצוע העבודה, כאמור בסעיף 5.",
  "אין למסור לאחרים פרטים שהתקבלו דרך הלוח, ואין להשתמש בהם לשום מטרה אחרת.",
  "מנהל הלוח רשאי לעיין בפניות, בבקשות ובהודעות בלוח לצורך בירור תלונות, אכיפת הכללים ושמירה על הציבור.",
 ]),
 ("8. מעמד הלוח ואחריות", [
  "הלוח משמש מתווך בלבד, ואינו צד לעסקה, להתקשרות או לעבודה שבין המזמין לבין המפתח.",
  "העבודה, תנאיה, איכותה, לוח הזמנים, התשלום עליה ותוכנה הם באחריות המזמין והמפתח בלבד.",
  "ללוח ולמנהליו אין כל אחריות לעבודה, לביצועה או לתוצאותיה, ולא לכל נזק או הפסד שייגרמו בעקבותיה.",
  "כל אחד מהצדדים אחראי לעצמו לכל הנובע מן העבודה שהוא מזמין או מבצע.",
 ]),
 ("9. תוכנית שותפים", [
  "לכל חבר בלוח יש קישור אישי. על כל מי שנרשם דרכו נצבר לו תגמול בקרדיטים, ואם מי שנרשם גם מזמין עבודה, נצבר בונוס נוסף.",
  "מנהל הלוח קובע את גובה התגמולים ואת השימוש בהם, ורשאי לבטל תגמול או לשנות את התוכנית כולה, בכל עת.",
  "אין תגמול על הזמנה עצמית, על חשבונות כפולים או על הזמנה שנעשתה בספאם או בהטעיה.",
 ]),
 ("10. אכיפה ופניות", [
  "הפרת הכללים עלולה לגרור הסרת תוכן, אזהרה, השעיה או חסימה.",
  "אפשר להגיש תלונה או ערעור דרך דף צור קשר, והחלטת מנהל הלוח היא הסופית.",
 ]),
 ("11. שינויים", [
  "מנהל הלוח רשאי לעדכן את הכללים. הנוסח העדכני מפורסם בדף זה, והמשך שימוש בלוח מהווה הסכמה לו.",
 ]),
]
ru = fhead("כללי הלוח | " + FORUM, "/market/rules/", "כללי הפורום והלוח של מלאכת מחשבת: איך מפרסמים בקשה, איך מגישים הצעה, ומה מותר ואסור.")
ru += '<div class="ptitle"><h1>כללי הלוח</h1></div><p class="sub">הכללים נועדו לשמור על לוח נקי, אמין ומתאים לציבור. נא לקרוא לפני ההצטרפות.</p><div class="fstack">'
for t, items in RULES:
    ru += '<article class="card"><h3>%s</h3><ul>%s</ul></article>' % (html.escape(t), "".join("<li>%s</li>" % html.escape(x) for x in items))
ru += '</div><script src="%s" defer></script>' % V("assets/forum-nav.js")
ru += ffoot()
write("/market/rules/", ru)
# the same rules as data, shown inside the sign-up forms
import json
with open(os.path.join(OUT, "market", "rules.json"), "w", encoding="utf-8") as _f:
    json.dump([{"title": t, "items": it} for t, it in RULES], _f, ensure_ascii=False)

# /chat/ is a separate project (built chat app), not linked from this site and not generated here.
# ---------- CONTACT ----------
k = head("צור קשר | כשר טק", "טופס פנייה, טלפון ומייל.", "/contact/")
k += f'''<section class="pagehead"><div class="wrap"><h1>צור קשר</h1><p>השאר פרטים ונחזור אליך. אפשר גם להתקשר: <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></p></div></section>
<section class="block"><div class="wrap">
<form class="contact" id="cf" novalidate>
  <label>שם<input name="name" autocomplete="name" required></label>
  <label>טלפון<input name="phone" type="tel" inputmode="tel" autocomplete="tel" dir="ltr"></label>
  <label>מייל<input name="email" type="email" autocomplete="email" dir="ltr"></label>
  <p class="formnote">מספיק אחד מהם. אם תשאיר מייל, נשלח אליך אישור שהפנייה התקבלה.</p>
  <label>במה מדובר<select name="subject">
    <option>הכשרת נגן</option><option>התקנת מחשב</option><option>תוכנה בהתאמה אישית</option><option>עיצוב</option>
    <option>בניית אתר</option><option>חנות / מוצרים</option><option value="פיתוח">בקשה / עבודה</option><option>אחר</option></select></label>
  <label>פרטים<textarea name="message" rows="5" required></textarea></label>
  <input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
  <button class="btn primary" type="submit">שליחה</button>
  <div id="formmsg" role="status" aria-live="polite"></div>
</form>
<p style="margin-top:22px;color:var(--ink-soft)">ישיר: <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div></section>
<script>
(function(){{
  var f=document.getElementById('cf'),m=document.getElementById('formmsg');
  try{{var pr=new URLSearchParams(location.search).get('product');if(pr){{pr=pr.slice(0,60);var o=document.createElement('option');o.value='הזמנה: '+pr;o.textContent='הזמנה: '+pr;f.subject.insertBefore(o,f.subject.firstChild);f.subject.selectedIndex=0;if(!f.message.value)f.message.value='אני מעוניין: '+pr+'. ';}}var dt=new URLSearchParams(location.search).get('details');if(dt)f.message.value=(f.message.value+'\\n'+dt.slice(0,1200)).trim()+'\\n';}}catch(e){{}}
  try{{var q=new URLSearchParams(location.search).get('subject');if(q){{for(var i=0;i<f.subject.options.length;i++){{if(f.subject.options[i].value===q||f.subject.options[i].text===q){{f.subject.selectedIndex=i}}}}}}}}catch(e){{}}
  f.addEventListener('submit',function(e){{
    e.preventDefault();
    if(!f.name.value.trim()||(!f.phone.value.trim()&&!f.email.value.trim())||!f.message.value.trim()){{m.textContent='נא למלא שם, טלפון או מייל, ופרטים.';return}}
    if(f.email.value.trim()&&!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(f.email.value.trim())){{m.textContent='כתובת המייל לא נראית תקינה.';return}}
    m.textContent='שולח...';
    fetch('/api/contact',{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify({{name:f.name.value,phone:f.phone.value,email:f.email.value,subject:f.subject.value,message:f.message.value,website:f.website.value}})}})
    .then(function(r){{if(!r.ok)throw 0;return r.json()}})
    .then(function(){{f.reset();m.textContent='תודה, קיבלנו. נחזור אליך בהקדם.'}})
    .catch(function(){{m.innerHTML='לא הצלחנו לשלוח. אפשר להתקשר או לשלוח מייל: <a href="mailto:{EMAIL}">{EMAIL}</a>'}});
  }});
}})();
</script>
'''
k += foot()
write("/contact/", k)

# ---------- ROMS ATLAS (developer area: Android ROM/firmware documentation) ----------
if ROMS_ENABLED:
    import json as _json

    ROM_ORDER = ["m36-plus", "f22-pro-a13", "f22-pro-unlocked-gtr", "qin-f21-pro-gtr",
                 "f21-pro-gapps", "f21-pro-aiv-kosher", "f21-pro-a13-aiv",
                 "f21-pro-los18", "f21-pro-los20", "tiq-m5-stock"]
    DEVICE_META = {
     "m36-plus": {"name": "M36 Plus", "blurb": "רום מקורי, סריקת עומק"},
     "f22-pro-a13": {"name": "Qin F22 Pro", "blurb": "רום מקורי, סריקת עומק"},
     "f21-pro-a13-aiv": {"name": "Qin F21 Pro", "blurb": "AOSP 13 בטא (AIV)"},
     "f21-pro-aiv-kosher": {"name": "Qin F21 Pro", "blurb": "A.I.V, גרסה כשרה"},
     "tiq-m5-stock": {"name": "Tiq M5", "blurb": "רום מקורי"},
     "f21-pro-los18": {"name": "Qin F21 Pro", "blurb": "LineageOS 18.1 (GTR)"},
     "f22-pro-unlocked-gtr": {"name": "Qin F22 Pro", "blurb": "unlocked GTR"},
     "f21-pro-los20": {"name": "Qin F21 Pro", "blurb": "LineageOS 20"},
     "f21-pro-gapps": {"name": "Qin F21 Pro", "blurb": "gapps super, stock+GApps"},
     "qin-f21-pro-gtr": {"name": "Qin F21 Pro", "blurb": "GTR, הרום הראשון שנותח"},
    }
    ROMS_REPO = "https://github.com/shmuel-sinay/ANDROID"

    # route -> (icon from ICONS, short description, no emoji, no em-dash)
    ROUTE_CARDS = [
     ("remove", "shield", "אילו רכיבים אפשר למחוק בבטחה, ואיך לנטרל תלות בקוד."),
     ("delete", "box", "לכל רכיב: האם מחיקה שלו מפילה את המערכת, ולמה."),
     ("deps", "code", "ניתוח קוד מלא: מה נבדק, ומי משתמש בתוצאה."),
     ("guards", "shield", "מקומות בקוד שזורקים שגיאה כשרכיב חסר."),
     ("apps", "phone", "כל אפליקציה: הרשאות, priv-app, sharedUserId."),
     ("init", "bolt", "אילו שירותים מפעילים זה את זה, ומה קריטי לאתחול."),
     ("native", "code", "גרף התלויות של קוד ה-C וה-C++ המהודר."),
     ("ui", "phone", "כל שורת הגדרות וכל אייקון בשורת הסטטוס, ואיך להסיר."),
     ("knobs", "pen", "כל מתג בכל אפליקציה: להוספה ולהסרה של תכונות."),
     ("overlays", "code", "דוגמאות עבודה אמיתיות של דריסת משאבים ברום."),
     ("coverage", "globe", "כל קובץ ברום עם טביעת אצבע: מה נותח ומה לא."),
    ]

    _VARMAP = [("var(--ac2)", "var(--gold)"), ("var(--ac)", "var(--green)"),
               ("var(--mut)", "var(--ink-soft)"), ("var(--fg)", "var(--ink)"),
               ("var(--bg2)", "var(--bg)"), ("var(--br)", "var(--line)"),
               ("var(--card2)", "var(--atlas-card2)"), ("var(--chip)", "var(--atlas-chip)"),
               ("var(--ok)", "var(--atlas-ok)"), ("var(--warn)", "var(--atlas-warn)"),
               ("var(--bad)", "var(--atlas-bad)"), ("var(--grad)", "var(--atlas-grad)")]
    _EXTERNAL_RE = re.compile(r'^(https?:)?//|^mailto:|^tel:|^#|^javascript:')


    def _resolve_href(route, href):
        if _EXTERNAL_RE.match(href):
            return None
        cur_dir = "" if route == "" else (route.rsplit("/", 1)[0] if "/" in route else route)
        h = href
        while h.startswith("../"):
            h = h[3:]
            cur_dir = ""
        combined = h if cur_dir == "" else cur_dir + "/" + h
        if combined.endswith("/index.html"):
            return combined[:-len("/index.html")]
        if combined == "index.html":
            return ""
        if combined.endswith(".html"):
            return combined[:-5]
        return combined


    def _clean_text(s):
        """No long em-dash anywhere in atlas text; plain Hebrew punctuation instead."""
        return s.replace(" — ", ", ").replace("—", ",")


    def _rewrite_body(body, slug, route):
        body = _clean_text(body)
        for a, b in _VARMAP:
            body = body.replace(a, b)
        body = body.replace("<h2>", '<h2 class="title">')

        def _sub(m):
            t = _resolve_href(route, m.group(1))
            if t is None:
                return m.group(0)
            return 'href="/roms/%s/%s"' % (slug, (t + "/") if t else "")
        return re.sub(r'href="([^"]+)"', _sub, body)


    def _rom_crumbs(slug, dname, route, routes):
        items = [("אטלס רומים", "/roms/")]
        if route == "":
            items.append((dname, None))
        else:
            items.append((dname, "/roms/%s/" % slug))
            parts, prefix = route.split("/"), ""
            for i, p in enumerate(parts):
                prefix = p if not prefix else prefix + "/" + p
                title = routes.get(prefix, {}).get("title", p)
                items.append((title, None if i == len(parts) - 1 else "/roms/%s/%s/" % (slug, prefix)))
        return '<nav class="crumbs">' + " / ".join(
            '<a href="%s">%s</a>' % (h, html.escape(t)) if h else html.escape(t)
            for t, h in items) + "</nav>"


    def _pagehead(h1, sub):
        return '<section class="pagehead"><div class="wrap"><h1>%s</h1><p>%s</p></div></section>' % (h1, sub)


    def _block(inner):
        return '<section class="block"><div class="wrap"><div class="atlas">%s</div></div></section>' % inner


    _roms = {}
    for _slug in ROM_ORDER:
        _p = os.path.join("roms-data", _slug + ".json")
        if os.path.exists(_p):
            with open(_p, encoding="utf-8") as _f:
                _roms[_slug] = _json.load(_f)
            for _r in _roms[_slug]["routes"].values():
                _r["title"] = _clean_text(_r["title"])

    # ---- hub: /roms/ ----
    _devcards = ""
    for _slug in ROM_ORDER:
        _m = _roms.get(_slug)
        if not _m:
            continue
        _meta = DEVICE_META[_slug]
        _d = _m["device"]
        _stat = "אנדרואיד %s, %s אפליקציות, %s בדיקות אתחול" % (
            html.escape(_d.get("android_version", "")), _d.get("apk_count", 0), _d.get("boot_guard_count", 0))
        _devcards += card("phone", "%s: %s" % (_meta["name"], _meta["blurb"]), _stat,
                          link="/roms/%s/" % _slug, price="", as_link=True)

    _hub = head("אטלס רומים לאנדרואיד: תיעוד למפתחים | כשר טק",
                "תיעוד טכני פתוח ל-10 רומים וקושחות לאנדרואיד: שרשרת אתחול ואימות, כל אפליקציה ותלות, "
                "מה אפשר להסיר בבטחה ומה יפיל את המכשיר ללולאת אתחול.",
                "/roms/", extra_css="roms/atlas.css")
    _hub += _pagehead("אטלס רומים לאנדרואיד",
                      "אזור למפתחים: תיעוד טכני פתוח של רומים וקושחות לאנדרואיד. "
                      "לא שירות או מוצר של כשר טק.")
    _hub += _block(
        '<p class="lead">לכל רום: מפת מחיצות ושרשרת אתחול, כל אפליקציה והרשאותיה, כל בדיקת "חובה" '
        'בקוד שעלולה להפיל אתחול, וגרף תלויות של ספריות, HAL ו-SELinux. לכל רכיב, האם ומה אפשר להסיר '
        'בבטחה. תיעוד תיאורטי מניתוח סטטי, לא נבדק על מכשיר. קוד המקור והכלים: '
        '<a href="%s">github.com/shmuel-sinay/ANDROID</a>.</p>'
        '<h2 class="title">המכשירים</h2><div class="grid c3">%s</div>' % (ROMS_REPO, _devcards))
    _hub += foot()
    write("/roms/", _hub)

    # ---- per device: /roms/<slug>/ and every sub-route ----
    _sitemap_extra = []
    for _slug, _m in _roms.items():
        _meta = DEVICE_META[_slug]
        _dname = _meta["name"]
        _d = _m["device"]
        _routes = _m["routes"]

        # -- device home: built fresh (not from the imported fragment), so no
        #    emoji and no giant stat boxes ever reach this site --
        _title = "%s, %s: תיעוד הרום | אטלס רומים | כשר טק" % (_dname, _meta["blurb"])
        _desc = "תיעוד מלא ל-%s (%s): אנדרואיד %s, %s אפליקציות, %s בדיקות אתחול. שרשרת אתחול, תלויות ומרשמי הסרה." % (
            _dname, _meta["blurb"], _d.get("android_version", ""), _d.get("apk_count", 0), _d.get("boot_guard_count", 0))
        _path = "/roms/%s/" % _slug
        _page = head(_title, _desc, _path, extra_css="roms/atlas.css")
        _page += _pagehead("%s: %s" % (_dname, _meta["blurb"]),
                           "תיעוד מלא של הרום: שרשרת אתחול, כל אפליקציה, ומה אפשר להסיר בבטחה.")
        _statline = ('<p class="statline">%s אפליקציות · %s שירותי init · %s בדיקות אתחול · %s מחיקות מסוכנות</p>'
                    % (_d.get("apk_count", 0), _d.get("init_service_count", "?"),
                       _d.get("boot_guard_count", 0), _d.get("bootloop_role_count", 0)))
        _cards = ""
        for _route, _icon, _desc_txt in ROUTE_CARDS:
            if _route not in _routes:
                continue
            _rtitle = _routes[_route]["title"]
            _cards += card(_icon, _rtitle, _desc_txt, link="/roms/%s/%s/" % (_slug, _route), price="", as_link=True)
        _page += _block(_rom_crumbs(_slug, _dname, "", _routes) + _statline + '<div class="grid c3">%s</div>' % _cards)
        _page += foot()
        write(_path, _page)
        _sitemap_extra.append(_path)

        # -- every other route: pagehead + wrap, reusing the generated body as-is --
        for _route, _frag in _routes.items():
            if _route == "":
                continue
            _content = _rewrite_body(_frag["body"], _slug, _route)
            _title = "%s, %s | אטלס רומים | כשר טק" % (_frag["title"], _dname)
            _desc = "%s. ניתוח טכני של %s (%s), חלק מאטלס הרומים של כשר טק." % (_frag["title"], _dname, _meta["blurb"])
            _path = "/roms/%s/%s/" % (_slug, _route)
            _page = head(_title, _desc, _path, extra_css="roms/atlas.css")
            _page += _pagehead(_frag["title"], "%s, %s" % (_dname, _meta["blurb"]))
            _page += _block(_rom_crumbs(_slug, _dname, _route, _routes) + _content)
            _page += foot()
            write(_path, _page)
            _sitemap_extra.append(_path)

    # ---------- ROMS sitemap entries ----------
    _sm_path = os.path.join(OUT, "sitemap.xml")
    with open(_sm_path, encoding="utf-8") as _f:
        _sm = _f.read()
    if "/roms/" not in _sm:
        _urls = "".join("<url><loc>https://kosher-tek.com%s</loc></url>\n" % p
                        for p in ["/roms/"] + sorted(_sitemap_extra))
        _sm = _sm.replace("</urlset>", _urls + "</urlset>")
        with open(_sm_path, "w", encoding="utf-8") as _f:
            _f.write(_sm)
    print("roms atlas: %d devices, %d pages" % (len(_roms), len(_sitemap_extra) + 1))
else:
    # atlas paused: drop its URLs from the sitemap (pages are not generated)
    _sm_path = os.path.join(OUT, "sitemap.xml")
    with open(_sm_path, encoding="utf-8") as _f:
        _sm = "".join(l for l in _f if "/roms/" not in l)
    with open(_sm_path, "w", encoding="utf-8") as _f:
        _f.write(_sm)
    print("roms atlas: paused (ROMS_ENABLED = False)")

# home written into site/index.html (the helper wrote it to site/index.html via "")
# the admin page is hand-written: refresh its asset versions too
_ap = os.path.join(OUT, "admin", "index.html")
if os.path.exists(_ap):
    with open(_ap, encoding="utf-8") as _f:
        _h = _f.read()
    for _name in ("assets/style.css", "assets/ask.js"):
        _h = re.sub(r'(["\'])/%s(\?v=[0-9a-f]+)?\1' % re.escape(_name), lambda m: m.group(1) + V(_name) + m.group(1), _h)
    with open(_ap, "w", encoding="utf-8") as _f:
        _f.write(_h)
print("pages generated")
