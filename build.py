#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
מחולל אתר סטטי - דוד הנדימן, פתרונות לבית.

קורא את התוכן מ-data/content.json ומייצר עמודי HTML סטטיים לתיקיית public/.
הרצה:  python3 build.py
האתר באוויר. עריכת תוכן: Pages CMS (data/content.json) ואז הרצת build.py.
"""

import html
import json
from urllib.parse import quote
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.join(ROOT, "public")
DATA = os.path.join(ROOT, "data", "content.json")

with open(DATA, encoding="utf-8") as f:
    CONTENT = json.load(f)

SITE = CONTENT["site"]
SERVICES = CONTENT["services"]
BASE_URL = SITE["url"].rstrip("/")
PHONE_DISPLAY = SITE["phoneDisplay"]
PHONE_TEL = "+972" + SITE["phoneTel"][1:]
WHATSAPP = SITE["whatsapp"]
GOOGLE_PROFILE = SITE["googleProfile"]
LEGAL_DATE = "20.12.2026"


def esc(text):
    return html.escape(str(text), quote=True)


# ---------------------------------------------------------------- אייקונים
ICONS = {
    "wrench": '<path d="M14.7 6.3a4.6 4.6 0 0 0-6.1 6.1L3 18l3 3 5.6-5.6a4.6 4.6 0 0 0 6.1-6.1L14 13l-3-3 3.7-3.7z"/>',
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.13.96.36 1.9.7 2.8a2 2 0 0 1-.45 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.25a2 2 0 0 1 2.1-.45c.9.34 1.84.57 2.8.7A2 2 0 0 1 22 16.9z"/>',
    "chat": '<path d="M21 11.5a8.5 8.5 0 0 1-12.4 7.5L3 21l2-5.6A8.5 8.5 0 1 1 21 11.5z"/><path d="M8.5 10.5h.01M12 10.5h.01M15.5 10.5h.01"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "pin": '<path d="M12 21s-7-5.6-7-11a7 7 0 1 1 14 0c0 5.4-7 11-7 11z"/><circle cx="12" cy="10" r="3"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "shield": '<path d="M12 22s8-3.6 8-10V5l-8-3-8 3v7c0 6.4 8 10 8 10z"/><path d="m9 11.5 2 2 4-4.5"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "tag": '<path d="M12 2H2v10l9.3 9.3a2 2 0 0 0 2.8 0l7.2-7.2a2 2 0 0 0 0-2.8L12 2z"/><circle cx="7" cy="7" r="1.6"/>',
    "sparkles": '<path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9L12 3z"/><path d="M19 15l.9 2.1L22 18l-2.1.9L19 21l-.9-2.1L16 18l2.1-.9L19 15z"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-3.5 4.5-5 8-5s6.5 1.5 8 5"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "x": '<path d="M18 6 6 18M6 6l12 12"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    "moon": '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>',
    "arrow": '<path d="M19 12H5M11 6l-6 6 6 6"/>',
    "shelf": '<path d="M3 8h18M3 16h18"/><path d="M6 8V5h4v3M13 16v-3h5v3M7 21v-5M17 21v-5"/>',
    "washer": '<rect x="4" y="2.5" width="16" height="19" rx="2"/><circle cx="12" cy="13" r="4.5"/><path d="M7 6h.01M10.5 6h.01"/>',
    "roller": '<rect x="3" y="3" width="14" height="6" rx="1.5"/><path d="M17 6h3v5h-8v3"/><rect x="10.5" y="14" width="3" height="7" rx="1"/>',
    "layers": '<path d="m12 3 9 5-9 5-9-5 9-5z"/><path d="m3 13 9 5 9-5"/>',
    "home": '<path d="m3 11 9-8 9 8"/><path d="M5 9.5V21h14V9.5"/><path d="M9.5 21v-6h5v6"/>',
    "star": '<path d="m12 3 2.7 5.6 6.1.8-4.4 4.3 1 6.1-5.4-2.9-5.4 2.9 1-6.1L3.2 9.4l6.1-.8L12 3z"/>',
    "a11y": '<circle cx="12" cy="4.5" r="2"/><path d="M4 9.5c2.7.8 5.3 1.2 8 1.2s5.3-.4 8-1.2"/><path d="M12 11v4l-2.5 6M12 15l2.5 6"/>',
    "swap": '<path d="M8 7l-4 5 4 5M16 7l4 5-4 5"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
    "camera": '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
}


def icon(name, cls=""):
    filled = ' fill="currentColor" stroke="none"' if name == "star" else ""
    return (
        f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" '
        f'aria-hidden="true" focusable="false"{filled}>{ICONS[name]}</svg>'
    )


# ---------------------------------------------------------------- תמונות
IMAGES = {
    "shed-before": ("/images/shed-before-640.webp", "/images/shed-before-1000.webp", 1000, 750),
    "shed-during": ("/images/shed-during-640.webp", "/images/shed-during-1000.webp", 1000, 750),
    "shed-after": ("/images/shed-after-640.webp", "/images/shed-after-1000.webp", 1000, 750),
    "wall-before": ("/images/wall-before-640.webp", "/images/wall-before-720.webp", 720, 1600),
    "wall-after": ("/images/wall-after-640.webp", "/images/wall-after-720.webp", 720, 1600),
    "water-heater-before": ("/images/water-heater-before-478.webp", None, 478, 850),
    "water-heater-after": ("/images/water-heater-after-478.webp", None, 478, 850),
    "cover-appliances": ("/images/cover-appliances-768.webp", "/images/cover-appliances-1200.webp", 1200, 800),
    "elevator-before": ("/images/elevator-before-480.webp", "/images/elevator-before-900.webp", 900, 1199),
    "elevator-after": ("/images/elevator-after-480.webp", "/images/elevator-after-900.webp", 900, 1199),
    "cover-carpentry": ("/images/cover-carpentry-640.webp", "/images/cover-carpentry-1200.webp", 1200, 571),
    "cover-repairs": ("/images/cover-repairs-640.webp", "/images/cover-repairs-1200.webp", 1200, 571),
}


def img_tag(key, alt, sizes="(max-width: 700px) 100vw, 640px", eager=False, cls=""):
    small, large, w, h = IMAGES[key]
    if large:
        small_w = small.rsplit("-", 1)[1].split(".")[0]
        srcset = f' srcset="{small} {small_w}w, {large} {w}w" sizes="{sizes}"'
    else:
        srcset = ""
    loading = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    return (
        f'<img class="{cls}" src="{small}"{srcset} alt="{esc(alt)}" '
        f'width="{w}" height="{h}" {loading} decoding="async">'
    )


# ---------------------------------------------------------------- מבנה עמוד
NAV = [
    ("index.html", "דף הבית"),
    ("repairs.html", "שירותים"),
    ("gallery.html", "עבודות"),
    ("index.html#faq", "שאלות נפוצות"),
    ("index.html#quote", "הצעת מחיר"),
]


def head(title, description, path, extra_schema=None):
    url = BASE_URL + ("/" if path == "index.html" else "/" + path)
    schema = {
        "@context": "https://schema.org",
        "@type": "HomeAndConstructionBusiness",
        "name": SITE["brand"],
        "slogan": SITE["slogan"],
        "url": BASE_URL + "/",
        "telephone": PHONE_TEL,
        "image": BASE_URL + "/images/og-cover.jpg",
        "logo": BASE_URL + "/images/logo-david-360.webp",
        "openingHoursSpecification": [
            {
                "@type": "OpeningHoursSpecification",
                "dayOfWeek": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"],
                "opens": "09:00",
                "closes": "16:00",
            }
        ],
        "areaServed": {"@type": "AdministrativeArea", "name": SITE["area"]},
        "sameAs": [GOOGLE_PROFILE],
        "makesOffer": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["title"]}}
            for s in SERVICES
        ],
    }
    schemas = [schema] + (extra_schema or [])
    schema_html = "\n".join(
        '<script type="application/ld+json">'
        + json.dumps(s, ensure_ascii=False)
        + "</script>"
        for s in schemas
    )
    return f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="he_IL">
<meta property="og:site_name" content="{esc(SITE['brand'])}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE_URL}/images/og-cover.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description)}">
<meta name="twitter:image" content="{BASE_URL}/images/og-cover.jpg">
<meta name="theme-color" content="#0c1e35">
<link rel="icon" href="/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Heebo:wght@400;600;700;800&family=Frank+Ruhl+Libre:wght@500;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">
<script>
(function(){{try{{var t=localStorage.getItem('david-theme');
if(t==='dark'||t==='light'){{document.documentElement.setAttribute('data-theme',t);}}
else if(window.matchMedia('(prefers-color-scheme: dark)').matches){{document.documentElement.setAttribute('data-theme','dark');}}}}catch(e){{}}}})();
</script>
{schema_html}
</head>
<body>
<a class="skip-link" href="#main">דלגו לתוכן העיקרי</a>
"""


