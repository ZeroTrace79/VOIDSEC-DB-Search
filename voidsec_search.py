#!/usr/bin/env python3
"""VOIDSEC DB Search - colorful local search for files and databases you own
or are explicitly authorized to inspect. 100% local, read-only, no dependencies
(XLSX support needs: pip install openpyxl)."""
from __future__ import annotations
import csv, io, json, os, re, shutil, sqlite3, sys, textwrap, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

# ───────────────────────── console / colors ─────────────────────────
if os.name == "nt":
    os.system("")  # enables ANSI colors in Windows 10/11 terminals
for _s in (sys.stdout, sys.stderr):
    try: _s.reconfigure(encoding="utf-8")
    except Exception: pass

RESET = "\033[0m"
NEON, GREEN, DEEP = (57, 255, 20), (0, 230, 100), (0, 150, 70)   # cyber green
MINT, WHITE, GRAY = (150, 255, 200), (245, 248, 252), (110, 130, 120)
RED = (255, 85, 85)  # used only for errors
ANSI = re.compile(r"\033\[[0-9;]*m")

def c(text, rgb, bold=False):
    return f"\033[{'1;' if bold else ''}38;2;{rgb[0]};{rgb[1]};{rgb[2]}m{text}{RESET}"

def grad(text, stops):
    n = max(len(text) - 1, 1); out = []
    for i, ch in enumerate(text):
        t = i / n * (len(stops) - 1); k = min(int(t), len(stops) - 2); f = t - k
        r, g, b = (round(stops[k][j] + (stops[k + 1][j] - stops[k][j]) * f) for j in range(3))
        out.append(f"\033[1;38;2;{r};{g};{b}m{ch}")
    return "".join(out) + RESET

def hl(text, query):
    """Highlight the query inside text (case-insensitive)."""
    q = query.strip()
    if not q: return text
    return re.sub(re.escape(q), lambda m: f"\033[1;30;48;2;57;255;20m{m.group(0)}{RESET}", text, flags=re.I)

def vis(s): return len(ANSI.sub("", s))
def width(): return max(60, min(shutil.get_terminal_size((100, 30)).columns - 2, 110))

LOGO = r'''
██╗   ██╗ ██████╗ ██╗██████╗ ███████╗███████╗ ██████╗
██║   ██║██╔═══██╗██║██╔══██╗██╔════╝██╔════╝██╔════╝
██║   ██║██║   ██║██║██║  ██║███████╗█████╗  ██║
╚██╗ ██╔╝██║   ██║██║██║  ██║╚════██║██╔══╝  ██║
 ╚████╔╝ ╚██████╔╝██║██████╔╝███████║███████╗╚██████╗
  ╚═══╝   ╚═════╝ ╚═╝╚═════╝ ╚══════╝╚══════╝ ╚═════╝'''
TAG = "DB SEARCH  ·  LOCAL EDITION  ·  NOTHING STAYS IN THE DARK"

def banner():
    print()
    for line in LOGO.strip("\n").splitlines():
        print("  " + grad(line, [NEON, GREEN, DEEP]))
    print("  " + grad(TAG, [MINT, NEON, GREEN]))
    print("  " + c("─" * 56, GRAY))

def box(title, lines, color=GREEN, w=None):
    w = w or min(width(), 78)
    top = f"╭─ {title} " + "─" * max(w - len(title) - 5, 1) + "╮"
    print(c(top, color, True))
    for ln in lines:
        pad = " " * max(w - 4 - vis(ln), 0)
        print(c("│", color) + " " + ln + pad + " " + c("│", color))
    print(c("╰" + "─" * (w - 2) + "╯", color, True))

# ───────────────────────── search engine ─────────────────────────
SUPPORTED = {".csv", ".tsv", ".txt", ".xlsx", ".json", ".db", ".sqlite", ".sqlite3"}

@dataclass
class Hit:
    file: str; location: str; row: str; columns: str; preview: str

