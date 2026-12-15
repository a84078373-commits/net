"""Arabic/English strings for the SmartCare website.

Arabic is the source language: templates and errors are written in Arabic and
looked up here for English. Missing entries fall back to the Arabic text.
"""
from __future__ import annotations

LANGS = ('ar', 'en')
DEFAULT_LANG = 'ar'
LANG_COOKIE = 'lang'
LANG_LABELS = {'ar': 'العربية', 'en': 'English'}
RTL_LANGS = frozenset({'ar'})

EN: dict[str, str] = {
    # Layout
    'SmartCare حائل — قياس سرعة الشبكة وخريطة جودة التغطية': 'SmartCare Hail — network speed test and coverage quality map',
    'SmartCare حائل': 'SmartCare Hail',
    'تخطي إلى المحتوى': 'Skip to content',
    'فتح القائمة': 'Open menu',
    'التنقل الرئيسي': 'Main navigation',
    'الرئيسية': 'Home',
    'فحص السرعة': 'Speed test',
    'الخريطة': 'Map',
    'الذكاء': 'AI',
    'الذكاء الاصطناعي': 'Artificial intelligence',
    'تحليل الشبكة': 'Network analysis',
    'القياسات': 'Measurements',
    'الإعدادات': 'Settings',
    'المساعدة': 'Help',
    'لوحة المدير': 'Admin panel',
    'لوحة التحكم': 'Dashboard',
    'خروج': 'Log out',
    'دخول': 'Log in',
    'مرحباً،': 'Hello,',
    'الإشعارات': 'Notifications',
    'لا إشعارات حالياً': 'No notifications right now',
    'منصة التحليل الذكي وجودة الشبكة': 'Intelligent analysis & network quality platform',
    'قياس فعلي عبر الخادم': 'Real server-side measurement',
    'SmartCare حائل • قياس فعلي عبر الخادم • ليس تطبيق stc الرسمي': 'SmartCare Hail • Real server-side measurement • Not the official stc app',

    # Dashboard home
    'إجمالي القياسات': 'Total measurements',
    'من قاعدة الخادم': 'From the server database',
    'جودة الشبكة (تقديري)': 'Network quality (estimate)',
    'جيد + متوسط': 'Good + moderate',
    'مواقع جيدة': 'Good locations',
    'تصنيف التحميل': 'Download classification',
    'مواقع ضعيفة': 'Weak locations',
    'ضعيفة / ضعيفة جدًا': 'Poor / very poor',
    'توزيع جودة التحميل': 'Download quality distribution',
    'مخطط توزيع الجودة': 'Quality distribution chart',
    'لا قياسات بعد — نفّذ فحص سرعة لملء اللوحة.': 'No measurements yet — run a speed test to fill the dashboard.',
    'خريطة جودة الشبكة': 'Network quality map',
    'الخريطة الحرارية للجودة': 'Network quality heat map',
    'طبقة حرارية حية من قياسات الخادم: المناطق الضعيفة تتوهج بالأحمر، والجيدة بالأخضر البارد.': 'A live heat layer from server measurements: weak areas glow red, good areas stay cool green.',
    'خلايا': 'Cells',
    'قياساتك': 'Your measurements',
    'تحميل': 'Download',
    'رفع': 'Upload',
    'بنق': 'Ping',
    'المؤشر': 'Metric',
    'الوضع': 'Mode',
    'حرارة الجودة': 'Quality heat',
    'كثافة العينات': 'Sample density',
    'توهج حراري': 'Heat glow',
    'قياساتي': 'My measurements',
    'خلفية داكنة': 'Dark basemap',
    'مقياس الحرارة': 'Heat scale',
    'أفضل': 'Better',
    'أضعف': 'Weaker',
    'أفضل / أبرد': 'Better / cooler',
    'أضعف / أسخن': 'Weaker / hotter',
    'أقل': 'Lower',
    'أعلى': 'Higher',
    'العمر': 'Age',
    'خريطة حرارية تفاعلية لجودة الشبكة': 'Interactive network quality heat map',
    'خريطة مصغّرة لجودة الشبكة': 'Mini network quality map',
    'اتجاه القياسات — آخر 7 أيام': 'Measurement trend — last 7 days',
    'مخطط اتجاه القياسات': 'Measurement trend chart',
    'ابدأ فحص سرعة الآن': 'Start a speed test now',
    'قياس فعلي عبر الخادم مع حفظ اختياري على الخريطة وتحليل ذكي.': 'A real server-side measurement with optional map save and AI analysis.',
    'مؤشرات الأداء': 'Performance indicators',
    'زمن الاستجابة': 'Latency',
    'سرعة الرفع': 'Upload speed',
    'سرعة التحميل': 'Download speed',
    'جاري التحقق…': 'Checking…',
    'عرض التفاصيل': 'View details',
    'لا مقارنة بعد': 'No prior comparison',
    'مقارنة بالأسبوع السابق': 'vs previous week',
    'تعذر تحميل اللوحة': 'Could not load the dashboard',
    'اختبار السرعة متاح': 'Speed test available',
    'اختبار السرعة غير متاح': 'Speed test unavailable',
    'الذكاء الاصطناعي جاهز': 'AI is ready',
    'الذكاء الاصطناعي غير مضبوط': 'AI is not configured',
    'لا خلايا منشورة بعد': 'No published cells yet',
    'العودة للوحة': 'Back to dashboard',
    'بدء فحص السرعة': 'Start speed test',
    'SmartCare يقيس سرعة الشبكة فعليًا عبر الخادم ويعرض جودة التغطية في خلايا جغرافية تقريبية — بدون اختراع أرقام.': 'SmartCare measures network speed for real through the server and shows coverage quality in approximate geographic cells — without inventing numbers.',
    'ينقل بيانات حقيقية من وإلى الخادم. النتيجة تُحفظ في حسابك ويمكن مشاركتها على الخريطة إن سمحت بالموقع.': 'Transfers real data to and from the server. The result is saved to your account and can be shared on the map if you allow location.',
    'الخريطة تعرض خلايا مجمّعة بعد ضوابط الخصوصية (عدة حسابات وحد أدنى للعينات). قياساتك الشخصية تظهر لك حتى لو كانت عينة واحدة.': 'The map shows aggregated cells after privacy controls (multiple accounts and a sample minimum). Your personal measurements stay visible to you even with a single sample.',
    'يستخدم مفتاح Gemini الذي يحفظه المدير مرة واحدة في الخادم لتحليل وصفي — وليس قياسًا بديلاً.': 'Uses the OpenAI key the admin saves once on the server for descriptive analysis — not a substitute measurement.',
    'يستخدم مفتاح OpenAI الذي يحفظه المدير مرة واحدة في الخادم لتحليل وصفي — وليس قياسًا بديلاً.': 'Uses the OpenAI key the admin saves once on the server for descriptive analysis — not a substitute measurement.',
    'لا نخزّن إحداثيات منزل دقيقة؛ المشاركة تُقرَّب إلى خلية. يمكنك حذف قياساتك أو حسابك من واجهات الحساب/المدير عند توفر الصلاحية.': 'We do not store precise home coordinates; sharing is quantized to a cell. You can delete your measurements or account from the account/admin screens when permitted.',
    'اللغة': 'Language',
    'بدّل العربية/English من أعلى الصفحة. الاختيار يُحفظ في المتصفح.': 'Switch Arabic/English from the top of the page. Your choice is saved in the browser.',
    'الخصوصية': 'Privacy',

    # Legacy home strings (kept for fallbacks)
    'مرحبا بكم في stc': 'Welcome to stc',
    'قياس سرعة الشبكة وخريطة جودة التغطية لحائل — نفس الخدمة التي يستخدمها التطبيق.': 'Network speed tests and a coverage quality map for Hail — the same service the app uses.',
    'بحث': 'Search',
    'ما الذي تبحث عنه؟': 'What are you looking for?',
    'الانتقال لفحص السرعة': 'Go to speed test',
    'استكشف منتجاتنا': 'Explore our products',
    'حول رقمك إلى stc': 'Switch your number to stc',
    'شريحة جوال وإنترنت': 'Mobile & internet SIM',
    'انضم إلى stc': 'Join stc',
    'الإنترنت المنزلي / ابدأ فحص السرعة': 'Home internet / Start a speed test',
    'إجراءات سريعة': 'Quick actions',
    'قياس فعلي': 'Real measurement',
    'خريطة الجودة': 'Quality map',
    'خلايا حائل': 'Hail cells',
    'تحليل Gemini': 'ChatGPT analysis',
    'تحليل ChatGPT': 'ChatGPT analysis',
    'الحساب': 'Account',
    'دخول / تسجيل': 'Log in / Sign up',
    'تحكم كامل': 'Full control',

    # Login
    'إنشاء حساب': 'Create account',
    'تسجيل الدخول': 'Log in',
    'الحساب يُحفظ في قاعدة بيانات الخادم. بعد الإنشاء استخدم الرقم وكلمة المرور فقط للدخول.': 'Your account is stored in the server database. After signing up, log in with your phone number and password only.',
    'الدخول برقم الجوال وكلمة المرور فقط — بدون اسم. تبقى الجلسة حتى تسجيل الخروج.': 'Log in with your phone number and password only — no name needed. You stay signed in until you log out.',
    'الاسم الأول': 'First name',
    'الاسم الثاني': 'Second name',
    'اسم العائلة': 'Family name',
    'الجنس': 'Gender',
    'ذكر': 'Male',
    'أنثى': 'Female',
    'رقم الجوال': 'Phone number',
    'كلمة المرور': 'Password',
    'لديك حساب؟ إظهار نموذج الدخول': 'Have an account? Show the login form',
    'مستخدم جديد؟ إظهار حقول إنشاء الحساب': 'New user? Show the sign-up fields',

    # Speed test
    'فحص سرعة الشبكة': 'Network speed test',
    'قياس حقيقي عبر الخادم — بعد الانتهاء يُحفظ على الخريطة (إن سمحت بالموقع) ويُحلَّل بالذكاء الاصطناعي.': 'A real measurement through the server — when finished it is saved to the map (if you allow location) and analyzed by AI.',
    'اختبار الإنترنت غير متاح حاليًا على الخادم.': 'The internet test is not available on the server right now.',
    'مشاركة الموقع لرسم القياس على الخريطة': 'Share my location to plot the result on the map',
    'بدء الفحص': 'Start test',
    'فتح الخريطة': 'Open map',
    'جاهز': 'Ready',
    'تحميل Mbps': 'Download Mbps',
    'رفع Mbps': 'Upload Mbps',
    'بنق ms': 'Ping ms',
    'تحليل الذكاء الاصطناعي': 'AI analysis',
    'فشل الطلب': 'Request failed',
    'جارٍ الفحص…': 'Testing…',
    'بدء الجلسة…': 'Starting session…',
    'قياس البنق…': 'Measuring ping…',
    'تحميل…': 'Downloading…',
    'رفع…': 'Uploading…',
    'تحديد الموقع للخريطة…': 'Getting location for the map…',
    'تم تحديد الموقع': 'Location acquired',
    'حفظ النتيجة…': 'Saving result…',
    'الاتصال أسرع من أن يُقاس بدقة ضمن حد البيانات؛ النتيجة غير حاسمة ولم تُحفظ.': 'The connection is too fast to measure accurately within the data limit; the result is inconclusive and was not saved.',
    'تم الرسم على الخريطة (خلية {cell}). افتح الخريطة لرؤيته في طبقة قياساتك.': 'Plotted on the map (cell {cell}). Open the map to see it in your measurements layer.',
    'تم الرسم على الخريطة (خلية {cell}).': 'Plotted on the map (cell {cell}).',
    'افتح طبقة قياساتك': 'Open your measurements layer',
    'تم الحفظ على الخادم ورُسم على الخريطة': 'Saved on the server and plotted on the map',
    'تم الحفظ بدون موقع — اسمح بإذن الموقع ثم أعد الفحص للرسم على الخريطة.': 'Saved without location — allow location access and test again to plot it on the map.',
    'تم الحفظ بدون موقع': 'Saved without location',
    'دقة الموقع ضعيفة (~{meters} م) فلم يُرسم على الخريطة، لكن القياس محفوظ. فعّل GPS في مكان مفتوح وأعد الفحص.': 'Location accuracy is too low (~{meters} m), so it was not plotted, but the measurement is saved. Turn on GPS in an open area and test again.',
    'دقة الموقع ضعيفة (~{meters} م). فعّل GPS في مكان مفتوح ثم أعد الفحص، أو ألغِ مشاركة الموقع.': 'Location accuracy is too low (~{meters} m). Turn on GPS outdoors and retry, or turn off location sharing.',
    'تم الحفظ (بدون خلية)': 'Saved (no cell)',
    'تم الحفظ بدون مشاركة موقع. فعّل الخيار أعلاه للرسم على الخريطة.': 'Saved without sharing location. Enable the option above to plot it on the map.',
    'تم الحفظ على الخادم': 'Saved on the server',
    'يلزم إذن الموقع لرسم القياس على الخريطة.': 'Location permission is required to plot the measurement on the map.',
    'دقة الموقع غير كافية للخريطة.': 'Location accuracy is not good enough for the map.',
    'المتصفح رفض إذن الموقع. من أيقونة القفل بجانب الرابط اسمح بالموقع ثم أعد الفحص.': 'The browser denied location access. Use the lock icon by the address bar, allow location, then test again.',
    'انتهت مهلة تحديد الموقع. تأكد من تفعيل GPS/الموقع وأعد الفحص.': 'Locating timed out. Make sure GPS/location is on, then test again.',
    'تعذر الحصول على الموقع. اسمح بالإذن من المتصفح وأعد الفحص.': 'Could not get your location. Allow permission in the browser and test again.',
    'يمكنك إلغاء «مشاركة الموقع» للمتابعة بدون خريطة.': 'You can uncheck “Share location” to continue without the map.',
    'قياساتك ظاهرة لك فقط. الطبقة العامة تحتاج عدة حسابات وعينات قبل النشر.': 'Your measurements are visible only to you. The public layer needs multiple accounts and samples before publishing.',
    'جارٍ التحليل الذكي…': 'Running AI analysis…',
    'جارٍ التحليل…': 'Analyzing…',
    'حلّل نتيجة فحص سرعة شبكة للمستخدم في حائل/الموقع الحالي:': "Analyze this user's network speed test result in Hail / their current location:",
    '- التحميل: {value} Mbps': '- Download: {value} Mbps',
    '- الرفع: {value} Mbps': '- Upload: {value} Mbps',
    '- البنق: {value} ms': '- Ping: {value} ms',
    '- رُسم على خلية: {cell}': '- Plotted on cell: {cell}',
    '- لم تُشارك إحداثيات على الخريطة': '- No coordinates were shared on the map',
    'اذكر تقييمًا مختصرًا وجودة الاستخدام اليومي ونصيحة واحدة عملية.': 'Give a short assessment, the everyday usage quality, and one practical tip.',
    'لا توجد نتيجة': 'No result',
    'اكتمل: حفظ + خريطة + تحليل ذكي': 'Done: saved + map + AI analysis',
    'اكتمل: حفظ + تحليل ذكي': 'Done: saved + AI analysis',
    'تعذر التحليل الذكي: ': 'AI analysis failed: ',
    '(تأكد أن المدير حفظ مفتاح Gemini في لوحة الإدارة)': '(Make sure the admin saved an OpenAI key in the admin panel)',
    '(تأكد أن المدير حفظ مفتاح OpenAI في لوحة الإدارة)': '(Make sure the admin saved an OpenAI key in the admin panel)',

    # Map
    'خريطة جودة الشبكة': 'Network quality map',
    'الافتراضي: حدود حائل. يمكنك التحرك لأي مدينة أو دولة، أو استخدام موقعك الحالي للتجربة.': 'Default view: Hail. You can move to any city or country, or use your current location to try it.',
    'خلايا الجودة تُحمَّل حسب المنطقة الظاهرة على الشاشة.': 'Quality cells load for the area visible on screen.',
    'أدوات الخريطة': 'Map tools',
    'العودة لحائل': 'Back to Hail',
    'موقعي الحالي': 'My location',
    'خريطة تفاعلية لجودة الشبكة': 'Interactive network quality map',
    'جيدة': 'Good',
    'متوسطة': 'Moderate',
    'ضعيفة': 'Poor',
    'ضعيفة جدًا': 'Very poor',
    'عينات غير كافية': 'Not enough samples',
    'بيانات قديمة': 'Stale data',
    'جاهزة': 'Ready',
    'شخصية': 'Personal',
    'حدود حائل الافتراضية': 'Default Hail boundary',
    'الحالة:': 'Status:',
    'عينات:': 'Samples:',
    'قياسك الشخصي': 'Your measurement',
    'قياساتك': 'Your measurements',
    'لا خلايا في هذه المنطقة بعد — نفّذ فحص سرعة مع مشاركة الموقع.': 'No cells in this area yet — run a speed test with location sharing.',
    'تعذر تحميل الخلايا: ': 'Could not load cells: ',
    'المتصفح لا يدعم تحديد الموقع': 'Your browser does not support geolocation',
    'موقعك الحالي': 'Your current location',
    'تعذر الحصول على الموقع؛ اسمح بالإذن من المتصفح': 'Could not get your location; allow permission in the browser',

    # AI
    'مساعد التحليل الذكي': 'AI analysis assistant',
    'يستخدم مفتاح Gemini الذي حفظه المدير في قاعدة بيانات الخادم — مرة واحدة للجميع (ويب + تطبيق).': 'Uses the OpenAI key the admin saved in the server database — once for everyone (web + app).',
    'يستخدم مفتاح OpenAI الذي حفظه المدير في قاعدة بيانات الخادم — مرة واحدة للجميع (ويب + تطبيق).': 'Uses the OpenAI key the admin saved in the server database — once for everyone (web + app).',
    'الخدمة غير مفعّلة بعد. يحتاج المدير حفظ مفتاح Gemini من لوحة الإدارة.': 'The service is not enabled yet. The admin needs to save an OpenAI key from the admin panel.',
    'الخدمة غير مفعّلة بعد. يحتاج المدير حفظ مفتاح OpenAI من لوحة الإدارة.': 'The service is not enabled yet. The admin needs to save an OpenAI key from the admin panel.',
    'الذكاء الاصطناعي جاهز على الخادم': 'AI is ready on the server',
    'صف مشكلة الشبكة أو الصق ملخص قياس': 'Describe the network problem or paste a measurement summary',
    'صف مشكلة الشبكة أو الصق ملخص قياس لتحليل وصفي عبر مفتاح Gemini على الخادم.': 'Describe the network problem or paste a measurement summary for descriptive analysis via the OpenAI key on the server.',
    'صف مشكلة الشبكة أو الصق ملخص قياس لتحليل وصفي عبر مفتاح OpenAI على الخادم.': 'Describe the network problem or paste a measurement summary for descriptive analysis via the OpenAI key on the server.',
    'مثال: التحميل ضعيف مساءً على 5G في حي النقرة': 'Example: download is slow in the evening on 5G in Al-Naqrah',
    'حلّل الآن': 'Analyze now',
    'اكتب وصفًا أطول قليلاً': 'Please write a slightly longer description',
    'فشل التحليل': 'Analysis failed',

    # Admin
    'لوحة تحكم المدير': 'Admin dashboard',
    'أقسام لوحة المدير': 'Admin dashboard sections',
    'نظرة عامة': 'Overview',
    'المستخدمون': 'Users',
    'القياسات': 'Measurements',
    'الذكاء والضبط': 'AI & settings',
    'ChatGPT والضبط': 'ChatGPT & settings',
    'مزود التحليل الذكي': 'Smart analysis provider',
    'اختر ChatGPT أو Gemini، ثم الصق مفتاح الربط. يُحفظ في الخادم ويُستخدم تلقائيًا للويب والتطبيق.':
        'Choose ChatGPT or Gemini, then paste the API key. It is saved on the server and used automatically for web and app.',
    'اختر المزود': 'Choose provider',
    'احفظ مفتاح Gemini مرة واحدة هنا. يُخزَّن في قاعدة بيانات الخادم ويُستخدم تلقائيًا لكل المستخدمين في الويب والتطبيق عبر صفحة/شاشة الذكاء — بدون إعادة إدخال.': 'Save the Gemini key here once. It is stored in the server database and used automatically for all users on the web and in the app via the AI page/screen — no need to enter it again.',
    'احفظ مفتاح OpenAI (ChatGPT) مرة واحدة هنا. يُخزَّن في قاعدة بيانات الخادم ويُستخدم تلقائيًا لكل المستخدمين في الويب والتطبيق عبر صفحة/شاشة الذكاء — بدون إعادة إدخال.': 'Save the OpenAI (ChatGPT) key here once. It is stored in the server database and used automatically for all users on the web and in the app via the AI page/screen — no need to enter it again.',
    'مفتاح Gemini (للخادم بالكامل)': 'Gemini key (server-wide)',
    'مفتاح Gemini': 'Gemini key',
    'مفتاح OpenAI / ChatGPT (للخادم بالكامل)': 'OpenAI key (server-wide)',
    'مفتاح ChatGPT (OpenAI)': 'ChatGPT (OpenAI) key',
    'مفتاح ChatGPT / OpenAI': 'ChatGPT / OpenAI key',
    'مفتاح ChatGPT / OpenAI (للخادم بالكامل)': 'ChatGPT / OpenAI key (server-wide)',
    'الصق مفتاح OpenAI (يبدأ بـ sk-) ثم احفظ.': 'Paste an OpenAI key (starts with sk-) then save.',
    'الصق مفتاح Gemini ثم احفظ.': 'Paste a Gemini key then save.',
    'حفظ المزود والمفتاح': 'Save provider and key',
    'المزود الحالي': 'Current provider',
    'المزود': 'Provider',
    'الذكاء': 'AI',
    'تم حفظ مزود ChatGPT والمفتاح': 'ChatGPT provider and key saved',
    'تم حفظ مزود Gemini والمفتاح': 'Gemini provider and key saved',
    'تم اختيار مزود ChatGPT': 'ChatGPT provider selected',
    'تم اختيار مزود Gemini': 'Gemini provider selected',
    'تم حفظ مفتاح ChatGPT؛ يُستخدم لجميع مستخدمي الويب والتطبيق':
        'ChatGPT key saved; it is used for all web and app users',
    'أُعيد مفتاح ChatGPT الافتراضي للخادم': 'The default ChatGPT server key was restored',
    'تم حفظ مفتاح Gemini؛ يُستخدم لجميع مستخدمي الويب والتطبيق':
        'Gemini key saved; it is used for all web and app users',
    'تم مسح مفتاح Gemini من الخادم': 'Gemini key cleared from the server',
    'مزود الذكاء غير صالح؛ اختر openai أو gemini':
        'Invalid AI provider; choose openai or gemini',
    'الصق مفتاح OpenAI ثم اضغط حفظ. لا يُستخدم Gemini بعد الآن.': 'Paste an OpenAI key then press save. Gemini is no longer used.',
    'حفظ مفتاح ChatGPT': 'Save ChatGPT key',
    'اتركه فارغًا لإعادة الافتراضي، أو الصق مفتاحًا جديدًا': 'Leave empty to restore the default, or paste a new key',
    'يوجد مفتاح افتراضي جاهز؛ احفظ مفتاحًا جديدًا لاستبداله، أو احفظ حقلًا فارغًا للرجوع للافتراضي.': 'A default key is already set; save a new key to replace it, or save an empty field to go back to the default.',
    'حفظ في قاعدة البيانات': 'Save to database',
    'تجربة تحليل (نفس المفتاح المحفوظ للجميع)': 'Try an analysis (same saved key for everyone)',
    'صف مشكلة شبكة مثل: ضعف التحميل مساءً في وسط حائل': 'Describe a network issue, e.g. slow downloads in the evening in central Hail',
    'خطأ {code}': 'Error {code}',
    'مستخدمون': 'Users',
    'مدراء': 'Admins',
    'قياسات': 'Measurements',
    'على الخريطة': 'On the map',
    'متوسط': 'Average',
    'بنق': 'Ping',
    'مضبوط': 'Configured',
    'غير مضبوط': 'Not configured',
    'مفعّل': 'Enabled',
    'متوقف': 'Disabled',
    'قاعدة البيانات:': 'Database:',
    'تخزين دائم ✓': 'Persistent storage ✓',
    'تخزين مؤقت ✗': 'Temporary storage ✗',
    '{count} حساب محفوظ في قاعدة البيانات • الجلسة حتى تسجيل الخروج': '{count} accounts stored in the database • sessions last until logout',
    '{count} قياس': '{count} tests',
    'مدير': 'Admin',
    'أُنشئ:': 'Created:',
    'حذف': 'Delete',
    'لا مستخدمين': 'No users',
    'لا قياسات': 'No measurements',
    'إخلاء كل القياسات والمواقع': 'Clear all measurements and locations',
    'يحذف الفحوصات المحفوظة والبلاغات واشتراكات التنبيه من الجدول':
        'Deletes saved tests, complaints, and alert subscriptions from the table',
    'تأكيد إخلاء كل القياسات والمواقع المحفوظة؟ لا يمكن التراجع.':
        'Clear all saved measurements and locations? This cannot be undone.',
    'تم الإخلاء: {meas} قياس، {comp} بلاغ، {subs} اشتراك.':
        'Cleared: {meas} measurements, {comp} complaints, {subs} subscriptions.',
    'تعذر قراءة إحداثيات الموقع؛ أعد تفعيل GPS ثم حاول مرة أخرى':
        'Could not read location coordinates; re-enable GPS and try again',
    'العدد يجب أن يكون بين 1 و 2000': 'Count must be between 1 and 2000',
    'إضافة 200 فحص في حائل': 'Add 200 Hail tests',
    'تمت إضافة {n} فحص داخل حائل.': 'Added {n} tests inside Hail.',
    'الموقع تقريبي من الشبكة وليس GPS. فعّل الموقع الدقيق على الجوال وفي مكان مفتوح ثم أعد الفحص.':
        'Location is a coarse network estimate, not GPS. Enable precise location on your phone outdoors and retry.',
    'يلزم GPS دقيق لرسم موقعك الحقيقي على الخريطة.':
        'Precise GPS is required to plot your real location on the map.',
    'رسم نقطة قياس السرعة من GPS الجهاز (بدون موقع الشبكة)':
        'Plot speed-test point from device GPS (not network location)',
    'عند التفعيل يُحدَّد موقع جهازك فقط (±50م أو أدق) ويُرسم مكان فحص السرعة على الخريطة.':
        'When enabled, only your device location (±50m or better) is used and the speed-test place is drawn on the map.',
    'جاري تحديد موقعك من الجهاز…': 'Finding your device location…',
    'انتهت مهلة GPS. اخرج لمكان مفتوح وفعّل الموقع الدقيق ثم أعد الفحص.':
        'GPS timed out. Go outdoors, enable precise location, then retry.',
    'ظهر موقع شبكة تقريبي وليس GPS الجهاز. ألغِ الاعتماد على الشبكة: فعّل الموقع الدقيق/GPS على الجوال وفي مكان مفتوح.':
        'Got a coarse network location, not device GPS. Enable precise/GPS location on your phone outdoors.',
    'يلزم موقع الجهاز (GPS) فقط — لا يُقبل موقع الشبكة.':
        'Device GPS only is required — network location is not accepted.',
    'يلزم موقع الجهاز (GPS) فقط — لا يُقبل موقع الشبكة. فعّل الموقع الدقيق وأعد الفحص.':
        'Device GPS only is required — network location is not accepted. Enable precise location and retry.',
    'تم تحديد موقعك': 'Your location was found',
    'مصدر الموقع: GPS الجهاز': 'Location source: device GPS',
    'تم تحديد موقعك من الجهاز (GPS) — اضغط لفتح الخريطة عند نقطتك الحقيقية':
        'Your device location was found — tap to open the map at your real point',
    'موقعك الحالي — افتح على الخريطة': 'Your current location — open on the map',
    'تم التحليل — اضغط «موقعك الحالي» لفتح الخريطة':
        'Analysis done — tap “Your current location” to open the map',
    'نقطة قياس السرعة على الخريطة (GPS الجهاز)':
        'Speed-test point on the map (device GPS)',
    'موقع قياس السرعة (GPS الجهاز)': 'Speed-test location (device GPS)',
    'رُسم من أين قِيس الفحص — بدون موقع الشبكة':
        'Plotted from where the test was measured — not network location',
    'تم الحفظ ورُسم موقع الجهاز على الخريطة':
        'Saved and device location plotted on the map',
    'المفتاح الحالي: ': 'Current key: ',
    'لا يوجد مفتاح محفوظ': 'No key saved',
    'حذف المستخدم؟': 'Delete this user?',
    'الصق مفتاح Gemini ثم احفظ': 'Paste an OpenAI key, then save',
    'الصق مفتاح OpenAI ثم احفظ': 'Paste an OpenAI key, then save',
    'تم حفظ مفتاح Gemini': 'OpenAI key saved',
    'تم حفظ مفتاح OpenAI': 'OpenAI key saved',
    'اكتب نص التحليل أولًا (مثال: ضعف التحميل في حي النقرة)': 'Write the analysis text first (e.g. slow downloads in Al-Naqrah)',
    'غير مصرح': 'Not authorized',
    'لوحة المدير للمسؤولين فقط': 'The admin panel is for administrators only',
    'سجّل الدخول بحساب المدير 0530569197.': 'Log in with the admin account 0530569197.',
    'تسجيل دخول المدير': 'Admin login',

    # Server messages
    'خطأ': 'Error',
    'طلبات كثيرة؛ حاول لاحقًا': 'Too many requests; try again later',
    'انتهت الجلسة؛ سجّل الدخول مجددًا': 'Session expired; please log in again',
    'يلزم تسجيل الدخول بالخادم': 'You need to log in',
    'هذه الصفحة للمدير فقط': 'This page is for the admin only',
    'حقول غير صالحة؛ أدخل رقم الجوال وكلمة المرور': 'Invalid fields; enter your phone number and password',
    'رقم الجوال يجب أن يكون 05xxxxxxxx': 'Phone number must be 5xxxxxxxx',
    'رقم الجوال يجب أن يكون 5xxxxxxxx': 'Phone number must be 5xxxxxxxx',
    'كلمة المرور من 6 إلى 128 حرفًا': 'Password must be 6 to 128 characters',
    'حقول غير صالحة في الطلب': 'Invalid fields in the request',
    '{label} غير صالح': '{label} is invalid',
    'أدخل {label} بحروف عربية أو إنجليزية (حتى 40 حرفًا)': 'Enter {label} using Arabic or English letters (up to 40 characters)',
    'اختر الجنس: ذكر أو أنثى': 'Choose a gender: male or female',
    'الاسم الكامل طويل جدًا': 'The full name is too long',
    'حقول غير صالحة': 'Invalid fields',
    'جلسة قياس غير صالحة أو منتهية': 'Invalid or expired test session',
    'الفترة أو الحدود أو الفلاتر غير صالحة': 'Invalid time range, bounds, or filters',
    'فلتر غير مدعوم؛ بيانات شركة الاتصالات غير متاحة': 'Unsupported filter; carrier data is not available',
    'لم يضبط المدير مفتاح Gemini بعد؛ احفظه مرة واحدة من لوحة الإدارة': 'The admin has not set an OpenAI key yet; save it once from the admin panel',
    'لم يضبط المدير مفتاح OpenAI بعد؛ احفظه مرة واحدة من لوحة الإدارة': 'The admin has not set an OpenAI key yet; save it once from the admin panel',
    'تعذر الاتصال بخدمة Gemini': 'Could not reach the OpenAI service',
    'تعذر الاتصال بخدمة OpenAI': 'Could not reach the OpenAI service',
    'مفتاح Gemini مرفوض أو غير صالح': 'The OpenAI key was rejected or is invalid',
    'مفتاح OpenAI مرفوض أو غير صالح': 'The OpenAI key was rejected or is invalid',
    'رفض Gemini: {error}': 'OpenAI refused: {error}',
    'رفض OpenAI: {error}': 'OpenAI refused: {error}',
    'لا يوجد نموذج Gemini متاح لهذا المفتاح': 'No OpenAI model is available for this key',
    'استجابة Gemini غير صالحة': 'Invalid response from OpenAI',
    'استجابة OpenAI غير صالحة': 'Invalid response from OpenAI',
    'لم يُضبط خادم قياس عام عبر HTTPS؛ اختبار الإنترنت غير متاح': 'No public HTTPS test server is configured; the internet test is unavailable',
    'المدير لم يحفظ مفتاح Gemini في الخادم بعد': 'The admin has not saved an OpenAI key on the server yet',
    'المدير لم يحفظ مفتاح OpenAI في الخادم بعد': 'The admin has not saved an OpenAI key on the server yet',
    'لا يوجد مصدر موثوق لتحديد شركة الاتصالات؛ لا يتم تخمينها': 'There is no reliable source for the carrier; it is never guessed',
    'هذا الرقم مسجّل مسبقًا؛ سجّل الدخول بالرقم وكلمة المرور': 'This number is already registered; log in with your number and password',
    'رقم الجوال أو كلمة المرور غير صحيحة': 'Incorrect phone number or password',
    'اختبار الإنترنت غير متاح حتى إعداد خادم عام مناسب': 'The internet test is unavailable until a suitable public server is set up',
    'حجم غير صالح': 'Invalid size',
    'انتهت ميزانية التنزيل': 'Download budget exhausted',
    'لا تقبل بيانات قياس مضغوطة': 'Compressed test data is not accepted',
    'حجم رفع غير مسموح': 'Upload size not allowed',
    'عينة رفع صغيرة جدًا': 'Upload sample is too small',
    'انتهت ميزانية الرفع': 'Upload budget exhausted',
    'حقول غير صالحة؛ تحقق من القياسات والإحداثيات والقيم المطلوبة': 'Invalid fields; check the measurements, coordinates, and required values',
    'نتيجة بلا جلسة نقل بيانات موثقة': 'Result has no verified data-transfer session',
    'لا تتطابق النتيجة مع نقل البيانات على الخادم': 'The result does not match the data transferred on the server',
    'معدل النقل لا يطابق الحجم والمدة': 'The transfer rate does not match the size and duration',
    'توقيت القياس غير صالح': 'Invalid measurement timing',
    'مشاركة الخريطة تحتاج موافقة وموقعًا ودقة معلومين': 'Sharing on the map requires consent, a location, and a known accuracy',
    'دقة الموقع غير كافية لتصنيف خلية؛ يمكنك الحفظ دون مشاركة': 'Location accuracy is not enough to assign a cell; you can save without sharing',
    'لا ترسل موقعًا دون الموافقة على المشاركة': 'Do not send a location without agreeing to share it',
    'نوع الاتصال يحتاج مصدر واجهة الجهاز': 'The connection type requires the device interface as its source',
    'تم تسجيل نتيجة لهذه الخلية خلال الساعة؛ لا تُكرر المساهمات': 'A result for this cell was already recorded this hour; contributions are not duplicated',
    'لا توجد بيانات منشورة كافية لهذه الخلية': 'Not enough published data for this cell',
    'حدود غير صالحة': 'Invalid limits',
    'قاعدة البيانات على تخزين مؤقت — ارفع الخدمة لخطة Starter مع قرص /var/data حتى لا تُمسح الحسابات عند كل نشر': 'The database is on temporary storage — upgrade the service to the Starter plan with a /var/data disk so accounts are not wiped on every deploy',
    'المفاتيح محفوظة على قرص دائم — تبقى بعد رفع GitHub':
        'Keys are stored on a persistent disk — they survive GitHub deploys',
    'تم الحفظ، لكن التخزين غير دائم على Render — أضف قرص /var/data حتى لا تُمسح المفاتيح عند كل نشر':
        'Saved, but storage is not persistent on Render — add a /var/data disk so keys are not wiped on each deploy',
    'بعد الحفظ تبقى المفاتيح وبيانات واتساب على قرص الخادم الدائم، فلا تحتاج إدخالها بعد كل رفع على GitHub.':
        'After saving, ChatGPT/Gemini keys and WhatsApp settings stay on the server persistent disk, so you do not re-enter them after every GitHub deploy.',
    'تعذر قراءة JSON في الطلب': 'Could not read the JSON in the request',
    'مفتاح Gemini غير صالح أو أطول من المسموح': 'The OpenAI key is invalid or too long',
    'مفتاح OpenAI غير صالح أو أطول من المسموح': 'The OpenAI key is invalid or too long',
    'تم حفظ مفتاح المدير؛ يُستخدم لجميع مستخدمي الويب والتطبيق': 'Admin key saved; it is used for all web and app users',
    'أُعيد المفتاح الافتراضي للخادم': 'The server default key was restored',
    'نص التحليل يجب أن يكون نصًا': 'The analysis text must be a string',
    'اكتب وصفًا للتحليل (3 أحرف على الأقل)': 'Write a description to analyze (at least 3 characters)',
    'نص التحليل طويل جدًا (الحد 4000 حرف)': 'The analysis text is too long (limit 4000 characters)',
    'لا يمكن حذف حساب المدير الحالي من هنا': 'The current admin account cannot be deleted here',
    'المستخدم غير موجود': 'User not found',
    'لا يُحذف حساب مدير آخر من الواجهة': 'Another admin account cannot be deleted from the panel',
    'القياس غير موجود': 'Measurement not found',

    # Predictive outage radar
    'رادار الأعطال': 'Outage radar',
    'رادار الأعطال الاستباقي': 'Predictive outage radar',
    'إنذار مبكر عند ارتفاع الشكاوى وتدهور القياس معًا مقارنة بالمعتاد لنفس الوقت.':
        'Early warning when complaints rise and measurements degrade together versus the usual pattern for the same time.',
    'فتح على الخريطة': 'Open on map',
    'لا إنذارات حاليًا — الرادار يراقب الشكاوى والقياسات.':
        'No alerts right now — the radar is watching complaints and measurements.',
    'تدهور الشبكة خلال 24 ساعة': 'Network degradation over 24 hours',
    'شريط زمني لمؤشر خطر الأعطال': 'Outage risk index timeline',
    'إنذارات مبكرة': 'Early alerts',
    'مؤشر الخطر': 'Risk index',
    'الأولوية': 'Priority',
    'حرج': 'Critical',
    'مرتفع': 'High',
    'مراقبة': 'Watch',
    'معلومة': 'Info',
    'مستقر': 'Stable',
    'النتيجة ضعيفة — يمكنك تبليغ رادار الأعطال لدعم الإنذار المبكر في حيّك.':
        'The result is weak — you can report it to the outage radar to support early warning in your area.',
    'بلّغ عن عطل / ضعف': 'Report an outage / weakness',
    'جارٍ إرسال البلاغ…': 'Sending report…',
    'تم تسجيل البلاغ في رادار الأعطال.': 'Report logged in the outage radar.',
    'القياس قوي — لا حاجة لبلاغ ضعف على هذه النتيجة.':
        'This measurement is strong — no weak-network complaint is needed.',
    'بلاغ تلقائي بعد فحص سرعة: ↓{dl} ↑{ul} بنق {pg}':
        'Auto report after speed test: ↓{dl} ↑{ul} ping {pg}',
    'يقارن الشكاوى والقياسات الحالية بالمعتاد لنفس الحي ونفس الوقت. إذا ارتفع الاثنان معًا يظهر إنذار مبكر على الخريطة ولوحة الأولويات.':
        'Compares current complaints and measurements with the usual pattern for the same area and time. When both rise together, an early alert appears on the map and priority board.',

    # Roles & product trio
    'للفني': 'For technicians',
    'للمدير': 'For managers',
    'للمدير ومهندس التخطيط': 'For managers & planning engineers',
    'للعميل': 'For customers',
    'للتحليل': 'For analysis',
    'قدرات المنصة': 'Platform capabilities',
    'إنذار مبكر وترتيب الأحياء حسب الأولوية.': 'Early alerts and neighborhood priority ranking.',
    'حاكِ تعطل برج أو إضافة موقع قبل التنفيذ.': 'Simulate a tower outage or a new site before rollout.',
    'هل المشكلة من الشبكة أم جهازك؟ مع تنبيه وخطوات.': 'Is it the network or your device? With alerts and steps.',
    'الخريطة الحرارية': 'Heat map',
    'طبقة حية لجودة التغطية في حائل.': 'A live coverage-quality layer for Hail.',
    'لوحة الفني': 'Technician board',
    'التوأم الرقمي': 'Digital twin',
    'التوأم الرقمي للشبكة': 'Network digital twin',
    'أدِر الهاتف لعرض أوضح': 'Rotate your phone for a larger view',
    '8 أحرف على الأقل': '8+ characters',
    'حرف كبير واحد': 'Uppercase letter',
    'رقم واحد': 'Number',
    'رمز واحد': 'Symbol',
    'كلمة المرور يجب أن تكون 8 أحرف على الأقل وتشمل حرفًا كبيرًا ورقمًا ورمزًا':
        'Password must be at least 8 characters and include an uppercase letter, a number, and a symbol',
    'حالة شبكتي': 'My network status',
    'فحص الموقع، قياس السرعة، وتحليل ذكي في مكان واحد: هل المشكلة من الشبكة أم من جهازك؟':
        'Location check, speed test, and smart analysis in one place: is the issue the network or your device?',
    'تشخيص موقعي': 'Location diagnosis',
    'افتح حالة شبكتي': 'Open my network status',
    'فحص الموقع والسرعة والتحليل الذكي في صفحة واحدة.':
        'Location check, speed test, and smart analysis on one page.',
    'سجّل الدخول لتشغيل فحص السرعة.': 'Sign in to run a speed test.',
    'سجّل الدخول لاستخدام التحليل الذكي.': 'Sign in to use smart analysis.',
    'تحليل نتيجة الفحص': 'Speed-test analysis',
    'عرض التحليل الكامل': 'View full analysis',
    'تحليل ذكي': 'Smart analysis',
    'نتيجة التحليل': 'Analysis result',
    'تم': 'Done',
    'تحليل فحص السرعة': 'Speed-test analysis',
    'تقرير ذكي مبني على قياسك الحقيقي عبر الخادم':
        'A smart report based on your real server-side measurement',
    'بعد الفحص': 'After the test',
    'اكتمل التحليل': 'Analysis complete',
    'تعذر التحليل': 'Analysis failed',
    'نجهّز تقريرًا مرتبًا من نتيجة فحصك': 'Preparing a clear report from your test result',
    'تعذر التحليل الذكي': 'Smart analysis failed',
    'ملاحظة': 'Note',
    'التقييم العام': 'Overall rating',
    'الاستخدام اليومي': 'Daily use',
    'التشخيص المحتمل': 'Likely diagnosis',
    'نصيحة عملية': 'Practical tip',
    'حكم واضح: ممتاز أو جيد أو متوسط أو ضعيف، مع جملة واحدة.':
        'A clear rating: excellent, good, fair, or weak, plus one sentence.',
    'كيف تناسب النتيجة التصفح / المكالمات / الفيديو / الألعاب.':
        'How the result fits browsing / calls / video / gaming.',
    'هل الأرجح الشبكة أم الجهاز أم الموقع؟ بجمل قصيرة.':
        'Is it more likely the network, the device, or the location? In short lines.',
    'نصيحة واحدة واضحة يمكن تنفيذها الآن.': 'One clear tip you can apply now.',
    'اكتب بالعربية فقط وبهذا الشكل حرفيًا (عناوين ## ثم نقاط قصيرة):':
        'Write in English only, exactly in this shape (## headings then short bullets):',
    'يبدو أن المشكلة من الشبكة في منطقتك':
        'The issue seems to be with the network in your area',
    'قياسات الحي أقل من المستوى المعتاد خلال الأيام الأخيرة.':
        'Neighborhood measurements are below the usual level in recent days.',
    'فريق الصيانة بصدد معالجة عطل حرج': 'Maintenance is handling a critical outage',
    'تم رصد تدهور — الأولوية مرتفعة للفنيين':
        'Degradation detected — high priority for technicians',
    'المنطقة تحت المراقبة الاستباقية': 'The area is under proactive monitoring',
    'المنطقة تحت المراقبة': 'The area is under monitoring',
    'الشبكة في الحي تبدو طبيعية — المشكلة غالبًا من الجهاز أو الواي فاي':
        'The neighborhood network looks normal — the issue is likely your device or Wi‑Fi',
    'قياسات المنطقة أفضل من نتيجتك الأخيرة، لذا ننصح بخطوات التشخيص المحلية.':
        'Area measurements are better than your last result, so try local troubleshooting steps.',
    'لا توجد قياسات كافية في حيّك بعد':
        'There are not enough measurements in your neighborhood yet',
    'نفّذ فحص سرعة مع مشاركة الموقع لنقارن حيّك ببقية حائل.':
        'Run a speed test with location sharing so we can compare your area with the rest of Hail.',
    'الشبكة في منطقتك تبدو طبيعية': 'The network in your area looks normal',
    'لا يوجد إنذار رادار قريب. إن استمرت المشكلة عندك فجرّب خطوات التشخيص.':
        'No nearby radar alert. If the problem continues, try the troubleshooting steps.',
    'أعد تشغيل الراوتر وانتظر دقيقتين ثم أعد الفحص.':
        'Restart the router, wait two minutes, then retest.',
    'جرّب شبكة الجوال (بيانات) بدل الواي فاي للمقارنة.':
        'Try mobile data instead of Wi‑Fi for comparison.',
    'اقترب من الراوتر أو أزل حالة توفير الطاقة عن الواي فاي.':
        'Move closer to the router or disable Wi‑Fi power saving.',
    'أغلق التطبيقات الثقيلة للتحديث/البث ثم أعد فحص السرعة.':
        'Close heavy update/streaming apps, then rerun the speed test.',
    'إذا بقي الضعف على الجوال والواي فاي معًا، بلّغ رادار الأعطال من صفحة الفحص.':
        'If weakness remains on both mobile data and Wi‑Fi, report it from the test page.',
    'المشكلة مرصودة على مستوى الحي — لا حاجة لتكرار نفس الشكوى فورًا.':
        'The issue is already noted at neighborhood level — no need to repeat the same complaint immediately.',
    'اشترك بتنبيه هذه الخلية لتصلك تحديثات الحالة.':
        'Subscribe to alerts for this cell to get status updates.',
    'يمكنك متابعة رادار الأعطال على الخريطة لمعرفة الأولوية.':
        'You can follow the outage radar on the map to see priority.',
    'خارج حدود حائل': 'Outside Hail bounds',
    'شمال': 'North',
    'جنوب': 'South',
    'شرق': 'East',
    'غرب': 'West',
    'وسط': 'Central',
    'وسط حائل': 'Central Hail',
    'شرق حائل': 'East Hail',
    'غرب حائل': 'West Hail',
    'شمال حائل': 'North Hail',
    'جنوب حائل': 'South Hail',
    'شمال شرق حائل': 'Northeast Hail',
    'شمال غرب حائل': 'Northwest Hail',
    'جنوب شرق حائل': 'Southeast Hail',
    'جنوب غرب حائل': 'Southwest Hail',
    'التحليل الذكي': 'Smart analysis',
    'قراءة وصفية لمشكلتك عبر Gemini على الخادم':
        'A descriptive read of your issue via ChatGPT on the server',
    'قراءة وصفية لمشكلتك عبر ChatGPT على الخادم':
        'A descriptive read of your issue via ChatGPT on the server',
    'تحليل مخصص': 'Custom analysis',
    'ملخص المشكلة': 'Problem summary',
    'الأسباب المحتملة': 'Likely causes',
    'خطوات مقترحة': 'Suggested steps',
    'تحليل فحص الشبكة': 'Network check analysis',
    'تقرير ذكي بعد تشخيص موقعك': 'A smart report after diagnosing your location',
    'بعد فحص الموقع': 'After location check',
    'سجّل الدخول ثم فعّل Gemini من الإدارة لتوسيع التحليل الذكي.':
        'Sign in, then enable ChatGPT from admin to expand the smart analysis.',
    'سجّل الدخول ثم فعّل ChatGPT من الإدارة لتوسيع التحليل الذكي.':
        'Sign in, then enable ChatGPT from admin to expand the smart analysis.',
    'الخطوات': 'Steps',
    'حالة العمل': 'Work status',
    'حلّل نتيجة فحص شبكة لموقع المستخدم في حائل:':
        'Analyze this user network-status check in Hail:',
    'تشخيص الموقع وفحص السرعة والتحليل الذكي في صفحة واحدة. القياس يُحفظ ويمكن رسمه على الخريطة إن سمحت بالموقع.':
        'Location diagnosis, speed test, and smart analysis on one page. Results are saved and can be drawn on the map if you allow location.',

    'يراقب الشكاوى والقياسات ويقارنها بالمعتاد لنفس الوقت، ثم يرتّب الأحياء حسب الأولوية.':
        'Watches complaints and measurements against the usual pattern for the same time, then ranks areas by priority.',
    'قائمة أولوية الفني': 'Technician priority list',
    'تحديث': 'Refresh',
    'خريطة الإنذار المبكر': 'Early-warning map',
    'الخريطة الكاملة': 'Full map',
    'خريطة رادار الأعطال': 'Outage radar map',
    'لا إنذار مبكر الآن — استمر بالمراقبة.': 'No early alert now — keep monitoring.',
    'نسخة تخطيطية من شبكة حائل — جرّب تعطل برج أو إضافة موقع وشاهد الأحياء المتأثرة قبل التنفيذ.':
        'A planning copy of Hail’s network — try a tower outage or a new site and see impacted areas before real rollout.',
    'صحة النموذج': 'Model health',
    'أبراج تخطيطية': 'Planning towers',
    'خلايا مقيسة': 'Measured cells',
    'سيناريو المحاكاة': 'Simulation scenario',
    'النوع': 'Type',
    'تعطل برج': 'Tower outage',
    'إضافة برج جديد': 'Add a new tower',
    'تعطل + إضافة بديل': 'Outage + replacement site',
    'البرج': 'Tower',
    'خط العرض': 'Latitude',
    'خط الطول': 'Longitude',
    'أو انقر على الخريطة لتحديد موقع البرج المقترح.': 'Or click the map to place the proposed tower.',
    'تشغيل المحاكاة': 'Run simulation',
    'إعادة': 'Reset',
    'النتائج': 'Results',
    'خريطة التوأم الرقمي': 'Digital twin map',
    'تعذر التحميل': 'Could not load',
    'نشط': 'Active',
    'متوقف في السيناريو': 'Disabled in scenario',
    'برج مقترح': 'Proposed tower',
    'فشلت المحاكاة': 'Simulation failed',
    'تغير صحة النموذج:': 'Model health change:',
    'أحياء متأثرة': 'Impacted areas',
    'أحياء تحسّنت': 'Improved areas',
    'خلال ثوانٍ: هل المشكلة من الشبكة أم من جهازك؟ مع حالة العمل وخطوات التشخيص.':
        'In seconds: is the issue the network or your device? With work status and diagnostic steps.',
    'فحص موقعي الآن': 'Check my location now',
    'جاري التحليل…': 'Analyzing…',
    'تعذر الفحص': 'Could not check',
    'مشكلة شبكة': 'Network issue',
    'غالبًا الجهاز': 'Likely the device',
    'الشبكة طبيعية': 'Network looks fine',
    'غير محسوم': 'Inconclusive',
    'القطاع': 'Sector',
    'خلية': 'Cell',
    'عينات الحي': 'Area samples',
    'حالة العمل': 'Work status',
    'اشترك بتنبيه هذا الحي': 'Subscribe to this area’s alerts',
    'إلغاء الاشتراك': 'Unsubscribe',
    'عرض الرادار': 'View radar',
    'سجّل الدخول للاشتراك بالتنبيه': 'Sign in to subscribe to alerts',
    'تحديد الموقع…': 'Getting location…',
    'تحديد موقع دقيق عبر GPS…': 'Getting a precise GPS location…',
    'جاري تحديد الموقع…': 'Locating…',
    'جاري التهيئة…': 'Initializing…',
    'بانتظار الموقع…': 'Waiting for location…',
    'جاري تحديد موقعك…': 'Finding your location…',
    'تم رصد الموقع': 'Location captured',
    'جاري التعرّف على اسم الموقع…': 'Identifying the place name…',
    'تعرّف على اسم الموقع': 'Identify place name',
    'تحديد الموقع': 'Locate position',
    'تحليل الشبكة في الحي': 'Analyze neighborhood network',
    'إعداد التقرير الذكي': 'Prepare smart report',
    'عرض النتيجة': 'Show result',
    'جاري تحليل الشبكة في موقعك…': 'Analyzing the network at your location…',
    'جاري إعداد التقرير الذكي…': 'Preparing the smart report…',
    'موقع غير مسمى': 'Unnamed location',
    'قراءة نتيجة الفحص': 'Reading the test result',
    'تحليل مؤشرات الشبكة': 'Analyzing network indicators',
    'صياغة التقرير الرسمي': 'Drafting the official report',
    'فحص مباشر': 'Live check',
    'جاري الفحص والتحليل': 'Running check and analysis',
    'تشخيص موقعي': 'Location diagnosis',
    'قياس البنق': 'Ping measurement',
    'قياس التحميل': 'Download measurement',
    'قياس الرفع': 'Upload measurement',
    'حفظ ورسم النتيجة': 'Save and plot result',
    'تحليل الشبكة بالتقرير الذكي': 'Smart network report',
    'بدون مشاركة موقع': 'Location sharing off',
    'اكتمل القياس': 'Measurement complete',
    'افتح موقعك الدقيق على الخريطة': 'Open your exact location on the map',
    'موقع فحصك الدقيق': 'Your exact test location',
    'موقعك الحالي': 'Your current location',
    'موقعك هنا': 'Your location here',
    'اضغط لعرض موقعك على الخريطة': 'Tap to show your location on the map',
    'تثبيت نقطة الموقع': 'Pin your location',
    'تثبيت نقطة الموقع…': 'Pinning your location…',
    'جاري تثبيت نقطة موقعك…': 'Pinning your GPS point…',
    'تحليل الشبكة في موقعك': 'Analyze network at your location',
    'جاري تحديد موقع دقيق…': 'Getting a precise location…',
    'تعذر الحصول على GPS الدقيق. فعّل الموقع الدقيق من الجوال وفي مكان مفتوح.':
        'Could not get precise GPS. Enable precise location on your phone outdoors.',
    'وسط حائل': 'Central Hail',
    'تأكيد اسم الموقع…': 'Confirming place name…',
    'الموقع': 'Place',
    'دقة GPS': 'GPS accuracy',
    'الإحداثيات': 'Coordinates',
    'يلزم تحديد موقعك بدقة عبر GPS قبل التشخيص؛ اسمح بالموقع وأعد المحاولة':
        'A precise GPS location is required before diagnosis; allow location and try again',
    'دقة الموقع ضعيفة جدًا (~{meters} م). فعّل GPS في مكان مفتوح ثم أعد الفحص.':
        'Location accuracy is too weak (~{meters} m). Turn on GPS outdoors and retry.',
    'الموقع التقريبي خارج حائل وغير دقيق بما يكفي. فعّل GPS الحقيقي ثم أعد المحاولة.':
        'The approximate location is outside Hail and not accurate enough. Enable real GPS and try again.',
    'رُفض موقع الشبكة التقريبي. المطلوب GPS فقط — فعّل الموقع الدقيق/GPS على الجوال وفي مكان مفتوح.':
        'Approximate network location was rejected. GPS only — enable precise location/GPS on a phone outdoors.',
    'رُفض موقع الشبكة التقريبي. المطلوب موقع فعلي — فعّل الموقع الدقيق على الجوال وفي مكان مفتوح.':
        'Approximate network location was rejected. A real location is required — enable precise location on your phone outdoors.',
    'الموقع خارج حدود حائل. تحقق من GPS ثم أعد المحاولة.':
        'Location is outside Hail bounds. Check GPS and try again.',
    'تعذر الحصول على GPS. اسمح بالموقع الدقيق وأعد المحاولة من جوال فيه GPS.':
        'Could not get GPS. Allow precise location and retry from a phone with GPS.',
    'يلزم موقع GPS حقيقي لرسم القياس على الخريطة.':
        'A real GPS location is required to plot the measurement on the map.',
    'رُفض موقع الشبكة التقريبي فلم يُرسم على الخريطة. المطلوب GPS فقط.':
        'Approximate network location was rejected and not plotted. GPS only.',
    'رُفض موقع الشبكة التقريبي فلم يُرسم على الخريطة. المطلوب موقع فعلي.':
        'Approximate network location was rejected and not plotted. A real location is required.',
    'يلزم موقع GPS حقيقي (≤50م)؛ موقع الشبكة التقريبي مرفوض':
        'Real GPS is required (≤50 m); approximate network location is rejected',
    'ملاحظة: دقة الموقع تقريبية (±{meters} م) — النتيجة تعتمد على أقرب حي متاح.':
        'Note: location accuracy is approximate (±{meters} m) — the result uses the nearest available neighborhood.',
    'برزان': 'Barzan',
    'أجا': 'Aja',
    'الزهرة (قريب)': 'Al-Zahra (nearby)',
    'وسط حائل (قريب)': 'Central Hail (nearby)',
    'تم التحليل': 'Analysis done',
    'جارٍ الاشتراك…': 'Subscribing…',
    'تعذر الاشتراك': 'Could not subscribe',
    'تم الاشتراك — سنُظهر تنبيهًا عند تدهور هذه الخلية.':
        'Subscribed — we will surface an alert when this cell degrades.',
    'تعذر الإلغاء': 'Could not unsubscribe',
    'تم إلغاء الاشتراك': 'Unsubscribed',
    'خطوات التشخيص': 'Diagnostic steps',
    'يلزم تسجيل الدخول': 'Sign-in required',
    'التوأم الرقمي متاح للمدير / التخطيط': 'Digital twin is available to managers / planning',
    'الإحداثيات خارج نطاق حائل للتخطيط': 'Coordinates are outside the Hail planning range',
    'اختر برجًا لتعطيله في السيناريو': 'Choose a tower to disable in the scenario',
    'حدد الموقع أو الخلية للاشتراك': 'Provide a location or cell to subscribe',
    'للمدير والتخطيط: محاكاة تعطل برج أو إضافة موقع على نموذج حائل ومشاهدة الأحياء المتأثرة قبل التنفيذ.':
        'For managers and planning: simulate a tower outage or a new site on the Hail model and see impacted areas before rollout.',
    'للعميل: معرفة إن كانت المشكلة من الشبكة أو الجهاز، ومتابعة حالة العمل والاشتراك بتنبيه الحي.':
        'For customers: tell whether the issue is the network or the device, follow work status, and subscribe to area alerts.',

    # Twin cinema UI
    'مختبر قرارات حي: عطّل برجًا أو أضف موقعًا، وشاهد موجة الأثر على أحياء حائل قبل أي تنفيذ ميداني.':
        'A live decision lab: disable a tower or add a site, and watch the impact wave across Hail neighborhoods before any field rollout.',
    'محاكي حي قريب من الواقع: أضف برجًا، احذفه، أو عطّله على الخريطة وشاهد أثر المنطقة فورًا.':
        'A near-real live simulator: add, delete, or disable a tower on the map and see the area impact instantly.',
    'تفاعل لحظي: أضف أو احذف برجًا وشاهد الأحمر يختفي والأخضر ينتشر كموجة تغطية حقيقية.':
        'Realtime interaction: add or delete a tower and watch red fade while green spreads like a real coverage wave.',
    'أثر لحظي': 'Live impact',
    'أثر لحظي:': 'Live impact:',
    'ضعف / أحمر': 'Weak / red',
    'الأثر يتحدّث في نفس اللحظة — لا انتظار.':
        'Impact updates in the same moment — no waiting.',
    'انقر الخريطة: موجة تغطية فورية ويبدأ الأحمر بالاختفاء.':
        'Click the map: an instant coverage wave, and red starts fading.',
    'انقر برجًا لإطفائه — شاهد الأحمر يعود للمنطقة.':
        'Click a tower to shut it down — watch red return to the area.',
    'انقر برجًا لحذفه — فراغ التغطية يظهر فورًا.':
        'Click a tower to delete it — the coverage gap appears instantly.',
    'أضف برجًا وشاهد الأحمر يختفي فورًا.':
        'Add a tower and watch the red disappear instantly.',
    'الأحياء الأكثر تأثرًا:': 'Most impacted neighborhoods:',
    'التعطل لم يفتح فراغًا كبيرًا — التغطية البديلة تمسك المنطقة.':
        'The outage did not open a large gap — alternate coverage holds the area.',
    'البرج الجديد يحسّن:': 'The new tower improves:',
    'لاحظ كيف يختفي الأحمر حول الموقع — هذا أثر التغطية اللحظي.':
        'Watch the red fade around the site — that is the live coverage effect.',
    'قرّب البرج من الخلايا الحمراء لترى تحسّنًا أوضح.':
        'Place the tower closer to red cells to see a clearer improvement.',
    'حرّك السعة أو نصف القطر وشاهد الموجة تتغير فورًا.':
        'Adjust capacity or radius and watch the wave change instantly.',
    'أحياء تحسّنت': 'Neighborhoods improved',
    'أحياء متأثرة': 'Impacted neighborhoods',
    'أثر السيناريو': 'Scenario impact',
    'غرفة التحكم': 'Control room',
    'محاكي الأبراج': 'Tower sandbox',
    'أبراج نشطة': 'Active towers',
    'أداة': 'Tool',
    'تحديد': 'Select',
    'اختر برجًا من الخريطة': 'Pick a tower on the map',
    'إضافة': 'Add',
    'انقر الخريطة لزرع برج': 'Click the map to plant a tower',
    'تعطيل': 'Disable',
    'أوقف سعة البرج المحدد': 'Turn off the selected tower’s capacity',
    'حذف': 'Delete',
    'أزل البرج من المحاكاة': 'Remove the tower from the simulation',
    'السعة': 'Capacity',
    'تعطيل / تشغيل': 'Disable / enable',
    'حذف البرج': 'Delete tower',
    'تعطيل البرج': 'Disable tower',
    'تشغيل البرج': 'Enable tower',
    'إعادة حساب الأثر': 'Recalculate impact',
    'بعد التعديل': 'After edit',
    'مضاف': 'Added',
    'محذوف': 'Removed',
    'معطّل': 'Disabled',
    'محاكاة حية:': 'Live simulation:',
    'حساب أثر المنطقة…': 'Computing area impact…',
    'اختر أداة ثم تفاعل مع الخريطة. الأثر يُحدَّث تلقائيًا.':
        'Pick a tool, then interact with the map. Impact updates automatically.',
    'انقر أي مكان على الخريطة لإضافة برج جديد في المنطقة.':
        'Click anywhere on the map to add a new tower in the area.',
    'انقر برجًا لتعطيله أو تشغيله ومشاهدة فراغ التغطية.':
        'Click a tower to disable/enable it and see the coverage gap.',
    'انقر برجًا لحذفه من المحاكاة ورؤية أثر الحي مباشرة.':
        'Click a tower to delete it and see the neighborhood impact live.',
    'أضف / عطّل / احذف أبراجًا وشاهد الأثر فورًا.':
        'Add / disable / delete towers and see the impact instantly.',
    'عدّل أو احذف مجددًا لتشاهد تغيّر الأثر.':
        'Edit or delete again to watch the impact change.',
    'تشغيل': 'Enable',
    'أرسل قائمة أبراج للمحاكاة الحية': 'Send a towers list for the live simulation',
    'لا توجد أبراج صالحة داخل نطاق حائل': 'No valid towers inside the Hail bounds',
    'أسقط سعة موقع وشاهد الفراغ': 'Drop a site’s capacity and see the gap',
    'إضافة برج': 'Add tower',
    'ازرع موقعًا مقترحًا على الخريطة': 'Plant a proposed site on the map',
    'تعطل + بديل': 'Outage + backup',
    'استبدل السعة بموقع جديد': 'Replace capacity with a new site',
    'البرج المستهدف': 'Target tower',
    'انقر الخريطة لزرع البرج المقترح — ستظهر حلقة تغطية فورية.':
        'Click the map to plant the proposed tower — a coverage ring appears instantly.',
    'إعادة الضبط': 'Reset',
    'خط الأساس': 'Baseline',
    'بعد السيناريو': 'After scenario',
    'مقارنة قبل / بعد': 'Before / after compare',
    'تقرير الأثر': 'Impact report',
    'الحل المقترح': 'Proposed solution',
    'تغطية جيدة': 'Good coverage',
    'متأثرة': 'Impacted',
    'برج': 'Tower',
    'مقترح': 'Proposed',
    'جارٍ حساب موجة الأثر…': 'Computing impact wave…',
    'ربط الأبراج بالخلايا ومقارنة الصحة': 'Linking towers to cells and comparing health',
    'قراءة الأبراج والخلايا…': 'Reading towers and cells…',
    'حساب التغطية الهندسية…': 'Computing geometric coverage…',
    'مقارنة الصحة قبل / بعد…': 'Comparing health before / after…',
    'رسم موجة الأثر…': 'Drawing the impact wave…',
    'جاهز': 'Ready',
    'الصحة': 'Health',
    'نصف القطر': 'Radius',
    'لا حركة كبيرة في هذا السيناريو': 'No major movement in this scenario',

    # Radar ops room
    'شاشة عمليات حية: إنذارات مبكرة، أولوية الأحياء، ومخطط 24 ساعة — بنفس روح غرفة التحكم.':
        'A live ops screen: early alerts, neighborhood priority, and a 24h chart — same control-room feel.',
    'خلايا على الرادار': 'Cells on radar',
    'غرفة العمليات': 'Operations room',
    'تحديث الرادار': 'Refresh radar',
    'مخطط 24 ساعة': '24h chart',
    'تتبع': 'Tracking',
    'لا إنذارات حرجة — هذه خلايا تحت التتبع الحي.':
        'No critical alerts — these cells are under live tracking.',
    'ذروة مؤشر الخطر خلال اليوم:': 'Peak risk index today:',
    'انتهت مهلة المحاكاة — أعد المحاولة': 'Simulation timed out — try again',
    'حساب تجريبي': 'Demo account',
    'للتجربة السريعة على بيانات حائل التجريبية:': 'For a quick trial on Hail demo data:',
    'أو حساب المدير: 0530569197 / 123456': 'Or admin account: 0530569197 / 123456',

    # WhatsApp OTP / GREEN API
    'أنشئ حسابك بالبيانات ثم أكّد الرقم برمز واتساب (إن كان GREEN API مفعّلًا).':
        'Create your account, then confirm the number with a WhatsApp code (when GREEN API is enabled).',
    'اختر الدولة والرقم المحلي، ثم أكّد الحساب برمز واتساب (إن كان GREEN API مفعّلًا).':
        'Choose country and local number, then confirm the account with a WhatsApp code (when GREEN API is enabled).',
    'ادخل بكلمة المرور، أو اطلب رمز تحقق عبر واتساب.':
        'Sign in with your password, or request a WhatsApp verification code.',
    'ادخل برقم الجوال وكلمة المرور. لا يُطلب رمز عند الدخول.':
        'Sign in with your mobile number and password. No code is required to sign in.',
    'اختر الدولة والرقم، ثم اطلب رمز واتساب لإكمال إنشاء الحساب.':
        'Choose the country and number, then request a WhatsApp code to finish creating the account.',
    'أدخل الرقم وكلمة المرور الجديدة، ثم أكّد برمز واتساب.':
        'Enter the number and a new password, then confirm with a WhatsApp code.',
    'نسيت كلمة المرور': 'Forgot password',
    'كلمة المرور الجديدة': 'New password',
    'رمز إنشاء الحساب': 'Account creation code',
    'استعادة كلمة المرور': 'Password recovery',
    'يصل الرمز فقط إذا كان الرقم مسجّلًا.':
        'The code is sent only if the number is already registered.',
    'بعد وصول الرمز على واتساب أدخله هنا لإنشاء الحساب.':
        'After the code arrives on WhatsApp, enter it here to create the account.',
    'تأكيد الرمز وتغيير كلمة المرور': 'Confirm code and change password',
    'إنشاء الحساب يتم برمز واتساب: أرسل الرمز ثم أكّده':
        'Create the account with a WhatsApp code: send the code, then confirm it.',
    'سيُرسل رمز لمرة واحدة عبر واتساب. الدخول العادي لا يحتاج رمزًا.':
        'A one-time code is sent via WhatsApp. Normal sign-in does not need a code.',
    'تحقق واتساب': 'WhatsApp verification',
    'سيُرسل رمز لمرة واحدة عبر GREEN API إلى واتساب الرقم أعلاه.':
        'A one-time code will be sent via GREEN API to the WhatsApp number above.',
    'إرسال رمز واتساب': 'Send WhatsApp code',
    'رمز التحقق': 'Verification code',
    'تأكيد الرمز والدخول': 'Confirm code & sign in',
    'تأكيد الرمز وإنشاء الحساب': 'Confirm code & create account',
    'جارٍ إرسال الرمز…': 'Sending code…',
    'جارٍ التحقق…': 'Verifying…',
    'تم التحقق — جارٍ فتح لوحة التحكم…': 'Verified — opening the dashboard…',
    'تم التحقق — جارٍ فتح الصفحة الرئيسية…': 'Verified — opening the home page…',
    'تم إرسال رمز التحقق عبر واتساب': 'Verification code sent via WhatsApp',
    'تحقق واتساب غير مفعّل حتى يضبط المدير GREEN API.':
        'WhatsApp verification is off until the admin configures GREEN API.',
    'واتساب عبر GREEN API': 'WhatsApp via GREEN API',
    'اربط حساب GREEN API لإرسال رموز التحقق على واتساب عند التسجيل/الدخول.':
        'Connect a GREEN API account to send WhatsApp verification codes on sign-up/sign-in.',
    'تفعيل إرسال واتساب': 'Enable WhatsApp sending',
    'رابط API': 'API URL',
    'الصق التوكن أو اتركه فارغًا للإبقاء على الحالي':
        'Paste the token, or leave blank to keep the current one',
    'حفظ GREEN API': 'Save GREEN API',
    'توكن GREEN API: ': 'GREEN API token: ',
    'لا يوجد توكن GREEN API محفوظ': 'No GREEN API token saved',
    'تم حفظ إعدادات GREEN API لواتساب': 'GREEN API WhatsApp settings saved',
    'لم يُضبط GREEN API بعد؛ احفظ المعرّف والتوكن من لوحة الإدارة أو .env':
        'GREEN API is not configured yet; save the instance id and token from Admin or .env',
    'غرض التحقق غير صالح': 'Invalid verification purpose',
    'رقم الجوال غير صالح؛ استخدم صيغة 05xxxxxxxx':
        'Invalid mobile number; use the 5xxxxxxxx format',
    'رقم الجوال غير صالح؛ استخدم صيغة 5xxxxxxxx':
        'Invalid mobile number; use the 5xxxxxxxx format',
    'انتظر قليلًا قبل طلب رمز جديد': 'Wait a moment before requesting a new code',
    'تعذر إرسال واتساب عبر GREEN API: {error}':
        'Could not send WhatsApp via GREEN API: {error}',
    'رمز التحقق يجب أن يكون 6 أرقام': 'The verification code must be 6 digits',
    'رمز التحقق منتهٍ أو غير موجود؛ اطلب رمزًا جديدًا':
        'The code expired or was not found; request a new one',
    'محاولات كثيرة؛ اطلب رمزًا جديدًا': 'Too many attempts; request a new code',
    'رمز التحقق غير صحيح': 'Incorrect verification code',
    'لا يوجد حساب بهذا الرقم؛ أنشئ حسابًا أولًا':
        'No account with this number; create an account first',
    'رقم الجوال لا يطابق طلب التحقق': 'Phone number does not match the verification request',
    'رابط GREEN API غير صالح': 'Invalid GREEN API URL',
    'معرّف GREEN API غير صالح': 'Invalid GREEN API instance id',
    'توكن GREEN API غير صالح': 'Invalid GREEN API token',
    'لا توجد إعدادات للحفظ': 'Nothing to save',
    'يمكن إرسال رمز تحقق عبر واتساب باستخدام GREEN API بعد أن يضبطه المدير من الإعدادات.':
        'A WhatsApp verification code can be sent via GREEN API after the admin configures it in settings.',
    'الدولة': 'Country',
    'السعودية': 'Saudi Arabia',
    'أدخل الرقم المحلي كما يظهر بجانب العلم؛ يُرسل واتساب للرقم الدولي.':
        'Enter the local number as shown next to the flag; WhatsApp is sent to the international number.',
    'اضغط الرمز لفتح قائمة الدول، ثم اكتب الرقم المحلي.':
        'Tap the code to open the country list, then enter the local number.',
    'اختر الدولة': 'Choose a country',
    'الدولة والرقم': 'Country and number',
    'بياناتك': 'Your details',
    'التالي': 'Next',
    'رجوع': 'Back',
    'مرحباً بك': 'Hello, welcome',
    'ليس لديك حساب؟': "Don't have an account?",
    'سعيدون بعودتك': 'Welcome back',
    'لديك حساب بالفعل؟': 'Already have an account?',
    'أدخل رقمك وكلمة المرور': 'Enter your number and password',
    'ابحث عن الدولة': 'Search for a country',
    'اضغط لتغيير الدولة': 'Tap to change country',
    'الدولة غير مدعومة': 'Country is not supported',
    'رقم الجوال غير صالح لهذه الدولة؛ راجع الصيغة بجانب العلم':
        'Invalid mobile number for this country; check the format next to the flag',
    'رقم الجوال غير صالح؛ اختر الدولة وأدخل الرقم المحلي':
        'Invalid mobile number; choose a country and enter the local number',
}