def header(current):
    nav_items = ""
    for href, label in NAV:
        current_attr = ' aria-current="page"' if href == current else ""
        nav_items += f'<li><a href="/{href}"{current_attr}>{label}</a></li>'
    drawer_items = ""
    for href, label in NAV:
        current_attr = ' aria-current="page"' if href == current else ""
        drawer_items += f'<li><a href="/{href}"{current_attr}>{label}</a></li>'
    for s in SERVICES:
        current_attr = ' aria-current="page"' if s["id"] + ".html" == current else ""
        drawer_items += (
            f'<li><a href="/{s["id"]}.html"{current_attr}>{esc(s["title"])}</a></li>'
        )
    return f"""
<header class="site-header">
  <div class="wrap header-in">
    <a class="brand" href="/index.html" aria-label="{esc(SITE['brand'])} - דף הבית">
      <img src="/images/logo-david-180.webp" srcset="/images/logo-david-180.webp 180w, /images/logo-david-360.webp 360w" sizes="104px" alt="דוד - פתרונות לבית" width="69" height="56">
      <span class="brand-text"><strong>דוד הנדימן</strong><span>פתרונות לבית · {esc(SITE['areaShort'])}</span></span>
    </a>
    <nav class="main-nav" aria-label="ניווט ראשי"><ul>{nav_items}</ul></nav>
    <div class="header-actions">
      <button class="icon-btn" type="button" data-theme-toggle aria-pressed="false" aria-label="מעבר למצב כהה">
        {icon('moon', 'icon-moon')}{icon('sun', 'icon-sun')}
      </button>
      <button class="icon-btn" type="button" data-a11y-open aria-expanded="false" aria-controls="a11y-panel" aria-label="כלי נגישות">
        {icon('a11y')}
      </button>
      <a class="btn btn-call btn-sm header-call" href="tel:{PHONE_TEL}">{icon('phone')}<span class="phone-num" dir="ltr">{PHONE_DISPLAY}</span></a>
      <button class="icon-btn menu-btn" type="button" data-menu-open aria-expanded="false" aria-controls="drawer" aria-label="פתיחת תפריט">
        {icon('menu')}
      </button>
    </div>
  </div>
</header>
<div class="drawer-backdrop" aria-hidden="true"></div>
<div class="drawer" id="drawer" hidden role="dialog" aria-modal="true" aria-label="תפריט ניווט">
  <div class="drawer-head">
    <a class="brand" href="/index.html"><img src="/images/logo-david-180.webp" srcset="/images/logo-david-180.webp 180w, /images/logo-david-360.webp 360w" sizes="104px" alt="דוד - פתרונות לבית" width="69" height="56">
      <span class="brand-text"><strong>דוד הנדימן</strong><span>פתרונות לבית</span></span></a>
    <button class="icon-btn" type="button" data-menu-close aria-label="סגירת תפריט">{icon('x')}</button>
  </div>
  <nav aria-label="תפריט"><ul>{drawer_items}</ul></nav>
  <div class="drawer-cta">
    <a class="btn btn-call" href="tel:{PHONE_TEL}">{icon('phone')}חייגו <span class="phone-num" dir="ltr">{PHONE_DISPLAY}</span></a>
    <a class="btn btn-wa" href="{WHATSAPP}" target="_blank" rel="noopener">{icon('chat')}הודעת וואטסאפ</a>
  </div>
  <p class="drawer-meta">{icon('clock')} {esc(SITE['hoursDisplay'])} · {esc(SITE['hoursNote'])}<br>{esc(SITE['area'])}</p>
</div>
<div class="a11y-panel" id="a11y-panel" hidden role="dialog" aria-modal="false" aria-labelledby="a11y-title">
  <button class="icon-btn a11y-close" type="button" data-a11y-close aria-label="סגירת כלי הנגישות">{icon('x')}</button>
  <h2 id="a11y-title">כלי נגישות</h2>
  <div class="a11y-row"><span>גודל טקסט</span>
    <span class="controls">
      <button type="button" data-font-dec aria-label="הקטנת טקסט">א−</button>
      <button type="button" data-font-reset aria-label="איפוס גודל טקסט">א</button>
      <button type="button" data-font-inc aria-label="הגדלת טקסט">א+</button>
    </span></div>
  <div class="a11y-row"><span>ניגודיות גבוהה</span>
    <span class="controls"><button type="button" data-a11y-toggle="data-contrast" data-a11y-value="high" aria-pressed="false">הפעלה</button></span></div>
  <div class="a11y-row"><span>הדגשת קישורים</span>
    <span class="controls"><button type="button" data-a11y-toggle="data-underline" data-a11y-value="on" aria-pressed="false">הפעלה</button></span></div>
  <div class="a11y-row"><span>הפחתת תנועה</span>
    <span class="controls"><button type="button" data-a11y-toggle="data-motion" data-a11y-value="reduced" aria-pressed="false">הפעלה</button></span></div>
  <p class="form-note">ההעדפות נשמרות במכשיר שלכם בלבד. <a href="/accessibility.html">הצהרת הנגישות</a></p>
</div>
"""


def footer():
    service_links = "".join(
        f'<li><a href="/{s["id"]}.html">{esc(s["title"])}</a></li>' for s in SERVICES
    )
    return f"""
<footer class="site-footer">
  <div class="wrap footer-in">
    <div>
      <div class="footer-brand">
        <img src="/images/logo-david-180.webp" srcset="/images/logo-david-180.webp 180w, /images/logo-david-360.webp 360w" sizes="104px" alt="דוד - פתרונות לבית" width="104" height="84">
        <span><strong>דוד הנדימן</strong><span>פתרונות לבית · {esc(SITE['slogan'])}</span></span>
      </div>
      <p>תיקונים, התקנות, הרכבת רהיטים, צבע, גבס וגמר - אדם אחד למגוון עבודות הבית, בהגעה בתיאום מראש.</p>
      <p><a href="{GOOGLE_PROFILE}" target="_blank" rel="noopener">הפרופיל העסקי בגוגל מפות</a></p>
    </div>
    <nav aria-label="שירותים">
      <h3>השירותים</h3>
      <ul>{service_links}<li><a href="/gallery.html">עבודות שבוצעו</a></li></ul>
    </nav>
    <div>
      <h3>יצירת קשר</h3>
      <ul>
        <li>טלפון ווואטסאפ: <a href="tel:{PHONE_TEL}"><span class="phone-num" dir="ltr">{PHONE_DISPLAY}</span></a></li>
        <li>שעות פעילות: {esc(SITE['hoursDisplay'])}</li>
        <li>{esc(SITE['hoursNote'])}</li>
        <li>אזור שירות: {esc(SITE['area'])}</li>
      </ul>
    </div>
  </div>
  <div class="wrap footer-bottom">
    <span>© <span data-year>2026</span> {esc(SITE['brand'])}. כל הזכויות שמורות.</span>
    <span>
      <a href="/privacy.html">מדיניות פרטיות</a> ·
      <a href="/terms.html">תנאי שימוש</a> ·
      <a href="/accessibility.html">הצהרת נגישות</a>
    </span>
  </div>
</footer>
<div class="mobile-bar" role="region" aria-label="יצירת קשר מהירה">
  <a class="btn btn-call" href="tel:{PHONE_TEL}">{icon('phone')}חייגו עכשיו</a>
  <a class="btn btn-wa" href="{WHATSAPP}" target="_blank" rel="noopener">{icon('chat')}וואטסאפ</a>
</div>
<script src="/app.js" defer></script>
</body>
</html>
"""


