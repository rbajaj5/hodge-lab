"""Check the extension alongside the previously published klein-seven directory."""
from pathlib import Path
import json
import subprocess
import sys
from time import monotonic

assert __debug__
base = Path(__file__).resolve().parent
assert (base.parent / "klein-mixed-20261230" / "reuse.json").is_file()
for stem in ["five", "sweep", "pairs", "branches"]:
    t = monotonic()
    print("Checking", stem, flush=True)
    p = subprocess.run([sys.executable,"-B","-X","utf8",stem+".py"],
                       cwd=base, capture_output=True, encoding="utf-8", timeout=480)
    if p.returncode:
        raise RuntimeError(p.stderr[-1000:])
    obj = json.loads(p.stdout)
    assert obj == json.loads((base/(stem+".json")).read_text(encoding="utf-8")), stem
    print("Matched", stem, round(monotonic()-t, 1), "s", flush=True)
print("Matched all extension records.")
