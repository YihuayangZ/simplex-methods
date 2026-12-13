"""Execute the source notebook and export its unchanged presentation for Pages."""
import argparse
import ast
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def build(check=False, check_js=False):
    if not __debug__:
        raise SystemExit("Run without -O: notebook assertions must remain enabled.")
    notebook = json.loads((ROOT / "simplex_bounds.ipynb").read_text(encoding="utf-8"))
    namespace = {"__name__": "__main__"}
    assertions = 0
    original_cwd = Path.cwd()
    with tempfile.TemporaryDirectory(prefix="simplex-build-") as folder:
        try:
            os.chdir(folder)
            for index, cell in enumerate(notebook["cells"]):
                if cell["cell_type"] != "code":
                    continue
                source = "".join(cell["source"])
                # Only the final Jupyter iframe display needs IPython.
                if source.startswith("from IPython.display import HTML, display"):
                    continue
                tree = ast.parse(source)
                assertions += sum(isinstance(node, ast.Assert) for node in ast.walk(tree))
                exec(compile(tree, f"simplex_bounds.ipynb:cell-{index}", "exec"), namespace)
            page = Path("simplex_bounds.html").read_text(encoding="utf-8")
            if "__TRACE__" in page or "__MATH_FONT__" in page:
                raise SystemExit("An export placeholder was not resolved.")
            if check_js:
                node = shutil.which("node")
                if not node:
                    raise SystemExit("Node.js is required for --check-js.")
                scripts = re.findall(r"<script>(.*?)</script>", page, re.DOTALL)
                if not scripts:
                    raise SystemExit("No presentation JavaScript found.")
                for index, script in enumerate(scripts):
                    path = Path(folder) / f"inline-{index}.js"
                    path.write_text(script, encoding="utf-8")
                    subprocess.run([node, "--check", str(path)], check=True)
                print("PASS: JavaScript syntax")
        finally:
            os.chdir(original_cwd)
    target = ROOT / "index.html"
    encoded = page.encode("utf-8")
    if check:
        if not target.exists() or target.read_bytes() != encoded:
            raise SystemExit("index.html is stale. Run python scripts/build.py and commit it.")
        print("PASS: index.html matches the notebook export")
    else:
        target.write_bytes(encoded)
        print("Built index.html")
    print(f"PASS: notebook execution ({assertions} assert statements)")
    for name, frames in namespace["data"]["parametric"].items():
        print(f"Parametric {name}: endpoints {[str(f['lo']) for f in frames]}, {frames[-1]['end']}")
    conflict = namespace["conflict"]["trace"][-1]
    row = conflict["r"]
    print(f"Dual infeasibility certificate: coefficients {list(map(str, conflict['D'][row]))}, RHS {conflict['beta'][row]}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify the committed HTML without changing it")
    parser.add_argument("--check-js", action="store_true", help="Also check inline JavaScript with Node.js")
    args = parser.parse_args()
    build(args.check, args.check_js)