# ---------------------------------------------------------------- רכיבים
def cta_buttons(light=False):
    ghost = "btn-light" if light else "btn-ghost"
    return f"""
    <div class="hero-cta">
      <a class="btn btn-call" href="tel:{PHONE_TEL}">{icon('phone')}חייגו <span class="phone-num" dir="ltr">{PHONE_DISPLAY}</span></a>
      <a class="btn btn-wa" href="{WHATSAPP}" target="_blank" rel="noopener">{icon('chat')}שלחו וואטסאפ</a>
      <a class="btn {ghost}" href="#quote">הצעת מחיר מהירה</a>
    </div>"""


def service_card(s):
    if s.get("image"):
        media = (
            f'<div class="card-media">{img_tag(s["image"], s["imageAlt"], sizes="(max-width:700px) 100vw, 400px")}'
            f'<span class="media-tag">{esc(s["imageCaption"])}</span></div>'
        )
    else:
        media = f'<div class="card-media icon-media" aria-hidden="true">{icon(s["icon"])}</div>'
    return f"""
    <article class="service-card reveal">
      {media}
      <div class="card-body">
        <h3><a href="/{s['id']}.html">{esc(s['title'])}</a></h3>
        <p>{esc(s['short'])}</p>
        <a class="card-link" href="/{s['id']}.html" aria-label="פרטים על {esc(s['title'])}">לפרטים והצעת מחיר {icon('arrow')}</a>
      </div>
    </article>"""


def faq_block(items, heading="שאלות נפוצות"):
    details = "".join(
        f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in ((i["question"], i["answer"]) for i in items)
    )
    return f"""
    <div class="section-head reveal"><span class="eyebrow">לפני שמתקשרים</span><h2>{heading}</h2></div>
    <div class="faq reveal">{details}</div>"""


def ba_slider(before_key, after_key, before_alt, after_alt, label, portrait=False):
    cls = "ba ba-portrait reveal" if portrait else "ba reveal"
    return f"""
    <div class="{cls}" role="group" aria-label="{esc(label)}">
      {img_tag(before_key, before_alt, sizes="(max-width:900px) 100vw, 640px")}
      {img_tag(after_key, after_alt, sizes="(max-width:900px) 100vw, 640px", cls="ba-after")}
      <span class="ba-tag ba-tag-before">לפני</span>
      <span class="ba-tag ba-tag-after">אחרי</span>
      <span class="ba-line" aria-hidden="true"></span>
      <span class="ba-handle" aria-hidden="true">{icon('swap')}</span>
      <input type="range" min="0" max="100" value="50" step="1"
             aria-label="מחוון השוואה לפני ואחרי - גררו או השתמשו בחצים">
    </div>"""


def quote_section(selected=None):
    options = '<option value="">בחרו שירות…</option>'
    for s in SERVICES:
        sel = " selected" if selected == s["title"] else ""
        options += f'<option value="{esc(s["title"])}"{sel}>{esc(s["title"])}</option>'
    options += '<option value="אחר / כמה עבודות יחד">אחר / כמה עבודות יחד</option>'
    return f"""
<section class="section quote" id="quote" aria-labelledby="quote-title">
  <div class="wrap quote-grid">
    <div class="reveal">
      <span class="eyebrow">הצעת מחיר</span>
      <h2 id="quote-title">ספרו מה צריך לעשות בבית</h2>
      <p class="lead">מלאו פרטים קצרים והפנייה תיפתח כהודעת וואטסאפ מוכנה לשליחה. אפשר לצרף תמונות של העבודה בשיחה עצמה - זה עוזר מאוד להצעה מדויקת.</p>
      <div class="contact-card">
        <h3>מעדיפים לדבר?</h3>
        <ul>
          <li>{icon('phone')}<span>טלפון ווואטסאפ<br><a href="tel:{PHONE_TEL}"><span class="phone-num" dir="ltr">{PHONE_DISPLAY}</span></a></span></li>
          <li>{icon('clock')}<span>שעות פעילות<br>{esc(SITE['hoursDisplay'])} · {esc(SITE['hoursNote'])}</span></li>
          <li>{icon('pin')}<span>אזור שירות<br>{esc(SITE['area'])}</span></li>
        </ul>
        <a class="btn btn-call" href="tel:{PHONE_TEL}">{icon('phone')}חייגו עכשיו</a>
        <a class="btn btn-wa" href="{WHATSAPP}" target="_blank" rel="noopener">{icon('chat')}הודעת וואטסאפ ישירה</a>
      </div>
    </div>
    <form class="quote-form reveal" id="quote-form" novalidate aria-describedby="form-privacy-note">
      <div class="form-errors" id="form-errors" role="alert" hidden></div>
      <div class="form-grid">
        <div class="field">
          <label for="f-name">שם <span class="req" aria-hidden="true">*</span></label>
          <input id="f-name" name="name" type="text" autocomplete="name" required aria-describedby="f-name-error">
          <span class="error" id="f-name-error"></span>
        </div>
        <div class="field">
          <label for="f-city">עיר / אזור <span class="req" aria-hidden="true">*</span></label>
          <input id="f-city" name="city" type="text" autocomplete="address-level2" required aria-describedby="f-city-hint f-city-error">
          <span class="hint" id="f-city-hint">לא צריך כתובת מדויקת בשלב הזה.</span>
          <span class="error" id="f-city-error"></span>
        </div>
        <div class="field">
          <label for="f-service">סוג השירות <span class="req" aria-hidden="true">*</span></label>
          <select id="f-service" name="service" required aria-describedby="f-service-error">{options}</select>
          <span class="error" id="f-service-error"></span>
        </div>
        <div class="field">
          <label for="f-time">זמן מועדף</label>
          <select id="f-time" name="preferred-time">
            <option value="">גמיש / נתאם בשיחה</option>
            <option value="בוקר (09:00-12:00)">בוקר (09:00-12:00)</option>
            <option value="צהריים (12:00-16:00)">צהריים (12:00-16:00)</option>
          </select>
        </div>
        <div class="field full">
          <label for="f-desc">תיאור העבודה <span class="req" aria-hidden="true">*</span></label>
          <textarea id="f-desc" name="description" required aria-describedby="f-desc-hint f-desc-error"
            placeholder="לדוגמה: לתלות טלוויזיה 55 אינץ׳ בסלון, לתקן דלת ארון ולהחליף ברז במטבח"></textarea>
          <span class="hint" id="f-desc-hint">אפשר לרכז כמה עבודות ברשימה אחת.</span>
          <span class="error" id="f-desc-error"></span>
        </div>
        <div class="field full">
          <label for="f-phone">טלפון לחזרה (לא חובה)</label>
          <input id="f-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" dir="ltr"
                 aria-describedby="f-phone-error" placeholder="05X-XXXXXXX">
          <span class="error" id="f-phone-error"></span>
        </div>
      </div>
      <div class="consent">
        <input id="f-consent" name="consent" type="checkbox" required aria-describedby="f-consent-error">
        <label for="f-consent">אני מאשר/ת שהפרטים יועברו בוואטסאפ לצורך מענה לפנייה, בהתאם ל<a href="/privacy.html">מדיניות הפרטיות</a>. <span class="req" aria-hidden="true">*</span></label>
      </div>
      <span class="error" id="f-consent-error"></span>
      <button class="btn btn-wa" type="submit">{icon('chat')}שליחה בוואטסאפ</button>
      <p class="form-note" id="form-privacy-note">הטופס אינו שומר פרטים באתר: בלחיצה על שליחה נפתחת הודעת וואטסאפ עם הפרטים שמילאתם, ואתם שולחים אותה בעצמכם. הפנייה אינה הזמנה מחייבת - עבודה נקבעת רק לאחר תיאום ואישור ההיקף והמחיר.</p>
    </form>
  </div>
</section>"""


