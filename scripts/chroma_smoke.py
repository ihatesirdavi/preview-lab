"""Isolated browser acceptance for CHROMA-003. No installed browser profile is used."""
import pathlib
import re
import subprocess
import tempfile
from browser_smoke import find_browser

DOCS = pathlib.Path(__file__).resolve().parents[1] / "docs"
HARNESS = """<!doctype html><html lang="en"><meta charset="utf-8">
<title>CHROMA-003 browser verification</title>
<iframe id="demo" src="chroma-003/index.html"></iframe>
<output id="verdict" data-test="pending">PENDING</output>
<script>
window.addEventListener("load",()=>{
 const result=document.getElementById("verdict"),errors=[];
 const check=(ok,name)=>{if(!ok)errors.push(name)};
 try{
  const d=document.getElementById("demo").contentDocument;
  const el=id=>d.getElementById(id);
  const lesson=i=>d.querySelector('[data-lesson="'+i+'"]');
  const answer=i=>d.querySelector('[data-answer="'+i+'"]').click();
  check(el("progress-text").textContent==="0 / 3 checks","initial state");
  check(lesson(1).disabled && lesson(2).disabled,"initial gates");
  answer(1);
  check(el("feedback").textContent.startsWith("REVIEW REQUIRED"),"incorrect answer");
  check(lesson(1).disabled && el("progress-text").textContent==="0 / 3 checks","no advancement on error");
  answer(0);
  check(!lesson(1).disabled && lesson(2).disabled,"first gate");
  lesson(1).click();answer(1);
  check(!lesson(2).disabled,"second gate");
  lesson(2).click();answer(2);
  check(el("progress-text").textContent==="3 / 3 checks","complete");
  check(el("receipt").textContent.includes("SCENARIO COMPLETE"),"completion receipt");
  check(d.querySelector('[role=progressbar]').getAttribute("aria-valuenow")==="3","accessible progress");
  el("reset").click();
  check(el("progress-text").textContent==="0 / 3 checks" && lesson(1).disabled,"reset");
  check(el("receipt").textContent==="SESSION / RESET","clear transcript");
  check(d.querySelector('meta[http-equiv="Content-Security-Policy"]').content.includes("connect-src 'none'"),"network policy");
  check(!d.querySelector("input,textarea,form"),"no arbitrary command input");
 }catch(e){errors.push(String(e))}
 result.dataset.test=errors.length?"failed":"passed";
 result.textContent=errors.join(",")||"CHROMA_CONTROLS_PASSED";
});
</script></html>"""

def run():
    browser = find_browser()
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", suffix=".html",
                                     prefix=".__chroma_smoke_", dir=DOCS, delete=False) as f:
        f.write(HARNESS)
        harness = pathlib.Path(f.name)
    try:
        with tempfile.TemporaryDirectory(prefix="chroma-browser-") as profile:
            args = [str(browser), "--headless=new", "--no-first-run",
                    "--disable-extensions", "--disable-background-networking",
                    "--disable-sync", "--disable-gpu", "--allow-file-access-from-files",
                    f"--user-data-dir={profile}", "--virtual-time-budget=1600",
                    "--window-size=1100,760", "--dump-dom", harness.as_uri()]
            r = subprocess.run(args, capture_output=True, encoding="utf-8",
                               errors="replace", timeout=50)
        if r.returncode or not re.search(r'<output id="verdict" data-test="passed"', r.stdout):
            raise AssertionError("CHROMA browser verification failed: " + r.stdout[-3000:])
        print("CHROMA_CONTROLS_PASSED")
    finally:
        harness.unlink(missing_ok=True)

if __name__ == "__main__":
    run()
