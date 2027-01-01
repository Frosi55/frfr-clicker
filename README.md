# FrFr Clicker

An auto clicker for Windows. It clicks the mouse or a keyboard key at the speed you set, and a hotkey starts and stops it even inside a game.

English and Arabic interface, light and dark mode.

[العربية](#بالعربي)

## Before you use it

Some online games ban auto clickers and may ban the account using one. **Check the game's rules first.**

The app has nothing that hides it from anti-cheat systems, and it adds no randomness to avoid detection.

## Download

Get `FrFrClicker.exe` from the [latest release](../../releases/latest) and run it. Nothing to install. The exe is not code-signed, so SmartScreen may warn you the first time: click **More info** then **Run anyway**.

## Features

- **Speed in two ways:** clicks per second or minute, or the time between clicks. A line next to it converts between the two.
- **What it presses:** left, middle or right mouse button, with a double-click option, or a keyboard key.
- **Where it clicks:** at the mouse, or at a fixed spot you pick.
- **Hotkey:** F6 by default. You can change it to any key or a side mouse button. It works as on/off, or only while held.
- **Limit:** until you stop it, or after a number of clicks or a set time.
- **Status box:** a small box above all windows, green with ACTIVE while clicking and red with OFF when stopped. Clicks pass through it, and you can turn it off or move it to another corner.
- **Mini mode:** a small bar with the speed, button, hotkey and status.

## Ways to stop it

All of these always work:

1. The hotkey.
2. The **Stop** button in the app.
3. **Alt + Tab**.
4. Moving the mouse to the top-left corner of the screen.

When you start it from the **Start** button, it waits one second so you can move the mouse. It never clicks on its own window.

## Notes

- If a game runs as administrator, Windows stops normal apps from reading keys inside it. Run FrFr Clicker as administrator too.
- The status box shows over Borderless and Windowed games. It may not show over exclusive Fullscreen, but clicking and the hotkey still work.
- Settings are saved in `%LOCALAPPDATA%\FrFr Clicker\config.json`.

## Build from source

```powershell
.\build.ps1
```

The exe ends up in `dist\FrFrClicker.exe` with its SHA-256 next to it.

---

<div dir="rtl">

## بالعربي

أوتو كلكر للويندوز. يضغط بالماوس أو بزر من الكيبورد بالسرعة اللي تحددها، وتشغّله وتوقفه بزر اختصار يشتغل حتى وانت داخل اللعبة.

الواجهة بالإنجليزي، وتقدر تحولها للعربي من زر اللغة فوق. وفيها وضع فاتح وداكن.

### التحميل

نزّل `FrFrClicker.exe` من [آخر إصدار](../../releases/latest) وشغّله، ما يحتاج تثبيت. الملف مو موقّع، فممكن SmartScreen ينبهك أول مرة: اضغط **More info** وبعدها **Run anyway**.

### تنبيه قبل الاستخدام

بعض الألعاب الأونلاين تمنع الأوتو كلكر، وممكن تبند الحساب اللي يستخدمه. **شيك على قوانين اللعبة قبل ما تستخدمه فيها.**

البرنامج ما فيه أي شي يخفيه عن أنظمة مكافحة الغش، ولا يضيف عشوائية للضغطات عشان ما ينكشف.

### المميزات

- **السرعة بطريقتين:**
  - عدد: كم ضغطة في الثانية أو الدقيقة.
  - مدة: كم الوقت بين كل ضغطة والثانية، بالملي ثانية أو الثانية أو الدقيقة.
  - جنبها سطر يحوّل لك بين الاثنين.
- **وش يضغط:**
  - ماوس: يسار أو وسط أو يمين، مع خيار دبل كلك.
  - كيبورد: تختار زر يتكرر ضغطه.
- **وين يضغط:** مكان الماوس، أو مكان ثابت تحدده بكلك.
- **زر الاختصار:** الافتراضي F6، وتقدر تغيّره لأي زر في الكيبورد أو لزر الماوس الجانبي. وله وضعين:
  - **تشغيل/إيقاف:** تضغطه مرة يشتغل، ومرة ثانية يوقف.
  - **مسك:** يضغط بس وانت ماسك الزر.
- **الحد:** يضغط لين توقفه، أو يوقف لحاله بعد عدد ضغطات أو بعد وقت.
- **مربع الحالة:** مربع صغير فوق كل النوافذ، أخضر مكتوب فيه ACTIVE وهو يضغط، وأحمر OFF وهو واقف.
  - الضغطات تعدي من خلاله وما يخرب عليك.
  - تقدر تطفيه أو تغيّر زاويته من الإعدادات.
- **الوضع المصغّر:** شريط صغير فيه السرعة والزر والاختصار والحالة، وتقدر تثبته فوق كل النوافذ.
- **حساباتي:** صفحة فيها روابط حساباتي.

### طرق الإيقاف

عشان ما يفلت منك أبد، فيه أكثر من طريقة توقفه، وكلها شغالة دايمًا:

1. زر الاختصار (F6 أو اللي اخترته).
2. زر **Stop** في البرنامج.
3. **Alt + Tab**.
4. تودّي الماوس لزاوية الشاشة فوق يسار.

ولما تشغّله من زر **Start** في البرنامج، يبدأ بعد ثانية عشان تلحق تودّي الماوس للمكان اللي تبيه.

والبرنامج ما يضغط على نفسه أبد: إذا الماوس فوق نافذة FrFr Clicker ينتظر لين تبعده، فزر **Stop** يبقى شغال دايمًا.

### ملاحظات

- إذا اللعبة شغالة كمدير، الويندوز يمنع البرامج العادية تقرا الأزرار فيها، فزر الاختصار ما يشتغل داخلها. في هالحالة شغّل FrFr Clicker كمدير بعد.
- مربع الحالة يطلع فوق الألعاب اللي شغالة في وضع Borderless أو Windowed. في وضع Fullscreen الكامل ممكن ما يطلع، بس الضغط والاختصار يشتغلون عادي.
- الإعدادات تنحفظ في `%LOCALAPPDATA%\FrFr Clicker\config.json`.

### التشغيل من الكود

يحتاج Python 3.10 أو أحدث، وويندوز 10 أو 11 (مع WebView2، وهو موجود في الويندوز عادة).

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python main.py
```

### بناء ملف exe بنفسك

```powershell
.\build.ps1
```

الملف يطلع في `dist\FrFrClicker.exe`، والسكربت يطبع بصمة SHA-256 حقته ويحفظها في `dist\SHA256.txt`. تقدر تقارنها مع البصمة المكتوبة في صفحة الإصدار عشان تتأكد إن الملف ما تغيّر:

```powershell
Get-FileHash .\FrFrClicker.exe -Algorithm SHA256
```

### هيكل المشروع

```
main.py                  نقطة التشغيل
frfrclicker/app.py       نافذة البرنامج والربط مع الواجهة
frfrclicker/engine.py    الإعدادات وحلقة الضغط والحدود
frfrclicker/watch.py     زر الاختصار وطرق الإيقاف ومربع الحالة
frfrclicker/native.py    أوامر الويندوز للماوس والكيبورد
frfrclicker/keys.py      أسماء الأزرار
frfrclicker/paths.py     الإعدادات والمسارات
web/i18n.js              نصوص الواجهة بالإنجليزي والعربي
web/                     الواجهة
assets/                  الأيقونة
```

</div>