def review_cta():
    stars = "".join(icon("star") for _ in range(5))
    return f"""
    <div class="review-cta reveal">
      <div>
        <div class="stars" aria-hidden="true">{stars}</div>
        <h2>עבדתם עם דוד? ספרו על זה בגוגל</h2>
        <p>הפרופיל העסקי בגוגל מפות חדש ועדיין אין בו ביקורות. אם קיבלתם שירות, ביקורת כנה שלכם תעזור ללקוחות הבאים להחליט - ותעזור לדוד להמשיך להשתפר.</p>
      </div>
      <div>
        <a class="btn btn-light" href="{GOOGLE_PROFILE}" target="_blank" rel="noopener">{icon('star')}לפרופיל בגוגל מפות</a>
      </div>
    </div>"""


# ---------------------------------------------------------------- דף הבית
def home_page():
    cards = "".join(service_card(s) for s in SERVICES)
    why_icons = ["user", "tag", "sparkles", "calendar"]
    why = "".join(
        f'<article class="why-card reveal"><span class="why-icon">{icon(why_icons[i % 4])}</span>'
        f"<div><h3>{esc(t)}</h3><p>{esc(d)}</p></div></article>"
        for i, (t, d) in enumerate((x["title"], x["text"]) for x in CONTENT["why"])
    )
    steps = "".join(
        f"<li class=\"reveal\"><h3>{esc(t)}</h3><p>{esc(d)}</p></li>"
        for t, d in ((x["title"], x["text"]) for x in CONTENT["steps"])
    )
    search_items = "".join(
        f'<li data-keywords="{esc(s["keywords"])}"><a id="search-{s["id"]}" href="/{s["id"]}.html" role="option">'
        f'{icon(s["icon"])}<span>{esc(s["title"])}<small>{esc(s["short"])}</small></span></a></li>'
        for s in SERVICES
    )
    faq_schema = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in ((x["question"], x["answer"]) for x in CONTENT["faq"])
        ],
    }
    title = f"{SITE['brand']} | הנדימן ב{SITE['areaShort']} - {SITE['slogan']}"
    desc = ("תיקונים, התקנות, הרכבת רהיטים, צביעה ושפכטל, בנייה קלה, חיפויים "
            f"ותיקון מוצרי חשמל ביתיים. {SITE['area']}. "
            f"שעות פעילות {SITE['hoursDisplay']}. טלפון {PHONE_DISPLAY}.")
    return (
        head(title, desc, "index.html", [faq_schema])
        + header("index.html")
        + f"""
<main id="main">
  <section class="hero" aria-labelledby="hero-title">
    <div class="wrap hero-in">
      <div>
        <span class="pill"><span class="dot" aria-hidden="true"></span>הנדימן · תיקונים · התקנות · שיפוצים קלים</span>
        <h1 id="hero-title">{esc(SITE['heroTitleA'])}<br><span class="accent">{esc(SITE['heroTitleB'])}</span></h1>
        <p class="slogan">{esc(SITE['slogan'])}</p>
        <p class="hero-text">{esc(SITE['heroText'])}</p>
        {cta_buttons(light=True)}
        <ul class="hero-facts">
          <li>{icon('pin')}{esc(SITE['area'])}</li>
          <li>{icon('clock')}{esc(SITE['hoursDisplay'])} · {esc(SITE['hoursNote'])}</li>
          <li>{icon('shield')}היקף ומחיר מסוכמים לפני שמתחילים</li>
        </ul>
      </div>
      <div class="hero-media">
        <figure>
          {img_tag('shed-after', 'מחסן פאנל מוגמר בחצר, עם דלת כפולה וחלון - עבודה שבוצעה', sizes='(max-width:900px) 100vw, 560px', eager=True)}
          <figcaption>{icon('camera')}מחסן פאנל - עבודה שבוצעה בפועל</figcaption>
        </figure>
      </div>
    </div>
  </section>

  <section class="search-band" aria-labelledby="search-title">
    <div class="wrap search-in">
      <div class="search-box">
        <label id="search-title" for="service-search">מה צריך לעשות בבית?</label>
        <div class="search-field">
          {icon('search')}
          <input id="service-search" type="search" autocomplete="off"
                 placeholder="חפשו שירות: הרכבת ארון, צבע, גבס, מכונת כביסה…"
                 role="combobox" aria-expanded="false" aria-controls="search-results" aria-autocomplete="list">
        </div>
        <ul class="search-results" id="search-results" role="listbox" aria-label="שירותים מתאימים" hidden>
          {search_items}
          <li class="no-result" hidden>לא נמצא שירות מתאים לחיפוש. אפשר להתקשר ל-<span class="phone-num" dir="ltr">{PHONE_DISPLAY}</span> ולברר.</li>
        </ul>
        <p class="search-hint" id="search-status" role="status" aria-live="polite"></p>
      </div>
    </div>
  </section>

  <section class="section" id="services" aria-labelledby="services-title">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">השירותים</span>
        <h2 id="services-title">אדם אחד למגוון עבודות הבית</h2>
        <p>מתיקון קטן ועד בנייה קלה וגמר. בחרו שירות כדי לראות מה כלול, או רכזו רשימה אחת של כמה עבודות לביקור אחד.</p>
      </div>
      <div class="services-grid">{cards}</div>
    </div>
  </section>

  <section class="section" style="padding-top:0" aria-labelledby="work-title">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">עבודות שבוצעו</span>
        <h2 id="work-title">לפני ואחרי, בלי פילטרים</h2>
        <p>תמונות וסרטונים מעבודות אמיתיות. גררו את המחוון כדי להשוות בין לפני לאחרי.</p>
      </div>
      <div class="work-grid">
        <div>
          {ba_slider('shed-before', 'shed-after',
                     'חצר לפני בניית מחסן פאנל',
                     'מחסן פאנל מוגמר בחצר לאחר הבנייה',
                     'השוואת לפני ואחרי: בניית מחסן פאנל')}
          <p class="ba-caption">בניית מחסן פאנל בחצר - מהשטח הריק ועד מבנה מוגמר עם דלת וחלון.</p>
        </div>
        <div>
          <div class="pair-grid">
            <figure>{img_tag('wall-before', 'קיר עם סדק ליד דלת, לפני תיקון וצביעה', sizes='(max-width:700px) 50vw, 300px')}
              <figcaption>לפני - סדק בקיר ליד הדלת</figcaption></figure>
            <figure>{img_tag('wall-after', 'אותו קיר לאחר תיקון הסדק וצביעה', sizes='(max-width:700px) 50vw, 300px')}
              <figcaption>אחרי - תיקון וצבע</figcaption></figure>
          </div>
          <p style="margin-top:1.2rem"><a class="card-link" href="/gallery.html">לכל העבודות והסרטונים {icon('arrow')}</a></p>
        </div>
      </div>
    </div>
  </section>

  <section class="section" style="padding-top:0" aria-labelledby="why-title">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">למה דוד</span>
        <h2 id="why-title">עבודה מסודרת, בלי הפתעות בדרך</h2>
      </div>
      <div class="why-grid">{why}</div>
    </div>
  </section>

  <section class="section" style="padding-top:0" aria-labelledby="steps-title">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">איך זה עובד</span>
        <h2 id="steps-title">מארבעה צעדים לבית מסודר</h2>
      </div>
      <ol class="steps">{steps}</ol>
    </div>
  </section>

  <section class="section" style="padding-top:0" aria-label="ביקורות בגוגל">
    <div class="wrap">{review_cta()}</div>
  </section>

  <section class="section" style="padding-top:0" id="faq" aria-label="שאלות נפוצות">
    <div class="wrap">{faq_block(CONTENT['faq'])}</div>
  </section>

  {quote_section()}
</main>
"""
        + footer()
    )


