#!/usr/bin/env python3
"""Roadmap from GitHub issues (read-only): `gh issue list --state all --limit 500 --json number,title,state,milestone,labels`
-> markdown roadmap grouped by milestone (sorted by due date), % done, open items listed.
usage: roadmap.py <issues.json> [milestones.json] > ROADMAP.md      (MIT)
milestones.json (optional): `gh api repos/OWNER/REPO/milestones?state=all` for due dates."""
import json
import sys


def build(issues, milestones=()):
    due = {m["title"]: (m.get("due_on") or "")[:10] for m in milestones}
    groups = {}
    for i in issues:
        ms = (i.get("milestone") or {}).get("title") or "No milestone"
        groups.setdefault(ms, []).append(i)
    order = sorted(groups, key=lambda k: (k == "No milestone", due.get(k) or "9999", k))
    L = ["# Roadmap", ""]
    for ms in order:
        its = groups[ms]
        done = sum(1 for i in its if i["state"].upper() == "CLOSED")
        L.append("## %s%s - %d%% done (%d/%d)" % (ms, " (due %s)" % due[ms] if due.get(ms) else "", round(100 * done / len(its)), done, len(its)))
        for i in sorted(its, key=lambda x: x["number"]):
            if i["state"].upper() != "CLOSED":
                labels = ", ".join(l["name"] for l in i.get("labels") or [])
                L.append("- [ ] #%d %s%s" % (i["number"], i["title"], " (%s)" % labels if labels else ""))
        L.append("")
    return "\n".join(L)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    print(build(json.load(open(a[0])), json.load(open(a[1])) if len(a) > 1 else ()))
