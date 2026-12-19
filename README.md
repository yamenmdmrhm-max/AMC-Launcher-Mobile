# AMC Launcher Mobile 📱 (Android)

> نسخة أندرويد غير رسمية من AMC Launcher — Unofficial Android edition. مبنية على **Zalith Launcher 2** (GPL-3.0).

## شو هاد المشروع؟
اللانشر الأصلي (AMC Launcher) برنامج ديسكتوب مكتوب بـ Rust ويشغّل ماين كرافت على JVM عادي، فما بيشتغل على الجوال.
ماين كرافت جافا على أندرويد بدها طبقة خاصة (Java Runtime لأندرويد + LWJGL + محوّل OpenGL)، وهاي موجودة جاهزة ومفتوحة المصدر في **Zalith Launcher 2 / PojavLauncher**.
فهالمشروع بياخد Zalith Launcher 2 (نسخة مثبّتة بالـ commit) ويطبّق عليه هوية AMC:

* اسم **AMC Launcher**، أيقونة AMC، ثيم **أسود/ذهبي** افتراضي (داكن)
* عنوان الشاشة الرئيسية: `AMC Launcher (Unofficial Mod)` (مطلوب بشروط ترخيص Zalith)
* رقم الحزمة `com.amc.launcher.mobile` ← بيتثبّت جنب Zalith الأصلي بدون تعارض

### اللي بيجي معه من Zalith (جاهز، فيه لمس وأزرار)
تشغيل فعلي للعبة (Java 8/17/21/25 حسب نسخة اللعبة) · أزرار تحكم على الشاشة قابلة للتخصيص + دعم يد تحكم وماوس/كيبورد ·
تحميل نسخ ماين كرافت · Fabric / Forge / NeoForge / Quilt / OptiFine · تحميل مودات وحزم من Modrinth / CurseForge ·
حسابات (أوفلاين، Microsoft، سيرفرات Yggdrasil) · إدارة الملفات واللقطات · لغات منها العربية.

### اللي **مو** موجود (لأنه جزء من نسخة الديسكتوب بس)
واجهة AMC نفسها، Skins/Capes Studio، حزم OneClient الجاهزة، Discord Rich Presence. (بالإمكان نضيف شي منها لاحقاً)

## ⚠️ تنبيهات صريحة
* **ما انجرّب على جهاز حقيقي** من طرفي (بيئة التطوير ما بتوصل لـ Android SDK). التعديلات صغيرة ومفحوصة إنها بتنطبق على الكود الأصلي، لكن أول بناء ممكن يطلع فيه خطأ بسيط؛ أرسل لوج الـ Actions وبنصلحه.
* **تسجيل دخول Microsoft** ما بيشتغل إلا إذا حطّيت `OAUTH_CLIENT_ID` (تطبيق Azure مسجّل ومعتمد من Mojang) كـ GitHub Secret. بدونه ضل الأوفلاين وباقي الحسابات شغّالة.
* الأداء بيعتمد على الجوال (يفضّل أندرويد 8+، معالج 64-بت، رام 4GB+). النسخ الجديدة من ماين كرافت ثقيلة على الجوال.
* الـ APK موقّع بمفتاح الـ debug الموجود بالمشروع (عشان تتحدّث النسخ فوق بعض). هاد مناسب للاستخدام الشخصي/الأصدقاء.

## كيف تطلّع الـ APK (بدون ما تثبّت أي شي على جهازك)
1. اعمل **Repository جديد** على GitHub (مثلاً `AMC-Launcher-Mobile`) وارفع محتوى هاد المجلد كامل (بما فيه مجلد `.github`).
2. من تبويب **Actions** ← *Build AMC Launcher Mobile (APK)* ← **Run workflow**.
3. بعد ~25-40 دقيقة بتلاقي الملفات تحت **Releases** (وكمان كـ Artifacts):
   * `...-arm64-v8a.apk` ← **هاد المناسب لأغلب الجوالات الحديثة**
   * `...-armeabi-v7a.apk` ← جوالات قديمة 32-بت
   * `...universal` ← ملف واحد لكل المعالجات (أكبر حجماً)
4. نزّل الـ APK على الجوال وفعّل «التثبيت من مصادر غير معروفة» وثبّته.

### Secrets اختيارية (Settings → Secrets and variables → Actions)
| Secret | لشو |
|---|---|
| `OAUTH_CLIENT_ID` | تفعيل دخول Microsoft |
| `CURSEFORGE_API_KEY` | تفعيل البحث بـ CurseForge (Modrinth شغّال بدونه) |

## للمطوّرين
* `upstream.env` — مستودع Zalith والـ commit المثبّت. `patches/` — تعديلات الكود. `overlay/` — الأيقونات. `tools/make_icons.py` — يولّد الأيقونات.
* بناء محلي: `git clone` للـ upstream على الـ commit، ثم `scripts/apply.sh <المجلد>` ثم `./gradlew ZalithLauncher:assembleRelease -Darch=arm64` (يحتاج JDK 21 + Android SDK/NDK + Rust + cargo-ndk).
* الترخيص: GPL-3.0 — انظر `LICENSE` و`NOTICE.md`.

---
**EN:** Unofficial Android edition of AMC Launcher, built on Zalith Launcher 2 (GPL-3.0). Upload this folder to a new GitHub repo, run the *Build AMC Launcher Mobile (APK)* workflow, and grab the APK from Releases. Untested on a physical device; Microsoft sign-in needs your own `OAUTH_CLIENT_ID` secret.
