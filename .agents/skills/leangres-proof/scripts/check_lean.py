#!/usr/bin/env python3
"""Compile leangres Lean files with a plain `lean` binary, without Bazel.

Reads sibling checkouts of the module repositories, orders files by import, and
compiles them in parallel into a temporary directory. The exit code is 0 only when
every selected file compiled. Use it where the Bazel registry is not reachable. It
does not replace CI: it builds no archives, C decoder or generated fixtures.

  check_lean.py                  # this repository's files and what they import
  check_lean.py PATH [PATH...]   # only these files (relative to lean/) and imports
"""
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from pathlib import Path

MODULES = ["sqlast", "pgquery", "pgcatalog", "pgast", "pgmigrate"]
REPO = Path(__file__).resolve().parents[4]
IMPORT = re.compile(r"^import\s+([\w.]+)", re.M)


def main():
    pin = (REPO / "tools/lake/lean-toolchain").read_text().strip().rsplit("v", 1)[-1]
    try:
        have = subprocess.run(["lean", "--version"], capture_output=True, text=True).stdout
    except FileNotFoundError:
        sys.exit(f"no `lean` on PATH; install Lean {pin}")
    if pin not in have:
        sys.exit(f"need Lean {pin}, found: {have.strip()}")

    # The repository being checked wins over a sibling, so a worktree works too.
    files = {}
    roots = [REPO] + [REPO.parent / m for m in MODULES if (REPO.parent / m).resolve() != REPO]
    for root in roots:
        for f in sorted((root / "lean").rglob("*.lean")):
            files.setdefault(f.relative_to(root / "lean").as_posix(), f)
    own = {f.relative_to(REPO / "lean").as_posix() for f in (REPO / "lean").rglob("*.lean")}

    wanted = sys.argv[1:] or sorted(own)
    for name in wanted:
        if name not in files:
            sys.exit(f"no such Lean file under lean/: {name}")

    deps, missing = {}, {}
    todo = list(wanted)
    while todo:
        name = todo.pop()
        if name in deps:
            continue
        found = [m.replace(".", "/") + ".lean" for m in IMPORT.findall(files[name].read_text())]
        absent = [d for d in found if d not in files and not d.startswith(("Lean", "Init", "Std"))]
        if absent:
            missing[name] = absent
        deps[name] = {d for d in found if d in files}
        todo += deps[name]

    done, failed = set(), set()
    with tempfile.TemporaryDirectory() as out, ThreadPoolExecutor(os.cpu_count()) as pool:

        def build(name):
            target = Path(out, name).with_suffix(".olean")
            target.parent.mkdir(parents=True, exist_ok=True)
            root = str(files[name])[: -len(name)]
            return subprocess.run(
                ["lean", "-R", root, "-o", str(target), str(files[name])],
                env={**os.environ, "LEAN_PATH": out}, capture_output=True, text=True)

        for name, absent in missing.items():
            print(f"SKIP {name}: imports {', '.join(absent)}, which is generated or in a missing checkout")
            failed.add(name)
        pending, running = set(deps) - failed, {}
        while pending or running:
            for name in sorted(pending):
                if deps[name] & failed:
                    print(f"SKIP {name}: an import failed")
                    failed.add(name)
                    pending.discard(name)
                elif deps[name] <= done:
                    running[pool.submit(build, name)] = name
                    pending.discard(name)
            if not running:
                if pending and not any(deps[n] & failed or deps[n] <= done for n in pending):
                    sys.exit(f"import cycle among: {', '.join(sorted(pending))}")
                continue
            finished, _ = wait(running, return_when=FIRST_COMPLETED)
            for future in finished:
                name, result = running.pop(future), future.result()
                if result.returncode:
                    failed.add(name)
                    print(f"FAIL {name}\n{result.stdout}{result.stderr}")
                else:
                    done.add(name)
    print(f"{len(done)} compiled, {len(failed)} failed or skipped")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