# ---------------------------------------------------------------- עמוד שירות
SERVICE_META = {
    "repairs": "תליית מדפים וטלוויזיות, התקנות, תיקוני דלתות, אביזרי אמבטיה ומטבח ובדיקת תקלות קטנות לפי רשימה, בביקור אחד בתיאום מראש.",
    "carpentry": "הרכבת ארונות, מיטות, שולחנות ומדפים, כוונון דלתות וחזיתות ותיקוני נגרות וגמר, עם חיבור בטוח לקיר כשצריך.",
    "appliances": "בירור תקלות במכונות כביסה, מקררים, תנורי אפייה ומוצרי חשמל ביתיים נוספים, בבית הלקוח ובהתאם להתאמה.",
    "painting": "תיקוני סדקים וחורים, שפכטל והחלקת קירות ותקרות וצביעת חדר, דירה או קיר בודד, עם הגנה על רהיטים וניקיון בסוף.",
    "drywall": "מחיצות גבס, מבני פאנל ומחסנים, תקרות גבס, גומחות וארונות בנויים - שינוי הבית בלי לשבור קירות.",
    "cladding": "חיפויי אבן ופולימר לקירות פנים וחוץ, חיפויים דקורטיביים, תיקוני חיפויים קיימים ועבודות גמר מדויקות.",
}



SERVICE_GALLERY = {
    "repairs": [
        ("wall-before", "קיר ליד דלת לפני תיקון סדק", "לפני - סדק בקיר"),
        ("wall-after", "קיר ליד דלת לאחר תיקון וצביעה", "אחרי - תיקון וצבע"),
        ("shed-after", "מחסן פאנל מוגמר בחצר", "התקנה ובנייה קלה בחצר"),
    ],
    "appliances": [
        ("cover-appliances", "מכונת כביסה, תנור ומקרר במטבח עם ארגז כלים", "מכונות כביסה, מקררים ותנורים - תמונת המחשה"),
    ],
    "painting": [
        ("wall-before", "קיר עם סדק לפני תיקון וצביעה", "לפני - סדק בקיר"),
        ("wall-after", "קיר לאחר תיקון סדק וצביעה", "אחרי - קיר מתוקן וצבוע"),
    ],
    "drywall": [
        ("shed-before", "חצר לפני בניית מחסן פאנל", "לפני - השטח לפני הבנייה"),
        ("shed-during", "מבנה פאנל במהלך בנייה", "במהלך - שלד הפאנלים"),
        ("shed-after", "מחסן פאנל מוגמר עם דלת כפולה", "אחרי - מחסן מוגמר"),
    ],
    "cladding": [
        ("elevator-before", "פנים מעלית עם חיפוי עץ חום, לפני החיפוי החדש", "לפני - חיפוי עץ ישן במעלית"),
        ("elevator-after", "פנים מעלית לאחר חיפוי דמוי שיש אפור עם פסי זהב ומראה", "אחרי - חיפוי דמוי שיש במעלית"),
    ],
}


def service_gallery(s):
    items = SERVICE_GALLERY.get(s["id"], [])
    if not items and s["id"] != "repairs":
        return ""
    figs = "".join(
        '<figure class="cat-gallery-item">'
        + img_tag(k, alt, sizes="(max-width:700px) 72vw, 360px")
        + "<figcaption>" + esc(cap) + "</figcaption></figure>"
        for k, alt, cap in items
    )
    if s["id"] == "repairs":
        figs += (
            '<figure class="cat-gallery-item cat-gallery-video">'
            '<video controls preload="none" poster="/images/water-heater-before-478.webp" '
            'width="478" height="850" aria-label="סרטון עבודה לפני החלפה">'
            '<source src="/videos/water-heater-before.mp4" type="video/mp4"></video>'
            "<figcaption>סרטון עבודה - לפני</figcaption></figure>"
            '<figure class="cat-gallery-item cat-gallery-video">'
            '<video controls preload="none" poster="/images/water-heater-after-478.webp" '
            'width="478" height="850" aria-label="סרטון עבודה לאחר החלפה">'
            '<source src="/videos/water-heater-after.mp4" type="video/mp4"></video>'
            "<figcaption>סרטון עבודה - אחרי</figcaption></figure>"
        )
    wide = " cat-gallery-wide" if len(items) == 1 else ""
    slider = ""
    if s["id"] == "cladding":
        slider = (
            ba_slider("elevator-before", "elevator-after",
                      "פנים מעלית עם חיפוי עץ חום, לפני החיפוי החדש",
                      "פנים מעלית לאחר חיפוי דמוי שיש אפור עם פסי זהב ומראה",
                      "השוואת לפני ואחרי: חיפוי מעלית", portrait=True)
            + '<p class="ba-caption">חיפוי מעלית - לפני ואחרי. גררו את המחוון כדי להשוות.</p>'
        )
    return (
        '<section class="section cat-gallery-section" aria-labelledby="cat-gallery-title">'
        '<div class="wrap"><div class="section-head reveal">'
        '<span class="eyebrow">גלריית עבודות</span>'
        '<h2 id="cat-gallery-title">עבודות מהקטגוריה</h2></div>'
        + slider
        + '<div class="cat-gallery' + wide + '" tabindex="0" '
        'aria-label="גלריית תמונות מהקטגוריה, אפשר לגלול לצדדים">' + figs + "</div>"
        '<p class="cat-gallery-more"><a class="card-link" href="/gallery.html">'
        "לכל העבודות והסרטונים " + icon("arrow") + "</a></p>"
        "</div></section>"
    )


def service_page(s):
    includes = "".join(f"<li>{icon('check')}<span>{esc(i)}</span></li>" for i in s["includes"])
    note_html = (f'<div class="note-box">{icon("info")}<span>{esc(s["note"])}</span></div>'
                 if s.get("note") else "")
    others = "".join(
        f'<a href="/{o["id"]}.html">{icon(o["icon"])}{esc(o["title"])}</a>'
        for o in SERVICES if o["id"] != s["id"]
    )
    schema = [
        {
            "@context": "https://schema.org",
            "@type": "Service",
            "name": s["title"],
            "description": SERVICE_META[s["id"]],
            "provider": {"@type": "HomeAndConstructionBusiness", "name": SITE["brand"],
                         "telephone": PHONE_TEL, "url": BASE_URL + "/"},
            "areaServed": {"@type": "AdministrativeArea", "name": SITE["area"]},
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "דף הבית", "item": BASE_URL + "/"},
                {"@type": "ListItem", "position": 2, "name": s["title"],
                 "item": f"{BASE_URL}/{s['id']}.html"},
            ],
        },
    ]
    title = f"{s['title']} ב{SITE['areaShort']} | {SITE['brand']}"
    hero_media = ""
    if s["id"] in ("carpentry", "repairs") and s.get("image"):
        hero_media = (
            '<figure class="page-hero-media">'
            + img_tag(s["image"], s["imageAlt"], sizes="(max-width:700px) 100vw, 1100px", eager=True)
            + "</figure>"
        )
    return (
        head(title, SERVICE_META[s["id"]] + f" טלפון {PHONE_DISPLAY}.", s["id"] + ".html", schema)
        + header(s["id"] + ".html")
        + f"""
<main id="main">
  <section class="page-hero" aria-labelledby="service-title">
    <div class="wrap page-hero-in">
      <nav class="breadcrumbs" aria-label="פירורי לחם">
        <a href="/index.html">דף הבית</a><span aria-hidden="true">‹</span>
        <a href="/index.html#services">שירותים</a><span aria-hidden="true">‹</span>
        <span aria-current="page">{esc(s['title'])}</span>
      </nav>
      <h1 id="service-title">{esc(s['title'])}</h1>
      <p class="lead">{esc(s['short'])}</p>
      <div class="page-hero-cta">
        <a class="btn btn-call" href="tel:{PHONE_TEL}">{icon('phone')}חייגו <span class="phone-num" dir="ltr">{PHONE_DISPLAY}</span></a>
        <a class="btn btn-wa" href="{WHATSAPP}?text={quote('שלום דוד, אשמח להצעת מחיר עבור: ' + s['title'])}" target="_blank" rel="noopener">{icon('chat')}שאלו בוואטסאפ</a>
      </div>
      {hero_media}
    </div>
  </section>
  {service_gallery(s)}

  <section class="section" style="padding-top:0">
    <div class="wrap service-layout">
      <div class="reveal">
        <h2>על השירות</h2>
        <p class="lead">{esc(s['description'])}</p>
        <h2 style="font-size:1.6rem">מה כלול</h2>
        <ul class="includes">{includes}</ul>
        {note_html}
        <div style="margin-top:2.6rem">{faq_block(s['faq'], 'שאלות על השירות')}</div>
      </div>
      <aside class="service-media reveal" aria-label="פרטי קשר">
        <div class="side-card">
          <h3>פרטי השירות</h3>
          <ul>
            <li>{icon('pin')}{esc(SITE['area'])}</li>
            <li>{icon('clock')}{esc(SITE['hoursDisplay'])} · {esc(SITE['hoursNote'])}</li>
            <li>{icon('shield')}היקף ומחיר מסוכמים לפני שמתחילים</li>
          </ul>
          <a class="btn btn-call" href="tel:{PHONE_TEL}">{icon('phone')}חייגו <span class="phone-num" dir="ltr">{PHONE_DISPLAY}</span></a>
          <a class="btn btn-ghost" href="#quote">טופס הצעת מחיר</a>
        </div>
      </aside>
    </div>
  </section>

  <section class="section" style="padding-top:0" aria-labelledby="other-title">
    <div class="wrap">
      <div class="section-head reveal"><span class="eyebrow">עוד בבית</span>
      <h2 id="other-title">שירותים נוספים</h2></div>
      <div class="other-services reveal">{others}</div>
    </div>
  </section>

  {quote_section(selected=s['title'])}
</main>
"""
        + footer()
    )


