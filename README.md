# SmartCare — وحدة قياس جودة الإنترنت (Flask / ويب)

## الحالة الحقيقية

هذه خدمة API وقاعدة SQLite حقيقيتان، مع حسابات وجلسات ونقل ثنائي وتحقق وتخزين وتجميع مكاني. خدمة القياس **معطلة افتراضيًا**: localhost لا يقيس جودة الإنترنت العام. لا تصبح الخدمة معتمدة للإطلاق قبل نشر خادم عام واختبار WAN وأجهزة فعلية ومراجعة الخصوصية والأمان.

## هيكل المشروع

```
flask_app.py      # تطبيق الويب والـ API
core.py           # قاعدة البيانات والمساعدات
templates/        # صفحات Jinja
static/           # CSS / JS / صور
quality.json      # حدود الجودة والتجميع
requirements.txt  # اعتمادات Python
Dockerfile        # نشر الحاوية
render.yaml       # إعداد Render
```

## التشغيل المحلي

على Windows انقر مرتين على `run_web.bat`، أو:

```powershell
python -m pip install -r requirements.txt
python run_web.py                # هذا الجهاز فقط
python run_web.py --lan          # متاح للجوالات على نفس الشبكة
python run_web.py --port 9000 --no-browser
```

يفتح الموقع على `http://localhost:8765`. التشغيل المحلي يفعّل اختبار السرعة إلى هذا الجهاز (loopback)، فالنتيجة تقيس المسار إليه وليس الإنترنت العام.

## اللغات (عربي / English)

الواجهات تدعم العربية (RTL، الافتراضية) والإنجليزية (LTR) عبر زر اللغة، أو `/lang/en` و`/lang/ar`، أو `?lang=en`. الاختيار يُحفظ في ملف تعريف الارتباط `lang`. النصوص في `i18n.py`.

## إعداد نشر القياس الفعلي

1. جهّز خادمًا عامًا مع HTTPS صالح.
2. ضع الخدمة خلف وكيل TLS مثل `Caddyfile.example`. عطّل الضغط والتخزين المؤقت على `/api/speed/*`.
3. صدّر `SMARTCARE_PUBLIC_ORIGIN=https://نطاقك` و`SMARTCARE_SPEED_ENABLED=1` و`SMARTCARE_CORS=https://نطاقك` و`SMARTCARE_DB` لمسار دائم. ملف `.env.example` إرشادي.
4. شغّل عبر `wsgi.py` / Gunicorn بعامل مناسب لبيئتك.

## الخصوصية والتجميع

- كلمات المرور: PBKDF2-HMAC-SHA256.
- لا تُنشر إحداثيات منزل دقيقة؛ التجميع على خلايا تقريبية من `quality.json`.
- النشر العام يشترط عتبات خصوصية (حسابات/عينات) قبل إظهار الخلية.
- مجلد `data/` مستثنى من Git.

## API (ملخص)

| المسار | الوصول |
|---|---|
| GET `/api/network-config` | عام |
| POST `/api/auth/register`, `/api/auth/login` | إنشاء حساب / جلسة |
| DELETE `/api/auth/session`, `/api/auth/account` | صاحب الحساب |
| POST `/api/speed/sessions` | مصادق + خادم مفعّل |
| POST `/api/network-tests` | قياس متسق |
| GET `/api/network-heatmap` | خلايا عامة بعد قمع العينات الحساسة |

## مصادر خارجية

- [سياسة بلاطات OpenStreetMap](https://operations.osmfoundation.org/policies/tiles/)
- [OWASP Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
