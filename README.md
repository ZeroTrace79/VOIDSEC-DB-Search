<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:020403,50:064e3b,100:39FF14&height=230&section=header&text=VOIDSEC%20DB%20SEARCH&fontSize=52&fontColor=ffffff&fontAlignY=38&animation=fadeIn&desc=Cyber-Green%20Local%20Search%20for%20Files%20%26%20Databases&descSize=16&descAlignY=60" width="100%"/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=17&duration=2800&pause=1000&color=39FF14&center=true&vCenter=true&width=640&lines=Search+CSV+%7C+TSV+%7C+TXT+%7C+XLSX+%7C+JSON+%7C+SQLite;Cyber+Green+Terminal+UI+%2B+TXT+Reports;Persian+%26+Arabic+Aware+Search;Nothing+Stays+In+The+Dark." />

<br/>

<img src="https://img.shields.io/badge/PYTHON-3.10+-39FF14?style=for-the-badge&logo=python&logoColor=white&labelColor=050505"/>
<img src="https://img.shields.io/badge/DEPENDENCIES-ZERO-39FF14?style=for-the-badge&labelColor=050505"/>
<img src="https://img.shields.io/badge/MODE-LOCAL%20ONLY-39FF14?style=for-the-badge&labelColor=050505"/>
<img src="https://img.shields.io/badge/ACCESS-READ%20ONLY-39FF14?style=for-the-badge&labelColor=050505"/>

<br/><br/>

<a href="#guide-en"><img src="https://img.shields.io/badge/📘_FULL_GUIDE-ENGLISH-39FF14?style=for-the-badge&labelColor=050505"/></a>
<a href="#guide-fa"><img src="https://img.shields.io/badge/📗_راهنمای_کامل-فارسی-39FF14?style=for-the-badge&labelColor=050505"/></a>

</div>

---

## `01` — OVERVIEW

**VOIDSEC DB Search** is a fast, local command-line search tool with a **cyber-green terminal UI**. Point it at a folder, type a keyword, and it scans every supported file and database inside. It shows you exactly where each match lives (**file, location, row, matching columns and a preview**) and saves a **VoidSec-branded TXT report**.

```bash
$ voidsec --about
Cyber green.  Neon gradient logo, live progress bar, highlighted matches.
Local.        Nothing is uploaded or transmitted.
Read-only.    SQLite databases are opened in read-only mode.
Multi-core.   Files are scanned in parallel with a thread pool.
Reports.      Every search with results is saved as a TXT report.
```

> Built for files and databases **you own or are authorized to inspect.**

---

## `02` — INTERACTIVE MENU

Run it and you get a clean two-option menu:

```text
██╗   ██╗ ██████╗ ██╗██████╗ ███████╗███████╗ ██████╗
██║   ██║██╔═══██╗██║██╔══██╗██╔════╝██╔════╝██╔════╝
██║   ██║██║   ██║██║██║  ██║███████╗█████╗  ██║
╚██╗ ██╔╝██║   ██║██║██║  ██║╚════██║██╔══╝  ██║
 ╚████╔╝ ╚██████╔╝██║██████╔╝███████║███████╗╚██████╗
  ╚═══╝   ╚═════╝ ╚═╝╚═════╝ ╚══════╝╚══════╝ ╚═════╝
DB SEARCH  ·  LOCAL EDITION  ·  NOTHING STAYS IN THE DARK

╭─ MAIN MENU ───────────────────────────────────╮
│ [1]  ▶ DB Search                              │
│ [2]  ■ Exit                                   │
╰───────────────────────────────────────────────╯
❯ Select an option:
```

<div align="center">

| OPTION | ACTION |
|:---:|:---|
| **`1`** | **DB Search**: choose a folder, enter a query, watch the live scan, get results and a TXT report |
| **`2`** | **Exit**: close the program |

</div>

The last folder you used is remembered, so repeat searches only need a new keyword.

---

## `03` — FEATURES

<div align="center">