# ---------------------------------------------------------------- גלריה
def gallery_page():
    title = f"עבודות שבוצעו - לפני ואחרי | {SITE['brand']}"
    desc = ("תמונות וסרטונים מעבודות אמיתיות: חיפוי מעלית, בניית מחסן פאנל, "
            "תיקון סדק וצביעה והחלפת דוד מים, לפני ואחרי.")
    return (
        head(title, desc, "gallery.html")
        + header("gallery.html")
        + f"""
<main id="main">
  <section class="page-hero" aria-labelledby="gallery-title">
    <div class="wrap page-hero-in">
      <nav class="breadcrumbs" aria-label="פירורי לחם">
        <a href="/index.html">דף הבית</a><span aria-hidden="true">‹</span>
        <span aria-current="page">עבודות שבוצעו</span>
      </nav>
      <h1 id="gallery-title">עבודות שבוצעו</h1>
      <p class="lead">לפני, במהלך ואחרי - תמונות וסרטונים מעבודות אמיתיות בבתי לקוחות ובחצרות.</p>
    </div>
  </section>

  <section class="section" aria-labelledby="shed-title">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">בנייה קלה ופאנלים</span>
        <h2 id="shed-title">בניית מחסן פאנל בחצר</h2>
        <p>גררו את המחוון כדי להשוות בין החצר לפני הבנייה למחסן המוגמר.</p>
      </div>
      {ba_slider('shed-before', 'shed-after',
                 'חצר לפני בניית מחסן פאנל',
                 'מחסן פאנל מוגמר בחצר לאחר הבנייה',
                 'השוואת לפני ואחרי: בניית מחסן פאנל')}
      <div class="gallery" style="margin-top:1.4rem">
        <figure class="reveal">{img_tag('shed-before', 'החצר לפני תחילת בניית המחסן', sizes='(max-width:700px) 100vw, 380px')}
          <figcaption>לפני - השטח לפני הבנייה</figcaption></figure>
        <figure class="reveal">{img_tag('shed-during', 'מבנה הפאנל במהלך הבנייה, לפני גימור', sizes='(max-width:700px) 100vw, 380px')}
          <figcaption>במהלך - שלד הפאנלים מוקם</figcaption></figure>
        <figure class="reveal">{img_tag('shed-after', 'מחסן הפאנל המוגמר עם דלת כפולה וחלון', sizes='(max-width:700px) 100vw, 380px')}
          <figcaption>אחרי - מחסן מוגמר ומוכן לשימוש</figcaption></figure>
      </div>
    </div>
  </section>


  <section class="section" style="padding-top:0" aria-labelledby="elevator-title">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">חיפויים ועבודות גמר</span>
        <h2 id="elevator-title">חיפוי מעלית - לפני ואחרי</h2>
        <p>גררו את המחוון כדי להשוות בין חיפוי העץ הישן לחיפוי דמוי השיש החדש.</p>
      </div>
      {ba_slider('elevator-before', 'elevator-after',
                 'פנים מעלית עם חיפוי עץ חום, לפני החיפוי החדש',
                 'פנים מעלית לאחר חיפוי דמוי שיש אפור עם פסי זהב ומראה',
                 'השוואת לפני ואחרי: חיפוי מעלית', portrait=True)}
      <div class="pair-grid" style="max-width:720px;margin-top:1.4rem">
        <figure class="reveal">{img_tag('elevator-before', 'פנים מעלית עם חיפוי עץ חום, לפני החיפוי החדש', sizes='(max-width:700px) 50vw, 350px')}
          <figcaption>לפני - חיפוי עץ ישן במעלית</figcaption></figure>
        <figure class="reveal">{img_tag('elevator-after', 'פנים מעלית לאחר חיפוי דמוי שיש אפור עם פסי זהב ומראה', sizes='(max-width:700px) 50vw, 350px')}
          <figcaption>אחרי - חיפוי דמוי שיש במעלית</figcaption></figure>
      </div>
    </div>
  </section>

  <section class="section" style="padding-top:0" aria-labelledby="wall-title">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">צביעה ושפכטל</span>
        <h2 id="wall-title">תיקון סדק בקיר וצביעה</h2>
      </div>
      <div class="pair-grid" style="max-width:720px">
        <figure class="reveal">{img_tag('wall-before', 'קיר עם סדק ליד דלת, לפני תיקון וצביעה', sizes='(max-width:700px) 50vw, 350px')}
          <figcaption>לפני - סדק בקיר ליד הדלת</figcaption></figure>
        <figure class="reveal">{img_tag('wall-after', 'אותו קיר לאחר תיקון הסדק וצביעה', sizes='(max-width:700px) 50vw, 350px')}
          <figcaption>אחרי - קיר חלק וצבוע</figcaption></figure>
      </div>
    </div>
  </section>

  <section class="section" style="padding-top:0" aria-labelledby="video-title">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">סרטוני עבודה</span>
        <h2 id="video-title">החלפת דוד מים - לפני ואחרי</h2>
        <p>שני סרטונים קצרים מהשטח. הסרטונים אינם מתנגנים אוטומטית; לחצו על כפתור הניגון כדי לצפות.</p>
      </div>
      <div class="videos-grid">
        <article class="video-card reveal">
          <video controls preload="none" playsinline poster="/images/water-heater-before-478.webp"
                 width="478" height="850" aria-label="סרטון: דוד המים הישן לפני ההחלפה">
            <source src="/videos/water-heater-before.mp4" type="video/mp4">
            הדפדפן שלכם אינו תומך בניגון וידאו.
          </video>
          <div class="video-body">
            <h3>לפני - דוד המים הישן</h3>
            <p>סרטון באורך כ-22 שניות המציג את דוד המים הישן והצנרת המחוברת אליו, לפני ההחלפה.</p>
            <details>
              <summary>תיאור חזותי של הסרטון</summary>
              <p>המצלמה עוברת על דוד המים הישן ועל חיבורי הצנרת שלו, ומראה את מצבו לפני הפירוק וההחלפה.</p>
            </details>
          </div>
        </article>
        <article class="video-card reveal">
          <video controls preload="none" playsinline poster="/images/water-heater-after-478.webp"
                 width="478" height="850" aria-label="סרטון: דוד המים החדש לאחר ההחלפה">
            <source src="/videos/water-heater-after.mp4" type="video/mp4">
            הדפדפן שלכם אינו תומך בניגון וידאו.
          </video>
          <div class="video-body">
            <h3>אחרי - דוד המים החדש</h3>
            <p>סרטון באורך כ-27 שניות המציג את דוד המים החדש לאחר ההתקנה וחיבור הצנרת.</p>
            <details>
              <summary>תיאור חזותי של הסרטון</summary>
              <p>המצלמה עוברת על דוד המים החדש ועל חיבורי הצנרת שלו, ומראה את ההתקנה המוגמרת.</p>
            </details>
          </div>
        </article>
      </div>
      <div class="note-box reveal" style="max-width:820px;margin:2rem auto 0">{icon('info')}
        <span>עבודה בדוד מים, בחשמל או באינסטלציה מתבצעת רק לאחר בירור התאמה, בטיחות ודרישות רישוי ככל שהן חלות. אם נדרש בעל רישיון או מומחה אחר - תיאמר זאת מראש.</span>
      </div>
    </div>
  </section>

  <section class="section" style="padding-top:0" aria-label="ביקורות בגוגל">
    <div class="wrap">{review_cta()}</div>
  </section>

  {quote_section()}
</main>
"""
        + footer()
    )


