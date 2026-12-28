#!/usr/bin/env python3
"""Reusable mutation harness for Cycle5 cast validator (QC recommendation).
Control must exit 0; each mutation (temp copy only, live/src untouched)
must exit 1 AND name expected FAIL. Exit 1 if any mutation survives
or control fails. Usage: mutation_harness.py [--validator P] [--src D]
Defaults: ../cycle5-cast/validate_cycle5_cast.py + ../cycle5-cast/src
Runs validator --fast --skip-patch (src-geometry; cast/audio NOT RUN)."""
import argparse, os, shutil, subprocess, sys, tempfile
here=os.path.dirname(os.path.abspath(__file__))
ap=argparse.ArgumentParser()
ap.add_argument("--validator",default=os.path.join(here,"..","cycle5-cast","validate_cycle5_cast.py"))
ap.add_argument("--src",default=os.path.join(here,"..","cycle5-cast","src"))
a=ap.parse_args()
# (name,file,old,new,expected_fail_substring) old must occur exactly once+
M=[
 ("travel_reserve_360_to_280","PauseMenu.cs","float listBottom = panel.yMax - 360f","float listBottom = panel.yMax - 280f","ui.travel.message_no_pager_overlap"),
 ("journal_scroll_removed","PauseMenu.cs","BeginScrollView(view, _journalScroll","BeginScrollView(view, _mainScroll","ui.journal.scroll_present"),
 ("toggle_width_160_to_40","PauseMenu.cs","var rect = new Rect(x + 440f * s, y, 160f * s,","var rect = new Rect(x + 440f * s, y, 40f * s,","ui.pause.toggle_w"),
 ("main_content_1460_to_900","PauseMenu.cs","panel.width - 120f * s, 1460f * s","panel.width - 120f * s, 900f * s","ui.main.scroll_covers_extent"),
 ("journal_per_entry_96_to_40","PauseMenu.cs","entries.Count * 96f","entries.Count * 40f","ui.journal.content_covers"),
 ("audio_view_gap_16_to_neg","PauseMenu.cs","backY - 16f * s - y","backY + 16f * s - y","ui.audio.view_gap"),
 ("qc_close_width_112_to_40","PauseMenu.cs","panel.y + 16f * s, 112f * s,","panel.y + 16f * s, 40f * s,","ui.pause.close_w"),
]
def run(src):
 r=subprocess.run([sys.executable,a.validator,"--src",src,"--fast","--skip-patch"],capture_output=True,text=True)
 return r.returncode,r.stdout+r.stderr
bad=0
with tempfile.TemporaryDirectory() as td:
 ctrl=os.path.join(td,"ctrl"); shutil.copytree(a.src,ctrl)
 rc,out=run(ctrl); ok=rc==0
 print(f"{'PASS' if ok else 'FAIL'} control exit={rc} (expect 0)")
 if not ok: bad+=1; print(out[-2000:])
 for name,fn,old,new,exp in M:
  d=os.path.join(td,name); shutil.copytree(a.src,d)
  p=os.path.join(d,fn); t=open(p).read()
  if old not in t:
   print(f"FAIL {name}: anchor not found: {old!r} (src drifted - update harness)"); bad+=1; continue
  open(p,"w").write(t.replace(old,new,1))
  rc,out=run(d); killed=rc==1 and f"FAIL {exp}" in out
  print(f"{'PASS' if killed else 'FAIL'} MUT {name} exit={rc} expect FAIL {exp}")
  if not killed: bad+=1; print(out[-2000:])
print(f"RESULT {'PASS' if bad==0 else 'FAIL'} {len(M)} mutations + control, survivors/errors={bad}")
sys.exit(0 if bad==0 else 1)
