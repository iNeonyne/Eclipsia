#!/usr/bin/env python3
"""Resume / channels / forced-update logic (python mirror of client)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from updater import CHANNELS, resume_plan, update_requirement

fails = 0


def check(name, cond):
    global fails
    print(("PASS  " if cond else "FAIL  ") + name)
    fails += 0 if cond else 1


check("channels incl beta", CHANNELS == ("internal", "beta", "preview", "stable"))
check("resume fresh", resume_plan(0, 100)["action"] == "fresh")
r = resume_plan(40, 100)
check("resume offset+range", r["action"] == "resume" and r["offset"] == 40
      and r["range_header"] == "Range: bytes=40-")
check("resume complete", resume_plan(100, 100)["action"] == "complete")
check("resume oversize restarts", resume_plan(101, 100)["action"] == "restart")
check("resume unknown total restarts", resume_plan(5, 0)["action"] == "restart")

check("optional update not forced",
      not update_requirement({"version_code": 5}, 4)["forced"])
check("mandatory forced",
      update_requirement({"version_code": 5, "mandatory": True}, 4)["forced"])
check("below min_supported forced",
      update_requirement({"version_code": 5,
                          "min_supported_version_code": 5}, 4)["forced"])
check("at min_supported not forced",
      not update_requirement({"version_code": 6,
                              "min_supported_version_code": 5}, 5)["forced"])
check("not newer never forced",
      not update_requirement({"version_code": 4, "mandatory": True}, 4)["forced"])

print("ALL PASS" if fails == 0 else f"{fails} FAIL")
sys.exit(1 if fails else 0)
