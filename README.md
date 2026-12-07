<div align="center">

# VOIDSEC SCANER

### Website review · Server exposure checks · Local database search

**A focused security toolkit for systems you own or are authorized to assess.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-39FF14?style=for-the-badge&logo=python&logoColor=white&labelColor=07100c)](https://www.python.org/)
[![Windows](https://img.shields.io/badge/Windows-Desktop-39FF14?style=for-the-badge&logo=windows&logoColor=white&labelColor=07100c)](#windows-app)
[![Languages](https://img.shields.io/badge/FA-EN-39FF14?style=for-the-badge&labelColor=07100c)](#languages)
[![License](https://img.shields.io/badge/Use-Authorized%20only-39FF14?style=for-the-badge&labelColor=07100c)](#responsible-use)

[English](#english) · [فارسی](#فارسی) · [Features](#what-it-does) · [Quick start](#quick-start) · [Responsible use](#responsible-use)

</div>

---

<a id="english"></a>

## A clear view of your security surface

VoidSec Scaner is a small Windows desktop toolkit with a bilingual interface, dark and light themes, and exportable reports. Pick a module from the start menu:

| Module | What it checks |
|:--|:--|
| **Site scanner** | Crawls up to 60 same-host public pages and reports observations about security headers, cookies, forms, mixed content, and technology disclosure. |
| **Server scanner** | Checks 24 common TCP ports on an IPv4 or IPv6 address and highlights potentially exposed database, remote-access, file-sharing, and plaintext services. |
| **DB search** | Searches supported local files and SQLite databases with the existing command-line tool. |

> Findings are signals to review. A reachable service or missing header alone does not prove a vulnerability, and these checks cannot find every issue.

## What it does

- **Bilingual desktop UI:** Persian and English, Vazir font when installed, dark and light themes.
- **Site review:** same-host crawl, security-header checks, cookie attributes, form configuration, mixed HTTP/HTTPS resources, and informational server headers.
- **Server exposure review:** a bounded list of common TCP ports, basic SSH/HTTP observations, and TLS handshake details on common HTTPS ports.
- **Readable reports:** severity, finding name, type, port/page, details, and evidence; export as JSON or TXT.
- **Local DB search:** the existing `voidsec_search.py` command-line tool searches text, CSV/TSV, JSON, SQLite, and optionally XLSX files.
- **No exploit or login attempts:** scanners make ordinary low-impact requests and do not submit website forms or attempt credentials.

## Quick start

### Windows app

1. Install Python 3.10 or newer with **Tkinter** enabled.
2. From the project folder, run:

   ```powershell
   py app.py
   ```

   Or double-click `run_app.bat`.
3. Choose **Server scanner** or **Site scanner** from the menu.

### Build a standalone `.exe`

```powershell
py -m pip install -r requirements-app.txt
.\build_windows.ps1
```

The build script creates `dist\VoidSec Scaner.exe` with the supplied app icon. The executable is not committed to the source tree; build it locally from source.

### DB search CLI

```powershell
py voidsec_search.py
```

For `.xlsx` files, install the optional dependency:

```powershell
py -m pip install openpyxl
```

## Server scan scope

The server module accepts an IP address (not a hostname) and checks only 24 common **TCP** ports. It does not scan UDP or every port. If a database or management service is reachable, the report recommends reviewing firewall rules and access restrictions. That is an exposure observation, not a confirmed exploit path.

The TLS check records a basic handshake observation. It does not validate the certificate hostname or audit every TLS version and cipher. Use a full configuration audit for a complete server assessment.

## Site scan scope

The site module follows same-host links up to a page limit and uses GET requests. It does not submit forms, brute-force paths, or exploit findings. A connection failure means no pages were reviewed; it is not a clean scan result.

## Project layout

```text
VoidSec/
├── app.py                     # Tkinter desktop app
├── modules/
│   ├── site_scan.py           # Low-impact same-host website review
│   └── server_scan.py         # Bounded common TCP-port review
├── assets/voidsec-logo.png.b64 # Logo source asset
├── VoidSec-Site-Scaner.ico.b64 # Windows icon source asset
├── voidsec_search.py          # Local file/database search CLI
├── requirements-app.txt       # PyInstaller for Windows packaging
├── run_app.bat
└── build_windows.ps1
```

## Responsible use

Use the scanners only on websites and servers you own or have explicit permission to assess. Keep scans within the scope and rate limits approved by the system owner. Review each observation manually before treating it as a vulnerability.

---

<a id="فارسی"></a>

## راهنمای فارسی

VoidSec Scaner یک برنامهٔ دسکتاپ ویندوزی با رابط فارسی و انگلیسی، پوستهٔ تاریک و روشن و خروجی JSON یا TXT است. پس از اجرا از منوی اصلی یکی از دو بخش را انتخاب کن:

| بخش | چه چیزی را بررسی می‌کند؟ |
|:--|:--|
| **اسکن وب‌سایت** | تا ۶۰ صفحهٔ هم‌دامنه را می‌خواند و هدرهای امنیتی، کوکی‌ها، فرم‌ها، محتوای HTTP/HTTPS و اطلاعات قابل‌مشاهدهٔ سرور را بررسی می‌کند. |
| **اسکن سرور** | ۲۴ پورت رایج TCP را روی IP نسخهٔ ۴ یا ۶ بررسی می‌کند و سرویس‌های دیتابیس، دسترسی راه‌دور، اشتراک فایل و سرویس‌های بدون رمزنگاری را گزارش می‌دهد. |
| **جستجوی DB** | ابزار خط فرمان موجود، فایل‌های محلی و پایگاه‌های SQLite را جستجو می‌کند. |

> این گزارش‌ها سرنخ‌هایی برای بازبینی هستند؛ بازبودن پورت یا نبودن یک هدر به‌تنهایی آسیب‌پذیری قطعی را ثابت نمی‌کند و این بررسی‌ها همهٔ ایرادها را پیدا نمی‌کنند.

### اجرای برنامه در ویندوز

۱. Python نسخهٔ ۳.۱۰ یا جدیدتر را با Tkinter نصب کن.

۲. در پوشهٔ پروژه اجرا کن:

```powershell
py app.py
```

یا فایل `run_app.bat` را دوبار کلیک کن. برای انتخاب IP در بخش سرور باید تأیید کنی که مالک سرور هستی یا مجوز صریح اسکن آن را داری.

### ساخت فایل اجرایی ویندوز

```powershell
py -m pip install -r requirements-app.txt
.\build_windows.ps1
```

فایل `dist\VoidSec Scaner.exe` ساخته می‌شود و آیکون برنامه را دارد. فایل اجرایی در مخزن منبع قرار نمی‌گیرد؛ از کد منبع خودت آن را بساز.

### محدودهٔ اسکن سرور

اسکن سرور فقط IP می‌پذیرد و به ۲۴ پورت رایج TCP محدود است؛ UDP و همهٔ پورت‌ها را بررسی نمی‌کند. ورود، حدس گذرواژه و اکسپلویت انجام نمی‌شود. اگر سرویس مدیریتی یا دیتابیس در دسترس باشد، گزارش پیشنهاد می‌دهد قوانین فایروال و محدودیت دسترسی را بازبینی کنی.

### محدودهٔ اسکن سایت

اسکن سایت فقط صفحه‌های هم‌دامنه را با درخواست GET می‌خواند و فرم‌ها را ارسال نمی‌کند. اگر سایت دریافت نشود، هیچ صفحه‌ای بررسی نشده است؛ این وضعیت به معنی نتیجهٔ امن نیست.

### استفادهٔ مسئولانه

فقط سایت‌ها و سرورهایی را اسکن کن که مالک آن‌ها هستی یا برای بررسی‌شان مجوز صریح داری. گزارش را پیش از اعلام وجود آسیب‌پذیری، دستی بررسی کن.

---

<div align="center">

**VoidSec · Learn ethically. Build responsibly.**

[Telegram channel](https://t.me/VoidSec79) · [Telegram bot](https://t.me/VoidSec79_Bot) · [GitHub profile](https://github.com/ZeroTrace79)

</div>

