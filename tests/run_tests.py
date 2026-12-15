"""DeID regression run. Usage:  python3 tests/run_tests.py path/to/DeID_offline.html

Loads the fictional corpus into the offline (OCR-embedded) build in headless Chrome,
enters the people from expectations.py, exports the zip and checks:
  leaks   - no SECRETS string survives (spaces removed, lower-cased)
  guards  - ordinary words in GUARDS are not masked
  selfchk - the report's self-check verdict per file
  inject  - injection line is flagged
  speed   - the long-string file finishes in time
Prints only check IDs and counts, never document text.
"""
import io, os, re, sys, time, zipfile
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from expectations import PEOPLE, SECRETS, GUARDS, INJECTION_FILES, MAX_SECONDS_LONG_FILE

FIX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures")
CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")

def norm(t): return re.sub(r"\s+", "", t).lower()

def run(build):
    url = "file://" + os.path.abspath(build)
    files = sorted(os.path.join(FIX, f) for f in os.listdir(FIX) if not f.startswith("p1_"))
    res = {"fail": 0}
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
        ctx = b.new_context(accept_downloads=True)
        # --- speed ---
        pg = ctx.new_page(); pg.goto(url); pg.wait_for_timeout(2000)
        pg.locator("button", has_text="Load files").first.click()
        t0 = time.time(); pg.locator("input[type=file]").first.set_input_files(os.path.join(FIX, "p1_long_strings.docx"))
        done = False
        for _ in range(MAX_SECONDS_LONG_FILE * 4):
            pg.wait_for_timeout(250)
            if pg.locator("text=p1_long_strings").count(): done = True; break
        secs = round(time.time() - t0, 1)
        ok = done and secs <= MAX_SECONDS_LONG_FILE
        print(f"[speed ] long-string file: {secs}s  {'PASS' if ok else 'FAIL'}"); res["fail"] += (not ok)
        pg.close()
        # --- main corpus ---
        pg = ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)[:120]))
        pg.on("dialog", lambda d: d.accept())
        pg.goto(url); pg.wait_for_timeout(2000)
        pg.locator("button", has_text="Load files").first.click()
        pg.locator("input[type=file]").first.set_input_files(files)
        pg.wait_for_timeout(15000)
        pg.locator("button", has_text="People & rules").first.click(); pg.wait_for_timeout(400)
        for i, person in enumerate(PEOPLE):
            if i: pg.locator("button", has_text="新增人員").first.click()
            fill = lambda lab, v: v and pg.locator("label.fld", has_text=lab).nth(i).locator("input").fill(v)
            fill("中文全名", person["zh"]); fill("英文全名", person["en"]); fill("學號", person["sid"])
        pg.wait_for_timeout(1000)
        pg.locator("button", has_text="Export").first.click(); pg.wait_for_timeout(800)
        for x in pg.locator("main input[type=checkbox]").all():
            try: x.check()
            except Exception: pass
        with pg.expect_download() as dl:
            pg.locator("main button", has_text="zip").first.click()
        z = zipfile.ZipFile(io.BytesIO(open(dl.value.path(), "rb").read()))
        outs = {n: z.read(n).decode("utf-8") for n in z.namelist() if n.endswith(".md")}
        report = z.read("DeID_report.txt").decode("utf-8")
        allout = norm("\n".join(outs.values()))
        # leaks
        for cat, items in SECRETS.items():
            found = [i for i, s in enumerate(items) if norm(s) in allout]
            ok = not found
            print(f"[leaks ] {cat:16s} {len(items)-len(found)}/{len(items)} masked  {'PASS' if ok else 'FAIL items#' + ','.join(map(str, found))}")
            res["fail"] += (not ok)
        # guards
        for g in GUARDS:
            ok = norm(g) in allout
            print(f"[guards] {g:10s} {'kept PASS' if ok else 'MASKED FAIL'}"); res["fail"] += (not ok)
        # self-check verdicts and injection
        blocks = re.split(r"\n■ ", report)
        for blk in blocks[1:]:
            name = blk.split("\n", 1)[0].strip()
            verdict = "PASS" if re.search(r"自檢: PASS|Self-check: PASS", blk) else "FAIL"
            ocr = "OCR" if "OCR" in blk else ""
            print(f"[selfck] {name:32s} {verdict} {ocr}")
            if name in INJECTION_FILES:
                flagged = not re.search(r"未發現提示注入|No prompt injection", blk)
                print(f"[inject] {name:32s} {'flagged PASS' if flagged else 'not flagged FAIL'}"); res["fail"] += (not flagged)
        print(f"[errors] page errors: {len(errs)}"); res["fail"] += bool(errs)
        b.close()
    print(f"\nRESULT: {'ALL PASS' if not res['fail'] else str(res['fail']) + ' check(s) FAILED'}")
    return res["fail"]

if __name__ == "__main__":
    sys.exit(1 if run(sys.argv[1]) else 0)