# ---------------------------------------------------------------- עמודים משפטיים
def legal_page(filename, title, description, body_html):
    return (
        head(f"{title} | {SITE['brand']}", description, filename)
        + header(filename)
        + f"""
<main id="main">
  <section class="page-hero" aria-labelledby="legal-title">
    <div class="wrap page-hero-in">
      <nav class="breadcrumbs" aria-label="פירורי לחם">
        <a href="/index.html">דף הבית</a><span aria-hidden="true">‹</span>
        <span aria-current="page">{esc(title)}</span>
      </nav>
      <h1 id="legal-title">{esc(title)}</h1>
      <p class="lead">עודכן לאחרונה: {LEGAL_DATE}</p>
    </div>
  </section>
  <section class="section">
    <div class="wrap prose">{body_html}</div>
  </section>
</main>
"""
        + footer()
    )


def privacy_page():
    body = f"""
<p class="updated">מדיניות זו מסבירה אילו פרטים נאספים כשפונים דרך האתר, ומה נעשה בהם.</p>

<h2>מי מפעיל את האתר</h2>
<p>האתר מופעל על ידי {esc(SITE['brand'])} (להלן: "העסק"). ליצירת קשר בנושאי פרטיות אפשר להתקשר או לשלוח הודעת וואטסאפ למספר <a href="tel:{PHONE_TEL}"><span class="phone-num" dir="ltr">{PHONE_DISPLAY}</span></a>, בשעות הפעילות {esc(SITE['hoursDisplay'])}.</p>

<h2>אילו פרטים נאספים</h2>
<ul>
  <li><strong>פרטים שאתם מוסרים בטופס הצעת המחיר:</strong> שם, עיר או אזור, סוג השירות, תיאור העבודה, זמן מועדף, ומספר טלפון אם בחרתם למלא אותו.</li>
  <li><strong>פרטים בשיחת וואטסאפ או טלפון:</strong> כל מה שתבחרו לשתף בשיחה, לרבות תמונות של העבודה.</li>
</ul>
<p>אין באתר הרשמה, חשבון משתמש או תשלום מקוון, ולא נאספים פרטי אמצעי תשלום.</p>

<h2>איך הטופס עובד</h2>
<p>הטופס באתר אינו שולח ואינו שומר את הפרטים בשרת של האתר. בלחיצה על "שליחה בוואטסאפ" נפתחת אצלכם הודעת וואטסאפ מוכנה עם הפרטים שמילאתם, ואתם שולחים אותה בעצמכם. מרגע השליחה חלה גם מדיניות הפרטיות של WhatsApp (Meta) על ההודעה ועל נתוני השיחה.</p>

<h2>למה משמשים הפרטים</h2>
<ul>
  <li>מענה לפנייה ומתן הצעת מחיר.</li>
  <li>תיאום ביקור וביצוע העבודה שסוכמה.</li>
  <li>שמירת תיעוד עסקי כנדרש על פי דין, ככל שנדרש.</li>
</ul>
<p>הפרטים לא יימכרו ולא יועברו לצדדים שלישיים למטרות שיווק. העברה תיעשה רק אם תידרש על פי דין, או באישורכם - למשל אם עבודה מסוימת מחייבת בעל מקצוע מורשה אחר ותרצו שיפנה אליכם.</p>

<h2>עוגיות, מעקב ואחסון מקומי</h2>
<p>האתר אינו משתמש בעוגיות מעקב, בכלי אנליטיקה או בפרסום ממוקד. נשמרות במכשיר שלכם בלבד (localStorage) העדפות תצוגה שבחרתם: מצב כהה/בהיר והגדרות נגישות. אפשר למחוק אותן בכל עת דרך הגדרות הדפדפן.</p>
<p>הגופנים באתר נטענים משרתי Google Fonts. בעת הטעינה עשויה כתובת ה-IP שלכם להיחשף ל-Google בהתאם למדיניות הפרטיות שלה.</p>

<h2>שמירת מידע ואבטחתו</h2>
<p>הודעות וואטסאפ ותיעוד עבודות נשמרים במידה הנדרשת למתן השירות ולחובות על פי דין, ולא מעבר לכך. ננקטים אמצעים סבירים להגנה על המידע, אך אין אפשרות להבטיח אבטחה מוחלטת בתקשורת מקוונת.</p>

<h2>הזכויות שלכם</h2>
<p>בהתאם לחוק הגנת הפרטיות, אתם רשאים לעיין במידע שנשמר עליכם, לבקש לתקנו או למחוק אותו, ככל שאין חובה חוקית לשומרו. לפנייה בנושא: <a href="tel:{PHONE_TEL}"><span class="phone-num" dir="ltr">{PHONE_DISPLAY}</span></a>.</p>

<h2>קטינים</h2>
<p>השירות מיועד למבוגרים. אם נמסרו פרטים של קטין ללא ידיעת הורה או אפוטרופוס, אפשר לפנות אלינו למחיקתם.</p>

<h2>שינויים במדיניות</h2>
<p>העסק רשאי לעדכן מדיניות זו. הנוסח המעודכן יפורסם בעמוד זה עם תאריך העדכון. המשך שימוש באתר לאחר העדכון מהווה הסכמה לנוסח המעודכן.</p>
"""
    return legal_page("privacy.html", "מדיניות פרטיות",
                      "אילו פרטים נאספים בפנייה דרך האתר, איך עובד טופס הוואטסאפ ומהן זכויותיכם.",
                      body)


