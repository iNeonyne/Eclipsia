#!/usr/bin/env python3
"""Lean centre-doc validator for CI sparse checkout. No network, stdlib only."""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
REQUIRED = ["AGENTS.md","studio/GITHUB-CENTER.md","studio/STUDIO-PIPELINES.md",
 "studio/PIPELINE-LEARNING-LOG.md","studio/TRUTH.md","studio/CURRENT.md"]
NEEDLES = {"studio/STUDIO-PIPELINES.md":["85","NOT READY","NOT PASSED"],
 "studio/PIPELINE-LEARNING-LOG.md":["Learning"]}
EXCLUDED_SUFFIX = {".glb",".keystore",".pem",".key"}
def validate(root=ROOT):
    errs=[]
    for rel in REQUIRED:
        if not (root/rel).is_file(): errs.append(f"missing {rel}")
    for rel, needles in NEEDLES.items():
        p=root/rel
        if p.is_file():
            text=p.read_text(errors="ignore")
            for n in needles:
                if n not in text: errs.append(f"{rel} lacks {n!r}")
    studio=root/"studio"
    if studio.is_dir():
        for p in studio.rglob("*"):
            if p.is_file() and p.suffix.lower() in EXCLUDED_SUFFIX:
                errs.append(f"excluded file in studio: {p.relative_to(root)}")
    return errs
if __name__=="__main__":
    errs=validate()
    print("FAIL\n"+"\n".join(errs) if errs else "PASS studio centre docs")
    sys.exit(1 if errs else 0)
