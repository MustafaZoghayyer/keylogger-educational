# ⌨️ Educational Keylogger / Keylogger تعليمي

> ⚠️ **WARNING / تحذير**
> This project is for **EDUCATIONAL PURPOSES ONLY**.
> Using it to monitor anyone without their explicit written
> consent is **ILLEGAL** in most jurisdictions and violates
> privacy laws (GDPR, CFAA, and others).
>
> هذا المشروع مخصص **للأغراض التعليمية فقط**.
> استخدامه لمراقبة أي شخص دون موافقة كتابية صريحة
> **غير قانوني** في معظم الدول وينتهك قوانين الخصوصية.
> المستخدم وحده يتحمل كامل المسؤولية القانونية.

---

## 📖 English

### What is this?
A small educational project that demonstrates:
- Keyboard event listening with `pynput`
- Background threading (`threading.Timer`)
- Sending emails with `smtplib`
- Logging to a file (`logging`)
- Reading secrets from environment variables

### ⚠️ Legal disclaimer
This software is provided **"as is"**, without warranty of any kind.
It may **only** be used:
- On devices you own.
- On devices where you have explicit, written authorization.
- In controlled lab / CTF / academic environments.

The author is **not responsible** for any misuse.

### Requirements
- Python 3.9+
- `pip install -r requirements.txt`

### Setup
1. Enable 2-Step Verification on your Gmail account.
2. Create an **App Password**.
3. Export your credentials:
Run:
python clogger.py
Files
File	                    |                 Purpose
keylogger.py	            |      Initial version (as provided)
keylogger_improved.py	    |        Improved, safer version
clogger.py                |            	Entry point
config.example.py         |            Example config



📖 العربية
ما هو هذا المشروع؟
مشروع تعليمي صغير يوضح:

الاستماع لأحداث لوحة المفاتيح باستخدام pynput

استخدام الخيوط (Threads) عبر threading.Timer

إرسال البريد عبر smtplib

تسجيل الأحداث في ملف (logging)

قراءة بيانات الدخول من متغيرات البيئة (بدل كتابتها في الكود)

⚠️ إخلاء مسؤولية قانوني
هذا البرنامج مقدم "كما هو" دون أي ضمانات، ولا يجوز استخدامه إلا:

على أجهزتك الشخصية.

على أجهزة لديك إذن كتابي صريح بفحصها.

داخل بيئات مختبرية/تعليمية/CTF خاضعة للسيطرة.

المؤلف غير مسؤول عن أي إساءة استخدام.

المتطلبات
Python 3.9+

pip install -r requirements.txt

خطوات التشغيل
فعّل التحقق بخطوتين على حساب Gmail.

أنشئ App Password.

صدّر بياناتك:
export KL_EMAIL="you@gmail.com"
export KL_PASSWORD="your_app_password"
شغّل:

python clogger.py
الملفات
الملف	الوصف
keylogger.py	النسخة الأولية (كما وردت)
keylogger_improved.py	نسخة محسّنة وآمنة
clogger.py	نقطة التشغيل
config.example.py	نموذج إعدادات



🎯 Improvements over initial version
Issue	Fix
Password hard-coded in code	Read from environment variables
No logging	File-based logging added
Unbounded log memory	Buffer size limit
No exception handling in SMTP	try/except + SSL context
No shutdown mechanism	stop() method
No empty-message check	Skips empty reports
Blocking SMTP call	Timeout + context manager

```bash
export KL_EMAIL="you@gmail.com"
export KL_PASSWORD="your_app_password"