def terms_page():
    body = f"""
<p class="updated">השימוש באתר ובשירותי העסק כפוף לתנאים אלה. אם אינכם מסכימים להם, הימנעו משימוש באתר ומפנייה דרכו.</p>

<h2>האתר והמידע בו</h2>
<p>האתר מציג את שירותי {esc(SITE['brand'])} ב{esc(SITE['area'])} ומאפשר פנייה לקבלת הצעת מחיר. התמונות והסרטונים באתר הם מעבודות שבוצעו, אלא אם צוין במפורש שהתמונה היא תמונת המחשה. התוצאה בעבודה אצלכם תלויה בתנאי המקום, בחומרים ובהיקף שיוסכם.</p>

<h2>פנייה אינה הזמנה מחייבת</h2>
<p>שליחת טופס, הודעת וואטסאפ או שיחת טלפון הן בקשה לבירור ולהצעת מחיר בלבד. עבודה תיקבע רק לאחר בירור הפרטים ואישור מפורש של ההיקף, המחיר והמועד. העסק רשאי שלא לקבל עבודה, למשל אם היא מחוץ לאזור השירות או אינה בתחום התמחותו.</p>

<h2>הצעת מחיר, היקף ושינויים</h2>
<ul>
  <li>ההצעה תינתן על בסיס המידע והתמונות שמסרתם, ולעיתים לאחר ביקור ובדיקה במקום.</li>
  <li>המחיר שיוסכם מתייחס להיקף שסוכם. אם במהלך העבודה יתגלה צורך בעבודה נוספת או שינוי בהיקף, הדבר יובא לאישורכם ויוסכם מחדש לפני המשך הביצוע.</li>
  <li>יש לברר מראש בהצעה מה כלול במחיר, לרבות חומרים, פינוי פסולת ומע"מ ככל שחל.</li>
</ul>

<h2>ביטול ושינוי מועד</h2>
<p>אם אינכם יכולים לקבל את העבודה במועד שתואם, נא להודיע בהקדם האפשרי בטלפון או בוואטסאפ כדי לתאם מועד חלופי. זכויות ביטול של עסקה, ככל שחלות, יהיו בהתאם לחוק הגנת הצרכן ולתקנותיו.</p>

<h2>בטיחות, רישוי ומגבלות מקצועיות</h2>
<p>עבודות בדוד מים, בחשמל, באינסטלציה ובמוצרי חשמל, וכן עבודות הטעונות היתר או רישיון, יבוצעו רק לאחר בירור התאמה, בטיחות ודרישות הדין. אם עבודה מחייבת בעל רישיון או מומחה אחר, תיאמר זאת מראש, והעבודה תבוצע על ידי הגורם המוסמך או לא תבוצע כלל. תיקון מוצר חשמל עלול להשפיע על אחריות יצרן או יבואן; מומלץ לבדוק זאת לפני התיקון.</p>

<h2>אחריות הלקוח</h2>
<ul>
  <li>למסור מידע נכון ומלא על העבודה, לרבות תקלות ידועות ותנאי גישה.</li>
  <li>לאפשר גישה סבירה ובטוחה לאזור העבודה במועד שתואם.</li>
  <li>לפנות או להגן על חפצים יקרי ערך ושבירים בקרבת אזור העבודה, ככל שנתבקש.</li>
</ul>

<h2>אחריות העסק</h2>
<p>העסק יבצע את העבודה שסוכמה במיומנות ובזהירות סבירות. אין באמור כדי לגרוע מזכויותיכם על פי כל דין. תנאי אחריות ספציפיים לעבודה, ככל שיינתנו, יפורטו בהצעת המחיר או בסיכום העבודה.</p>

<h2>קניין רוחני</h2>
<p>כל הזכויות בתוכן האתר, בעיצובו, בתמונות ובסרטונים שמורות לעסק או לבעלי הזכויות בהם. אין להעתיק או לעשות בהם שימוש מסחרי ללא אישור מראש ובכתב.</p>

<h2>קישורים חיצוניים</h2>
<p>האתר מקשר לשירותים חיצוניים כגון WhatsApp וגוגל מפות. השימוש בהם כפוף לתנאים ולמדיניות הפרטיות של אותם שירותים, והעסק אינו אחראי לתוכנם או לזמינותם.</p>

<h2>דין וסמכות שיפוט</h2>
<p>על תנאים אלה יחול הדין הישראלי. סמכות השיפוט הבלעדית בכל מחלוקת תהיה לבתי המשפט המוסמכים בישראל.</p>

<h2>יצירת קשר</h2>
<p>לשאלות על תנאים אלה: <a href="tel:{PHONE_TEL}"><span class="phone-num" dir="ltr">{PHONE_DISPLAY}</span></a>, {esc(SITE['hoursDisplay'])}.</p>
"""
    return legal_page("terms.html", "תנאי שימוש",
                      "תנאי השימוש באתר ובשירות: הצעת מחיר, היקף עבודה, ביטולים, בטיחות ורישוי.",
                      body)


def accessibility_page():
    body = f"""
<p class="updated">העסק רואה חשיבות במתן שירות שוויוני ונגיש לכלל הלקוחות, ופועל להנגשת האתר בהתאם לתקן הישראלי ת"י 5568 ולהנחיות WCAG 2.1 ברמה AA, ככל האפשר.</p>

<h2>מה הונגש באתר</h2>
<ul>
  <li>מבנה עמודים סמנטי עם כותרות, אזורי ניווט וקישור "דלגו לתוכן העיקרי".</li>
  <li>ניווט מלא במקלדת, לרבות תפריט, חיפוש שירות, מחוון לפני/אחרי, שאלות נפוצות וטופס.</li>
  <li>סימון פוקוס ברור וניגודיות צבעים תקינה במצב בהיר וכהה.</li>
  <li>טקסט חלופי לתמונות, תוויות לטפסים והודעות שגיאה נגישות לקוראי מסך.</li>
  <li>כלי נגישות באתר: הגדלת טקסט, ניגודיות גבוהה, הדגשת קישורים והפחתת תנועה.</li>
  <li>כיבוד הגדרת "הפחתת תנועה" של מערכת ההפעלה; הסרטונים אינם מתנגנים אוטומטית.</li>
  <li>תיאור חזותי כתוב לסרטוני העבודה.</li>
</ul>

<h2>מגבלות ידועות</h2>
<ul>
  <li>לסרטונים אין כתוביות מובנות; לצד כל סרטון מופיע תיאור חזותי כתוב של הנראה בו.</li>
  <li>שירותים חיצוניים המקושרים מהאתר (וואטסאפ, גוגל מפות) נמצאים באחריות מפעיליהם.</li>
</ul>
<p>אנו ממשיכים לשפר את הנגישות. אם נתקלתם בקושי, נשמח לדעת ולתקן.</p>

<h2>פנייה בנושא נגישות</h2>
<p>אפשר לפנות בטלפון או בוואטסאפ למספר <a href="tel:{PHONE_TEL}"><span class="phone-num" dir="ltr">{PHONE_DISPLAY}</span></a> בשעות הפעילות {esc(SITE['hoursDisplay'])} ({esc(SITE['hoursNote'])}), ולציין את העמוד והקושי שנתקלתם בו. נשתדל להשיב ולטפל בפנייה בהקדם האפשרי.</p>
<p>אם נדרש לכם המידע מהאתר בפורמט חלופי, פנו אלינו ונשתדל לספקו.</p>
"""
    return legal_page("accessibility.html", "הצהרת נגישות",
                      "הצהרת הנגישות של האתר: מה הונגש, מגבלות ידועות ואופן הפנייה בנושא נגישות.",
                      body)


def not_found_page():
    return (
        head(f"העמוד לא נמצא | {SITE['brand']}",
             "העמוד שחיפשתם לא נמצא. חזרו לדף הבית או התקשרו אלינו.",
             "404.html")
        + header("")
        + f"""
<main id="main">
  <section class="section" style="text-align:center">
    <div class="wrap">
      <span class="eyebrow" style="justify-content:center">שגיאה 404</span>
      <h1>העמוד הזה לא נמצא</h1>
      <p class="lead" style="margin-inline:auto">אולי הקישור ישן או שיש טעות בכתובת. אפשר לחזור לדף הבית, לעיין בשירותים או פשוט להתקשר.</p>
      <div class="hero-cta" style="justify-content:center">
        <a class="btn btn-call" href="tel:{PHONE_TEL}">{icon('phone')}חייגו <span class="phone-num" dir="ltr">{PHONE_DISPLAY}</span></a>
        <a class="btn btn-ghost" href="/index.html">לדף הבית</a>
        <a class="btn btn-ghost" href="/index.html#services">לכל השירותים</a>
      </div>
    </div>
  </section>
</main>
"""
        + footer()
    )


# ---------------------------------------------------------------- בנייה
def build():
    os.makedirs(PUBLIC, exist_ok=True)
    pages = {
        "index.html": home_page(),
        "gallery.html": gallery_page(),
        "privacy.html": privacy_page(),
        "terms.html": terms_page(),
        "accessibility.html": accessibility_page(),
        "404.html": not_found_page(),
    }
    for s in SERVICES:
        pages[s["id"] + ".html"] = service_page(s)

    for name, content in pages.items():
        with open(os.path.join(PUBLIC, name), "w", encoding="utf-8") as f:
            f.write(content)
        print(f"נבנה: public/{name} ({len(content.encode('utf-8')) // 1024} KB)")

    robots = "User-agent: *\nAllow: /\n" + f"Sitemap: {BASE_URL}/sitemap.xml\n"
    with open(os.path.join(PUBLIC, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(robots)

    urls = ["index.html", "gallery.html"] + [s["id"] + ".html" for s in SERVICES] + \
           ["privacy.html", "terms.html", "accessibility.html"]
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        loc = BASE_URL + ("/" if u == "index.html" else "/" + u)
        sitemap.append(f"  <url><loc>{loc}</loc></url>")
    sitemap.append("</urlset>")
    with open(os.path.join(PUBLIC, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sitemap) + "\n")

    print(f"סיום: {len(pages)} עמודים + robots.txt + sitemap.xml")


if __name__ == "__main__":
    build()
