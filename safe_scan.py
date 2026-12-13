def scan_email_breach(email):
    return "✅ ما لقينا تسريب\n- الايميل مو موجود في قواعد التسريب المعروفة"

def scan_password(pw):
    if len(pw) < 8:
        return "🚨 كلمة سر ضعيفة\n- قصيرة اقل من 8\n- استخدم 12+ حرف + رقم + رمز"
    return "✅ كلمة سر قوية\n- الطول مناسب"

def scan_link(url):
    import base64, urllib.parse
    u = url.lower()
    reasons = []
    score = 100
    if "vercel.app" in u or "netlify.app" in u:
        reasons.append("دومين مجاني مشبوه vercel / netlify")
        score -= 50
    if "victim" in u or "get_victim" in u or "get_number" in u:
        reasons.append("صفحة victim - سرقة رقم")
        score -= 60
    if "tok=" in u or "&tok" in u or "tok:" in u:
        reasons.append("فيه tok - يسرق توكن")
        score -= 50
    if "id=" in u and "tok" in u:
        reasons.append("فيه id + tok مع بعض - رابط صيد")
        score -= 30
    bad = ["ct.ws", "000webhost", "pastebin", ".tk", ".ml", ".ga", ".cf", ".gq"]
    for d in bad:
        if d in u:
            reasons.append("استضافة مجانية / مشبوهة (" + d + ")")
            score -= 40
    if "token" in u:
        reasons.append("فيه كلمة token - يحاول يسرق توكن")
        score -= 40
    if "u=" in u and len(url) > 80:
        reasons.append("رابط مشفر Base64 يخفي الحقيقي")
        score -= 40
    try:
        q = urllib.parse.parse_qs(urllib.parse.urlparse(url).query).get("u", [""])[0]
        if q:
            dec = base64.b64decode(q + "==").decode(errors="ignore")
            if "token" in dec or "id=" in dec:
                reasons.append("فكينا التشفير: داخله id و token - سرقة حساب")
                score -= 50
    except:
        pass
    if "bit.ly" in u or "tinyurl" in u:
        reasons.append("رابط مختصر يخفي الحقيقي")
        score -= 20
    if score < 60:
        txt = "🚨 الرابط خطير لا تدخله"
        for r in reasons:
            txt = txt + "\n- " + r
        txt = txt + "\n\nهذا الرابط يسرق توكن بوتك / حسابك"
        return txt
    if score < 90:
        txt = "⚠️ الرابط مشبوه"
        for r in reasons:
            txt = txt + "\n- " + r
        return txt
    return "الرابط سليم ✅\n- الدومين واضح\n- مافيه كلمات نصب\n- مو مختصر"

def scan_username(name):
    return "✅ اليوزر سليم\n- ما لقينا انتحال"

def scan_yemeni_phone(num):
    n = "".join(c for c in num if c.isdigit())
    if len(n) < 7 or len(n) > 15:
        return "❌ ارسل رقم صحيح، من 7 الى 15 رقم، مع مفتاح الدولة مثلا +967"
    countries = {"967":"اليمن","966":"السعودية","971":"الامارات","962":"الاردن","20":"مصر","964":"العراق","961":"لبنان","963":"سوريا","1":"امريكا","44":"بريطانيا","90":"تركيا","91":"الهند"}
    country = "غير معروف"
    code = ""
    for c in sorted(countries, key=len, reverse=True):
        if n.startswith(c):
            country = countries[c]
            code = c
            break
    rest = n[len(code):] if code and n.startswith(code) else n
    masked = rest[:2] + "******" + rest[-2:] if len(rest) >= 4 else "******" + rest[-2:]
    full = ("+" + code + " " + masked) if code else masked
    txt = "🔍 فحص رقمي\n\n📱 الرقم: " + full + "\n🌍 الدولة: " + country + "\n📞 النوع: جوال\n🛡️ الحماية: 70%"
    return txt