| | FEATURE | DETAILS |
|:---:|:---|:---|
| 🟢 | **Cyber-green terminal UI** | Neon gradient logo, green boxes, live progress bar with spinner |
| ✨ | **Highlighted matches** | Your keyword is highlighted in neon green inside every result |
| 📝 | **TXT reports** | Auto-saved in `voidsec_reports/` with a VoidSec-branded template |
| ⚡ | **Parallel scanning** | Thread pool, up to 8 workers |
| 🗂️ | **Recursive search** | Walks the whole folder tree, skips hidden folders and symlinks |
| 🔤 | **Smart normalization** | Case-insensitive, Persian/Arabic Yeh & Kaf unification, diacritics removed |
| 🧬 | **Encoding detection** | UTF-8, UTF-8 BOM, UTF-16, CP1256, Windows-1252 |
| 🧱 | **Delimiter detection** | Comma, semicolon, tab and pipe sniffed automatically |
| 🔒 | **Read-only SQLite** | Source databases can never be modified |
| 🛡️ | **Fault tolerant** | Broken files are skipped and reported, the scan continues |
| ⛔ | **Cancel anytime** | Press `Ctrl+C` during a scan to cancel and return to the menu |

</div>

---

## `04` — SUPPORTED FORMATS

<div align="center">

| FORMAT | EXTENSIONS | NOTES |
|:---:|:---|:---|
| 📄 Text / Delimited | `.csv` `.tsv` `.txt` | Streamed row-by-row |
| 📊 Excel | `.xlsx` | Read-only mode, all sheets (needs `openpyxl`) |
| 🧾 JSON | `.json` | Nested objects and arrays |
| 🗄️ SQLite | `.db` `.sqlite` `.sqlite3` | Every table, every column |

</div>

---

## `05` — QUICK START

```powershell
git clone https://github.com/ZeroTrace79/VOIDSEC-DB-Search.git
cd VOIDSEC-DB-Search
py voidsec_search.py
```

> No packages needed. Only for Excel files: `py -m pip install openpyxl`
>
> New to this? Follow the step-by-step guide below. 👇

---

<a id="guide-en"></a>

## `06` — FULL GUIDE (ENGLISH) 📘

> No experience needed. Just follow the steps one by one. ✨

### 🟢 Step 1: Install Python

1. Go to **https://www.python.org/downloads/** and download the latest Python (3.10 or newer).
2. Run the installer.
3. ⚠️ **IMPORTANT:** on the first screen, check **"Add Python to PATH"**, then click **Install Now**.
4. To verify, open a terminal and type:

```powershell
py --version
```

You should see something like `Python 3.12.x`. ✅

> 💡 **How do I open a terminal?** Press `Win + R`, type `cmd`, press Enter. For the best colors use **Windows Terminal** or **PowerShell** from the Start menu.

### 🟢 Step 2: Download the project

**Option A: Download ZIP (easiest)**

1. Click the green **`<> Code`** button at the top of this page.
2. Click **Download ZIP**.
3. Right-click the ZIP file and choose **Extract All**.

**Option B: Git**

```powershell
git clone https://github.com/ZeroTrace79/VOIDSEC-DB-Search.git
```

### 🟢 Step 3: Open a terminal inside the project folder

1. Open the extracted folder (the one that contains `voidsec_search.py`).
2. Click the **address bar** of the folder window, type `cmd` and press **Enter**.

A black window opens, already inside the right folder. ✅

### 🟢 Step 4 (optional): Excel support

Only needed if you want to search `.xlsx` files:

```powershell
py -m pip install openpyxl
```

> 💡 Everything else (CSV, TXT, JSON, SQLite) works without installing anything.

### 🟢 Step 5: Run the tool

```powershell
py voidsec_search.py
```

You will see the cyber-green menu:

```text
  [1] ▶ DB Search
  [2] ■ Exit
```

### 🟢 Step 6: Search

1. Type `1` and press **Enter**.
2. **Target folder:** paste the path of the folder you want to search, for example `D:\MyData`.

   > 💡 Tip: in File Explorer, click the address bar, copy the path, and paste it into the terminal (right-click pastes in `cmd`).

3. **Search query:** type what you are looking for, for example `john` or `علی`.
4. Watch the live progress bar. 🔎
5. Matches are shown on screen with your keyword highlighted.
6. Press **Enter** to go back to the menu, search again, or type `2` to exit.

### 🟢 Step 7: Open your TXT report

After every search with results, a report is saved automatically in the **`voidsec_reports`** folder next to the program:

```text
voidsec_reports/VoidSec_Report_20261104_153045.txt
```

Open it with Notepad or any text editor. Each report contains:

| Section | Meaning |
|:---|:---|
| **Header** | VoidSec logo and report title |
| **Scan Summary** | Target, query, files scanned, matches, errors, duration |
| **File blocks** | For each file: path, location, row, matching columns, preview |
| **Skipped files** | Files that could not be read, with the reason |

> 💡 Tip: use a monospaced font (Consolas, Cascadia Mono) so the boxes look perfect.

### 🎨 Customize the colors

Open `voidsec_search.py` and find these lines near the top:

```python
NEON, GREEN, DEEP = (57, 255, 20), (0, 230, 100), (0, 150, 70)   # cyber green
```

Each color is `(Red, Green, Blue)` from 0 to 255. Change the numbers, save, and run again. Want a different vibe? Try a cyan-green like `(0, 255, 180)` for `NEON`.

### 🛠️ Troubleshooting

| Problem | Solution |
|:---|:---|
| `'py' is not recognized` | Try `python` instead of `py`. If that fails, reinstall Python and check **Add Python to PATH**. |
| Strange characters like `←[38;2;...` instead of colors | Your terminal is too old. Use **Windows Terminal** or **PowerShell** on Windows 10/11. |
| `XLSX needs openpyxl` | Run: `py -m pip install openpyxl` |
| `pip` permission error | Run: `py -m pip install --user openpyxl` |
| `Folder not found` | Check the path. Remove extra spaces. |
| `Matches 0` | Try a shorter keyword. Search matches **parts** of words and ignores case. |
| Persian text looks reversed in the terminal | That is a terminal display limitation. Read the TXT report in a text editor instead. |
| A file shows an error | That file is corrupted, locked or password-protected. The scan continues with the others. |
| Linux / macOS | Use `python3` instead of `py` everywhere. |

---

<a id="guide-fa"></a>

## `07` — راهنمای کامل (فارسی) 📗

<div dir="rtl" align="right">

> نیازی به تجربه قبلی نیست. فقط قدم‌به‌قدم جلو برو. ✨

### 🟢 قدم ۱: نصب پایتون

۱. برو به **https://www.python.org/downloads/** و آخرین نسخه‌ی پایتون (۳.۱۰ یا بالاتر) رو دانلود کن.

۲. فایل نصب رو اجرا کن.

۳. ⚠️ **خیلی مهم:** تو صفحه‌ی اول، تیک **Add Python to PATH** رو بزن و بعد روی **Install Now** کلیک کن.

۴. برای اطمینان، یه ترمینال باز کن و بنویس:

</div>

```powershell
py --version
```

<div dir="rtl" align="right">

اگه چیزی شبیه `Python 3.12.x` دیدی، همه‌چی درسته. ✅

> 💡 **ترمینال رو چطور باز کنم؟** کلیدهای `Win + R` رو بزن، بنویس `cmd` و Enter بزن. برای بهترین رنگ‌ها از **Windows Terminal** یا **PowerShell** تو منوی Start استفاده کن.

### 🟢 قدم ۲: دانلود پروژه

**روش اول: دانلود ZIP (ساده‌ترین)**

۱. بالای همین صفحه روی دکمه‌ی سبز **`<> Code`** کلیک کن.

۲. روی **Download ZIP** بزن.

۳. روی فایل ZIP راست‌کلیک کن و **Extract All** رو بزن.

**روش دوم: با Git**

</div>

```powershell
git clone https://github.com/ZeroTrace79/VOIDSEC-DB-Search.git
```

<div dir="rtl" align="right">

### 🟢 قدم ۳: باز کردن ترمینال داخل پوشه‌ی پروژه

۱. پوشه‌ی اکسترکت‌شده رو باز کن (همونی که `voidsec_search.py` توشه).

۲. روی **نوار آدرس** بالای پنجره کلیک کن، بنویس `cmd` و **Enter** بزن.

یه پنجره‌ی مشکی باز می‌شه که از همون اول تو پوشه‌ی درسته. ✅

### 🟢 قدم ۴ (اختیاری): پشتیبانی از اکسل

فقط اگه می‌خوای تو فایل‌های `.xlsx` جستجو کنی لازمه:

</div>

```powershell
py -m pip install openpyxl
```

<div dir="rtl" align="right">

> 💡 بقیه‌ی فرمت‌ها (CSV، TXT، JSON، SQLite) بدون نصب هیچ چیزی کار می‌کنن.

### 🟢 قدم ۵: اجرای برنامه

</div>

```powershell
py voidsec_search.py
```

<div dir="rtl" align="right">

منوی سبز سایبری برنامه رو می‌بینی:

</div>

```text
  [1] ▶ DB Search
  [2] ■ Exit
```

<div dir="rtl" align="right">

### 🟢 قدم ۶: جستجو

۱. عدد `1` رو بزن و **Enter** کن.

۲. **Target folder:** مسیر پوشه‌ای که می‌خوای توش جستجو کنی رو وارد کن، مثلاً `D:\MyData`.

> 💡 نکته: تو File Explorer روی نوار آدرس کلیک کن، مسیر رو کپی کن و تو ترمینال paste کن (تو `cmd` راست‌کلیک یعنی paste).

۳. **Search query:** چیزی که دنبالشی رو بنویس، مثلاً `john` یا `علی`.

۴. نوار پیشرفت زنده رو تماشا کن. 🔎

۵. نتایج با هایلایت کلمه‌ی جستجو رو صفحه نشون داده می‌شن.

۶. با **Enter** برمی‌گردی به منو. می‌تونی دوباره جستجو کنی یا با `2` خارج بشی.

### 🟢 قدم ۷: باز کردن گزارش TXT

بعد از هر جستجویی که نتیجه داشته باشه، یه گزارش خودکار تو پوشه‌ی **`voidsec_reports`** کنار برنامه ذخیره می‌شه:

</div>

```text
voidsec_reports/VoidSec_Report_20261104_153045.txt
```

<div dir="rtl" align="right">

فایل رو با Notepad یا هر ویرایشگر متنی باز کن. گزارش این بخش‌ها رو داره:

| بخش | معنی |
|:---|:---|
| **Header** | لوگوی VoidSec و عنوان گزارش |
| **Scan Summary** | مسیر، عبارت جستجو، تعداد فایل‌ها، نتایج، خطاها و مدت زمان |
| **File blocks** | برای هر فایل: مسیر، نوع منبع، ردیف، ستون‌های مطابق و پیش‌نمایش |
| **Skipped files** | فایل‌هایی که خونده نشدن، همراه با دلیل |

> 💡 نکته: برای اینکه کادرها کامل و قشنگ دیده بشن، فونت مونواسپیس (Consolas یا Cascadia Mono) استفاده کن.

### 🎨 عوض کردن رنگ‌ها

فایل `voidsec_search.py` رو باز کن و این خط رو نزدیک بالای فایل پیدا کن:

</div>

```python
NEON, GREEN, DEEP = (57, 255, 20), (0, 230, 100), (0, 150, 70)   # cyber green
```

<div dir="rtl" align="right">

هر رنگ به شکل `(قرمز, سبز, آبی)` با اعداد ۰ تا ۲۵۵ نوشته می‌شه. عددها رو عوض کن، ذخیره کن و دوباره اجرا کن. اگه حال‌وهوای دیگه‌ای می‌خوای، برای `NEON` مثلاً `(0, 255, 180)` رو امتحان کن.

### 🛠️ رفع مشکلات رایج

| مشکل | راه‌حل |
|:---|:---|
| `'py' is not recognized` | به‌جای `py` بنویس `python`. اگه نشد، پایتون رو دوباره نصب کن و تیک **Add Python to PATH** رو بزن. |
| به‌جای رنگ، کاراکترهای عجیب مثل `←[38;2;...` می‌بینی | ترمینالت قدیمیه. تو ویندوز ۱۰ و ۱۱ از **Windows Terminal** یا **PowerShell** استفاده کن. |
| `XLSX needs openpyxl` | این رو بزن: `py -m pip install openpyxl` |
| خطای دسترسی موقع نصب `pip` | این رو بزن: `py -m pip install --user openpyxl` |
| `Folder not found` | مسیر رو چک کن. فاصله‌ی اضافه نذار. |
| `Matches 0` | کلمه‌ی کوتاه‌تری امتحان کن. جستجو بخشی از کلمه رو هم پیدا می‌کنه و به حروف بزرگ و کوچک حساس نیست. |
| متن فارسی تو ترمینال برعکس نمایش داده می‌شه | این محدودیت نمایش خود ترمینال ویندوزه. گزارش TXT رو با ویرایشگر متنی باز کن تا درست ببینی. |
| یه فایل خطا داد | اون فایل خراب، قفل‌شده یا رمزدار هست. اسکن بقیه‌ی فایل‌ها ادامه پیدا می‌کنه. |
| لینوکس / مک | همه‌جا به‌جای `py` بنویس `python3`. |