def normalize(s) -> str:
    s = str(s).casefold()
    s = s.translate(str.maketrans({"ي": "ی", "ى": "ی", "ك": "ک", "ۀ": "ه", "ة": "ه",
                                    "ؤ": "و", "إ": "ا", "أ": "ا", "ٱ": "ا", "ـ": ""}))
    s = re.sub(r"[\u064b-\u065f\u0670]", "", s)
    return re.sub(r"\s+", " ", s).strip()

def open_text(path: Path):
    raw = path.open("rb"); sample = raw.read(65536); raw.seek(0)
    if sample.startswith(b"\xef\xbb\xbf"): enc = "utf-8-sig"
    elif sample.startswith((b"\xff\xfe", b"\xfe\xff")): enc = "utf-16"
    else:
        enc = None
        for cand in ("utf-8", "cp1256", "windows-1252"):
            try: sample.decode(cand); enc = cand; break
            except UnicodeDecodeError: pass
        enc = enc or "latin-1"
    return io.TextIOWrapper(raw, encoding=enc, errors="replace", newline="")

def preview(pairs, limit=220):
    text = " | ".join(f"{k}: {v}" for k, v in pairs if str(v).strip())
    return text[:limit] + ("…" if len(text) > limit else "")

def check(pairs, needle, path, loc, rowno, hits):
    matched = [k for k, v in pairs if needle in normalize(v)]
    if matched: hits.append(Hit(str(path), loc, str(rowno), ", ".join(matched), preview(pairs)))

def scan_delimited(path: Path, needle):
    hits = []
    with open_text(path) as f:
        sample = f.read(8192); f.seek(0)
        if path.suffix.lower() == ".tsv": delim = "\t"
        else:
            try: delim = csv.Sniffer().sniff(sample, delimiters=",;\t|").delimiter
            except csv.Error: delim = ","
        reader = csv.reader(f, delimiter=delim)
        first = next(reader, None)
        if first is None: return hits
        is_header = any(any(ch.isalpha() for ch in str(x)) for x in first)
        headers = ([str(x).strip() or f"Column_{i+1}" for i, x in enumerate(first)] if is_header
                   else [f"Column_{i+1}" for i in range(len(first))])
        def inspect(row, n):
            check([(headers[i] if i < len(headers) else f"Column_{i+1}", str(v)) for i, v in enumerate(row)],
                  needle, path, "CSV/TXT", n, hits)
        if not is_header: inspect(first, 1)
        for n, row in enumerate(reader, start=2): inspect(row, n)
    return hits