AI_INSTRUCTIONS = {
    'ar': (
        'أنت محلل شبكات اتصالات خبير لمدينة حائل. أجب باللغة العربية فقط بوضوح وسرعة. '
        'لا تخلط الإنجليزية في الرد إلا إذا كانت وحدات قياس (Mbps/ms). '
        'حلّل مشكلة الشبكة أو ملخص القياس، واذكر الأسباب المحتملة العملية، '
        'ثم أعطِ 3–6 خطوات قابلة للتنفيذ للمستخدم أو الفني. '
        'لا تخترع أرقام سرعة غير موجودة في النص، ولا تدّعِ أنك بديل عن القياس الفعلي.'
    ),
    'en': (
        'You are an expert telecom network analyst for Hail. Answer in English only, clearly and quickly. '
        'Do not mix Arabic into the reply except for proper place names if needed. '
        'Analyze the network issue or measurement summary, give practical likely causes, '
        'then provide 3–6 actionable steps for the user or technician. '
        'Do not invent speed numbers that are not in the text, and do not claim to replace a real measurement.'
    ),
}

# Backward-compatible alias
GEMINI_INSTRUCTIONS = AI_INSTRUCTIONS


def normalize_lang(code) -> str | None:
    if not isinstance(code, str):
        return None
    code = code.strip().lower()[:2]
    return code if code in LANGS else None


def translate(text: str, lang: str, **params) -> str:
    out = EN.get(text, text) if lang == 'en' else text
    if params:
        out = out.format(
            **{k: translate(v, lang) if isinstance(v, str) else v for k, v in params.items()}
        )
    return out


def js_strings(lang: str) -> dict:
    return EN if lang == 'en' else {}
