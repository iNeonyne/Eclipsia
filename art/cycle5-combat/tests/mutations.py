#!/usr/bin/env python3
"""Mutation check: each break must turn test_cycle5.py RED."""
import os, shutil, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "copy")
MUTS = [
 ("parity-revert-(x+y)", "Assets/Core/Combat/TelegraphVolume.cs",
  "((x + (y >> 1)) & 1) == 1", "((x + y) & 1) == 1"),
 ("dark-scale-1.0", "Assets/Core/Combat/TelegraphVolume.cs",
  "FillDarkCellScale = 0.20f", "FillDarkCellScale = 1.0f"),
 ("view-local-parity", "Assets/Presentation/TelegraphView.cs",
  "TelegraphFillPattern.ToneScale(",
  "(((x + y) & 1) == 1 ? 0.2f : TelegraphFillPattern.ToneScale("),
 ("selftest-pin-removed", "Assets/Core/Combat/TelegraphVolumeSelfTests.cs",
  '" fill checker dark share out of [1/3, 2/3]: "', '" share: "'),
 ("coverage-light-0.61", "Assets/Core/Combat/TelegraphVolume.cs",
  "(0.17f, 0.055f", "(0.61f, 0.055f"),
 ("bayer-threshold-shift", "Assets/Core/Combat/TelegraphVolume.cs",
  "(Bayer[y & 3, x & 3] + 0.5f) / 16f",
  "(Bayer[y & 3, x & 3] + 0.5f) / 8f"),
]
bad = 0
for name, rel, old, new in MUTS:
    with tempfile.TemporaryDirectory() as td:
        dst = os.path.join(td, "copy"); shutil.copytree(SRC, dst)
        p = os.path.join(dst, rel); s = open(p).read()
        assert old in s, (name, old)
        open(p, "w").write(s.replace(old, new, 1))
        env = dict(os.environ, ECLIPSIA_ROOT=dst)
        r = subprocess.run(["python3", os.path.join(HERE, "test_cycle5.py")],
                           capture_output=True, text=True, env=env)
        fails = [l for l in r.stdout.splitlines() if l.startswith("FAIL")]
        print(name, "exit", r.returncode,
              "RED" if r.returncode else "GREEN-BAD", fails[:3])
        bad += 0 if r.returncode else 1
raise SystemExit(1 if bad else 0)