def walk_json(obj, prefix="record"):
    if isinstance(obj, dict):
        for k, v in obj.items(): yield from walk_json(v, f"{prefix}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj): yield from walk_json(v, f"{prefix}[{i}]")
    else: yield prefix, obj

def scan_json(path: Path, needle):
    hits = []
    with open_text(path) as f: data = json.load(f)
    for i, rec in enumerate(data if isinstance(data, list) else [data], 1):
        check(list(walk_json(rec)), needle, path, "JSON", i, hits)
    return hits

def scan_xlsx(path: Path, needle):
    try: import openpyxl
    except ImportError: raise RuntimeError("XLSX needs openpyxl  ->  py -m pip install openpyxl")
    hits = []; wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    try:
        for ws in wb.worksheets:
            it = ws.iter_rows(values_only=True); first = next(it, None)
            if first is None: continue
            headers = [str(x).strip() if x is not None else f"Column_{i+1}" for i, x in enumerate(first)]
            for rn, row in enumerate(it, 2):
                check([(headers[i] if i < len(headers) else f"Column_{i+1}", "" if v is None else str(v))
                       for i, v in enumerate(row)], needle, path, f"Excel:{ws.title}", rn, hits)
    finally: wb.close()
    return hits

def scan_sqlite(path: Path, needle):
    hits = []
    con = sqlite3.connect("file:" + path.resolve().as_posix() + "?mode=ro", uri=True)  # read-only
    try:
        for (table,) in con.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'").fetchall():
            safe = '"' + table.replace('"', '""') + '"'
            cols = [r[1] for r in con.execute(f"PRAGMA table_info({safe})")]
            if not cols: continue
            for rn, row in enumerate(con.execute(f"SELECT * FROM {safe}"), 1):
                check([(cols[i], "" if v is None else str(v)) for i, v in enumerate(row)],
                      needle, path, f"SQLite:{table}", rn, hits)
    finally: con.close()
    return hits

def scan_file(path: Path, needle):
    ext = path.suffix.lower()
    if ext in {".csv", ".tsv", ".txt"}: return scan_delimited(path, needle)
    if ext == ".json": return scan_json(path, needle)
    if ext == ".xlsx": return scan_xlsx(path, needle)
    if ext in {".db", ".sqlite", ".sqlite3"}: return scan_sqlite(path, needle)
    return []

# ───────────────────────── TXT report (VoidSec template) ─────────────────────────
def build_report(root, query, nfiles, hits, errors, elapsed, w=78):
    L = []; line = lambda ch="═": ch * w
    L += ["╔" + line() + "╗"]
    for ln in LOGO.strip("\n").splitlines(): L.append("║ " + ln.ljust(w - 1) + "║")
    L += ["║ " + TAG.center(w - 1) + "║", "╠" + line() + "╣",
          "║ " + "SEARCH REPORT".center(w - 1) + "║", "╚" + line() + "╝", ""]
    L += ["┏━━ SCAN SUMMARY " + "━" * (w - 17)]
    for k, v in [("Generated", datetime.now().strftime("%Y-%m-%d %H:%M:%S")), ("Target", root),
                 ("Query", query), ("Files scanned", nfiles), ("Total matches", len(hits)),
                 ("Files with matches", len({h.file for h in hits})), ("File errors", len(errors)),
                 ("Duration", f"{elapsed:.2f}s")]:
        L.append(f"┃  {k:<20}: {v}")
    L += ["┗" + "━" * (w - 1), ""]
    by_file = {}
    for h in hits: by_file.setdefault(h.file, []).append(h)
    if not hits: L += ["  ✖  No matches found.", ""]
    for idx, (file, hs) in enumerate(by_file.items(), 1):
        L.append(f"┏━━ [{idx:02d}] {Path(file).name}  ·  {len(hs)} match(es)")
        L.append(f"┃  path: {file}")
        L.append("┣" + "─" * (w - 1))
        for n, h in enumerate(hs, 1):
            L.append(f"┃  #{n:<4} {h.location}  ·  row {h.row}")
            L.append(f"┃        columns : {h.columns}")
            wrapped = textwrap.wrap(h.preview, w - 20) or [""]
            L.append(f"┃        preview : {wrapped[0]}")
            for extra in wrapped[1:]: L.append("┃                 " + extra)
            L.append("┃")
        L += ["┗" + "━" * (w - 1), ""]
    if errors:
        L.append("┏━━ SKIPPED FILES " + "━" * (w - 18))
        for p, e in errors: L.append(f"┃  ✖ {Path(p).name}: {e}")
        L += ["┗" + "━" * (w - 1), ""]
    L += ["═" * w, "VOIDSEC · Local, read-only search · Authorized use only".center(w),
          "NOTHING STAYS IN THE DARK".center(w), "═" * w]
    return "\n".join(L)

# ───────────────────────── interface ─────────────────────────
def progress(done, total, hits, name, start, spin):
    w = 28; fill = int(w * done / max(total, 1))
    bar = "".join(c("█", (int(57 * i / w), 150 + int(105 * i / w), 70 - int(50 * i / w))) for i in range(fill)) + c("░" * (w - fill), GRAY)
    s = "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"[spin % 10]
    msg = (f"  {c(s, NEON, True)} {bar} {c(f'{done}/{total}', WHITE, True)}  "
           f"{c('matches', GRAY)} {c(hits, NEON, True)}  {c(f'{time.time()-start:5.1f}s', WHITE)}  "
           f"{c(name[:24], GRAY)}")
    sys.stdout.write("\r\033[K" + msg); sys.stdout.flush()

def ask(label, default=""):
    d = f" {c('[' + default + ']', GRAY)}" if default else ""
    return input(f"  {c('❯', WHITE, True)} {c(label, MINT, True)}{d}{c(': ', GRAY)}").strip().strip('"') or default

def do_search(state):
    box("AUTHORIZED USE ONLY", [c("Search only data you own or are explicitly allowed to inspect.", WHITE)], NEON)
    folder = ask("Target folder", state.get("dir", ""))
    root = Path(folder).expanduser()
    if not folder or not root.is_dir():
        print("  " + c("✖ Folder not found.", RED, True)); return
    state["dir"] = folder
    query = ask("Search query")
    needle = normalize(query)
    if not needle:
        print("  " + c("✖ Query cannot be empty.", RED, True)); return
    files = []
    for base, dirs, names in os.walk(root):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for n in names:
            p = Path(base) / n
            if p.suffix.lower() in SUPPORTED and not p.is_symlink(): files.append(p)
    box("SCAN", [f"{c('Target ', GRAY)}{c(str(root), NEON)}", f"{c('Files  ', GRAY)}{c(len(files), WHITE, True)}",
                 f"{c('Query  ', GRAY)}{c(query, MINT, True)}"], NEON)
    hits, errors, done, start = [], [], 0, time.time()
    pool = ThreadPoolExecutor(max_workers=max(1, min(8, os.cpu_count() or 1)))
    try:
        futs = {pool.submit(scan_file, p, needle): p for p in files}
        for fut in as_completed(futs):
            p = futs[fut]; done += 1
            try: hits.extend(fut.result())
            except Exception as e: errors.append((str(p), str(e)))
            progress(done, len(files), len(hits), p.name, start, done)
        pool.shutdown()
    except KeyboardInterrupt:
        pool.shutdown(wait=False, cancel_futures=True)
        print("\n  " + c("⚠ Search cancelled.", WHITE, True)); return
    elapsed = time.time() - start
    sys.stdout.write("\r\033[K"); print()
    color = GREEN if hits else RED
    box("RESULT", [f"{c('Matches ', GRAY)}{c(len(hits), color, True)}   {c('Files ', GRAY)}{c(len(files), WHITE, True)}   "
                   f"{c('Errors ', GRAY)}{c(len(errors), RED if errors else GRAY, True)}   {c('Time ', GRAY)}{c(f'{elapsed:.2f}s', WHITE, True)}"], color)
    if hits:
        w = width()
        print(c("  " + "─" * (w - 2), GRAY))
        for h in hits[:15]:
            print(f"  {c('▸', WHITE, True)} {c(Path(h.file).name, NEON, True)} {c('·', GRAY)} {c(h.location, GREEN)} "
                  f"{c('·', GRAY)} {c('row ' + h.row, NEON)}")
            print("    " + hl(h.preview[:w - 6], query))
        if len(hits) > 15: print("  " + c(f"… and {len(hits) - 15} more in the report", GRAY))
        out = Path(__file__).resolve().parent / "voidsec_reports"; out.mkdir(exist_ok=True)
        rp = out / f"VoidSec_Report_{datetime.now():%Y%m%d_%H%M%S}.txt"
        rp.write_text(build_report(str(root), query, len(files), hits, errors, elapsed), encoding="utf-8-sig")
        box("REPORT SAVED", [c(str(rp), MINT, True)], GREEN)
    for p, e in errors[:5]: print("  " + c(f"✖ {Path(p).name}: {e}", RED))

def main():
    state = {}
    while True:
        banner()
        box("MAIN MENU", [f"{c('[1]', WHITE, True)}  {c('▶ DB Search', WHITE, True)}",
                          f"{c('[2]', WHITE, True)}  {c('■ Exit', WHITE, True)}"], GREEN)
        try: choice = ask("Select an option")
        except (EOFError, KeyboardInterrupt): choice = "2"
        if choice == "1":
            try: do_search(state)
            except (EOFError, KeyboardInterrupt): print()
            try: input("\n  " + c("Press Enter to return to the menu…", GRAY))
            except (EOFError, KeyboardInterrupt): pass
        elif choice == "2":
            print("\n  " + grad("Goodbye · NOTHING STAYS IN THE DARK", [NEON, GREEN, DEEP]) + "\n"); return 0
        else: print("  " + c("✖ Invalid option. Enter 1 or 2.", RED, True))

if __name__ == "__main__":
    raise SystemExit(main())