</div>

---

## `08` — SAMPLE REPORT

```text
╔══════════════════════════════════════════════════════════════════════════════╗
║ ██╗   ██╗ ██████╗ ██╗██████╗ ███████╗███████╗ ██████╗                        ║
║ ...                                                                          ║
║           DB SEARCH  ·  LOCAL EDITION  ·  NOTHING STAYS IN THE DARK          ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                 SEARCH REPORT                                ║
╚══════════════════════════════════════════════════════════════════════════════╝

┏━━ SCAN SUMMARY ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
┃  Generated           : 2026-11-04 15:30:45
┃  Target              : D:\MyData
┃  Query               : example
┃  Files scanned       : 12
┃  Total matches       : 4
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

┏━━ [01] customers.csv  ·  3 match(es)
┃  path: D:\MyData\customers.csv
┣─────────────────────────────────────────────────────────────────────────────
┃  #1    CSV/TXT  ·  row 5
┃        columns : name
┃        preview : name: example corp | city: Berlin
┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## `09` — HOW IT WORKS

```text
   ┌────────────┐     ┌──────────────┐     ┌───────────────┐     ┌──────────────┐
   │  Pick a    │ ──▶ │  Find all    │ ──▶ │  Scan files   │ ──▶ │  Show hits & │
   │  folder    │     │  supported   │     │  in parallel  │     │  save TXT    │
   └────────────┘     │  files       │     │  (normalized) │     │  report      │
                      └──────────────┘     └───────────────┘     └──────────────┘
```

1. Your query is normalized (case, Persian/Arabic letter variants, diacritics).
2. Every cell, field or column value is normalized the same way and compared as a substring.
3. Matches are collected with their file, location, row number and matching column names.
4. Results are highlighted on screen and written to a TXT report.

---

## `10` — PRINCIPLES

<div align="center">

<img src="https://img.shields.io/badge/01-LEGAL%20AUTHORIZATION-064e3b?style=flat-square"/>
<img src="https://img.shields.io/badge/02-RESPONSIBLE%20USE-064e3b?style=flat-square"/>
<img src="https://img.shields.io/badge/03-RESPECT%20%26%20PRIVACY-064e3b?style=flat-square"/>
<img src="https://img.shields.io/badge/04-LOCAL%20ONLY-064e3b?style=flat-square"/>

</div>

- Use this tool **only** on data you own or are explicitly authorized to inspect.
- Never use it to look up or expose other people's personal data.
- It never uploads, transmits or modifies your data.
- Knowledge comes with responsibility.

---

## `11` — ROADMAP

- [x] Interactive menu (DB Search / Exit)
- [x] Cyber-green terminal UI with live progress
- [x] VoidSec-branded TXT reports
- [x] CSV, TSV, TXT, XLSX, JSON, SQLite support
- [x] Persian / Arabic normalization
- [x] Full guide in English and Persian
- [ ] Optional read-only MySQL / MariaDB connector for databases you administer

---

## `12` — CONNECT

<div align="center">

<a href="https://github.com/ZeroTrace79">
<img src="https://img.shields.io/badge/GitHub-ZeroTrace79-39FF14?style=for-the-badge&logo=github&logoColor=white&labelColor=050505"/>
</a>

<br/><br/>

**Found a bug or have an idea? Open an issue or send a pull request.**

</div>

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:39FF14,50:064e3b,100:020403&height=120&section=footer"/>

### `NOTHING STAYS IN THE DARK`

<sub>ZeroTrace79 © 2026 · Learn Ethically. Build Responsibly.</sub>

</div>
