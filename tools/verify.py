"""Check the survey, the indexer and the arithmetic that needs only Python."""

from pathlib import Path
import subprocess
import sys

TOOLS = Path(__file__).resolve().parent
ARITHMETIC = ("collision", "complement", "cubic", "weyl", "digits", "fibers", "primitives")


def run(script, *args):
    print(f"Running {script}", *args, flush=True)
    subprocess.run([sys.executable, "-I", str(TOOLS / script), *args],
                   cwd=TOOLS.parent, check=True)


if __name__ == "__main__":
    run("catalogue.py", "check", *sys.argv[1:])
    run("test_catalogue.py")
    for name in ARITHMETIC:
        run(f"check_{name}.py")
