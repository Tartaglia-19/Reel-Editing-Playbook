#!/usr/bin/env python3
"""Fail if README/docs link to a local file that does not exist."""
import re, os, sys
bad=[]
for root,_,files in os.walk("."):
    if ".git" in root: continue
    for f in files:
        if not f.endswith(".md"): continue
        p=os.path.join(root,f); text=open(p,encoding="utf-8",errors="ignore").read()
        for target in re.findall(r"\]\(([^)]+)\)",text):
            if target.startswith(("http","#","mailto:")): continue
            local=target.split("#")[0]
            if local and not os.path.exists(os.path.normpath(os.path.join(root,local))):
                bad.append(f"{p} -> {target}")
print("\n".join(bad) if bad else "all local links OK")
sys.exit(1 if bad else 0)
