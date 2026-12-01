# MIT License
#
# Copyright (c) 2026 Roger Cooperman; A.E. Petrunina V.V.
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the “Software”), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.
# Previously released W2 materials retain their own attribution.

"""Check source line ranges, proof digests, declarations and the Lean axiom audit."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def audit_entries(text):
    entries = {}
    pattern = r"^'([^']+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)\s*$"
    for match in re.finditer(pattern, text, re.MULTILINE):
        name, axioms = match.groups()
        if name in entries:
            raise ValueError(f"Duplicate axiom report for {name}")
        recorded = {a.strip() for a in (axioms or "").split(",") if a.strip()}
        if recorded - ALLOWED:
            raise ValueError(f"Unexpected axiom for {name}: {recorded - ALLOWED}")
        entries[name] = recorded
    return entries


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean", action="store_true", help="build the project and run new kernel axiom queries")
    args = parser.parse_args()
    ledger = json.loads((ROOT / "records/proof-index.json").read_text())
    actual = {}
    for path in sorted((ROOT / "E2b").glob("*.lean")):
        contents = path.read_text(encoding="utf-8")
        code = re.sub(r"/\-[\s\S]*?\-/", "", contents)
        if re.search(r"\b(sorry|admit|axiom)\b", code):
            raise ValueError(f"Unproved declaration in {path.name}")
        names = re.findall(r"^theorem\s+(\w+)", code, re.MULTILINE)
        src = contents.splitlines()
        for name in names:
            r = ledger[name]
            if path != ROOT / r["path"] or name in actual:
                raise ValueError(f"Proof file mismatch at {name}")
            first, split, end = r["start"], r["divider"], r["end"]
            if not (first <= split <= end) or not src[first-1].startswith("theorem " + name):
                raise ValueError(f"Invalid source coordinates at {name}")
            if ":=" not in src[split-1]:
                raise ValueError(f"Proof boundary moved at {name}")
            payload = ("\n".join(src[first-1:end]) + "\n").encode()
            if hashlib.sha256(payload).hexdigest() != r["sha256"]:
                raise ValueError(f"Statement or proof changed at {name}")
            actual[name] = r["qualified"]
    if set(actual) != set(ledger) or len(actual) != 95:
        raise ValueError("The 95-declaration index is incomplete")
    saved = audit_entries((ROOT / "records/lean-audit.txt").read_text())
    if set(saved) != set(actual.values()):
        raise ValueError("The archived kernel report and declarations differ")
    if args.lean:
        subprocess.run(["lake", "build", "E2b"], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
        result = subprocess.run(["lake", "env", "lean", "Audit.lean"], cwd=ROOT,
                                text=True, capture_output=True, check=True)
        if "declaration uses 'sorry'" in result.stdout + result.stderr or audit_entries(result.stdout) != saved:
            raise ValueError("The live axiom audit differs from the verified record")
    source = "live kernel and saved" if args.lean else "saved kernel"
    print(f"Verified 95 declarations in 12 modules, with {source} axiom reports.")


if __name__ == "__main__":
    main()

# Licence. MIT License Copyright (c) 2026 Roger Cooperman; A.E. Petrunina V.V. Permission is herebygranted, free of charge, to any person obtaining a copy of this software and associated documentation files (the “Software”), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions: The above copyright notice and this permission notice shall be included in all copies or sub‐tantial portions of the Software. THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE   SOFTWARE. Previously released W2 materials retain their own attribution.
