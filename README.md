# דוד – פתרונות לבית | גרסת בדיקה 2
המקור לא שונה. אתר סטטי חדש המבוסס על התוכן והמדיה המקוריים. אין פרסום בפועל.

## תצוגה והרצה
חלץ ZIP. פתח public/index.html במחשב או הרץ `python -m http.server 8000 -d public` ופתח localhost:8000. שרת מקומי נדרש להשלמת רחובות. אין צורך בשרת יישומים.
## פריסה זמנית
בחשבון Cloudflare: Workers & Pages > Create > Pages > Direct Upload, העלה את תוכן תיקיית public לפרויקט בדיקה חדש. השתמש בכתובת pages.dev שמתקבלת בפועל; אין להחליף את האתר הקיים. המסלול החינמי כפוף למגבלות. noindex אינו מונע גישה ציבורית; השתמש בבקרת גישה אם התמונות אינן מאושרות לפרסום.
## לפני השקה
אמת טלפון, שם עסק משפטי, פרטי בעל שליטה, כתובת עסק לפי הדין, אזורי שירות, שעות, רישיונות, ביטוח, זכויות תמונות וסרטונים, הסכמות לקוחות, שמירת מידע ומדיניות ביטולים. הוסף צילום אמיתי של דוד. אין להציג ביקורות לא מאומתות. שירות תיקון מוצרי חשמל הושהה; הוצאו אזכורי החלפת דוד מים מהצעת השירות. אין להפעיל ללא אימות מקצועי. יש לבדוק האם מותר לפרסם כל עבודת בנייה המוצעת. טיוטות פרטיות, נגישות ותנאי שימוש דורשות השלמה ובדיקה מקצועית. יש להשלים נגישות וידאו ותמלול ככל שנדרש. אין טענת עמידה בתקן.
## עדכון תוכן
content.json הוא מקור התוכן, build.py יוצר דפי HTML סטטיים. אחרי עריכה (גם דרך Pages CMS) יש להריץ `python build.py` ולפרוס מחדש. חיבור CMS והפעלה אוטומטית לא נבדקו. חלק מהטקסטים הכלליים נמצאים ב-build.py. אין להפעיל ביקורות אוטומטית. הגדר site.url לכתובת האמיתית ו-site.launchApproved=true רק לאחר אישור השקה; הרץ שוב את build.py ליצירת sitemap ופתיחת אינדוקס. הוסף אזורי שירות ושעות אמיתיים. חבר Search Console, שלח sitemap ופתח Google Business Profile לעסק אזורי. יש לבדוק מחיר דומיין לפני קנייה; אומדן 80–120 ₪ לשנה, אחסון בסיסי עשוי להיות חינם. בדיקה משפטית ונגישות בנפרד לפי הצעות מחיר.
## בדיקות
בדיקת תחביר JavaScript וסריקת קישורים מקומיים בוצעו. ניסיון הרצה בדפדפן נחסם בסביבת העבודה; אין אישור לבדיקת מובייל, טופס WhatsApp בפועל, נגישות, מהירות, כותרות אבטחה בסביבת אמת או תאימות CMS. יש לבדוק לפני השקה. קובצי וידאו קיימים נשמרו ומוגדרים preload=none; לא בוצעה דחיסה. אין כתובת זמנית שנוצרה בפועל.

## גרסה 3 — שדרוג עיצוב ותפקוד (16.12.2026)
- שפה חזותית כחול־אפור, נחושת וגוון שמנת, כרטיסי שירות עם איורים מקוריים מהארכיון המסומנים כהמחשה, תהליך שירות בשלושה שלבים, שיפור טופס וניווט במובייל.
- תיקון כיוון מחוון לפני/אחרי, ניקוי הצעות רחובות בעת החלפת עיר, טיפול בכישלון טעינה ואימות כתובת WhatsApp. הטופס מושבת עד להפעלת JavaScript כדי למנוע שליחת נתונים לכתובת האתר ללא JavaScript.
- עדכוני HTML נשמרו גם במחולל build.py. שירות מוצרי החשמל נשאר מושבת; לא נוספו ביקורות או טענות על הסמכות. תמונות מקור נשמרו; זכויות שימוש טרם אומתו. אין פרסום או שינוי בשרת קיים.
- אימות: build.py רץ בהצלחה, תחביר JavaScript תקין, נבדקו קישורים מקומיים ומזהים כפולים בכל דפי HTML. ניסיון Chromium נחסם על ידי מדיניות הסביבה גם בכתובת מקומית וגם בכתובת בדיקה מדומה. לא אומתו תצוגה, שליחת WhatsApp בפועל, תאימות דפדפנים, נגישות או אבטחה בסביבת אמת.
- מגבלות קיימות: חלק משדות CMS אינם מחוברים למחולל; לא הוקם ממשק ניהול פעיל. נשמר מצב noindex. נדרשים אימות פרטי העסק, הרישוי, המדיה והמסמכים המשפטיים לפני השקה. אין צורך לשנות את קובץ המקור כדי לחזור לגרסה 2 — הוא נשמר בנפרד.

## V4 Premium — 2026-12-16
- Updated shared design system: deep teal, sand, ivory; new locally hosted vector brand mark and six original service illustrations without human figures.
- Homepage hero uses the existing shed photograph with an integrated gallery caption. Existing gallery media, forms, contact details, legal drafts and launch gating retained.
- Updated build.py so generated pages retain the redesign. 12 HTML pages, 240 local references verified, no missing files or duplicate IDs; Python and JavaScript syntax checks passed.
- Browser screenshot attempt timed out; visual and live functional QA remain pending. No live deployment performed.

## V5
נוספו כלי נגישות מקומיים, יידוע ואישור לפני מעבר לוואטסאפ, ועדכון מסמכים. ראו LEGAL-RELEASE-CHECKLIST.md. אין אישור השקה.

## V6 – תמונות, גלילה ומעטפת משפטית
שש תמונות WebP ייחודיות מהמשתמש, ללא שינוי בתוכן התמונה. כפילות הנגרות הושמטה. חיפויים משתמש בתמונה הקיימת משום שלא סופקה תמונה ייעודית. חשמל נשאר לא מוצע עד אימות רישוי. גלילת כרטיסים אוטומטית עם השהיה, כפתורי כיוון והפחתת תנועה. סרטוני לפני/אחרי מוצגים ישירות בדף הבית עם בקרי ניגון. מדיניות פרטיות, תנאי שימוש והצהרת נגישות הורחבו. אין אישור חסינות משפטית או התאמה מלאה לתקן; ראו רשימת ההשלמות.

### V6.1 final
Updated category cover photos and removed repetitive captions; retained a general distinction between service imagery and portfolio. WhatsApp links retained.

## V7 Light Premium
Light warm cream and white surfaces, forest-green actions, refreshed cards, light navigation, gallery, contact and footer. CSS and brand mark only; all HTML, JavaScript, legal text and media remain unchanged from V6.1 Final. Original archive retained. Browser verification status is recorded separately if available.

## V8 Easy Admin
ראו V8-SETUP.md להוראות התקנה. קובצי editor/ הם מקור התוכן החדש; יש להריץ python3 build.py בכל פרסום.
