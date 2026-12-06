# github-roadmap

## Goal

Turn GitHub issues and milestones into a markdown roadmap with % done (read-only).

## Steps

1. `gh issue list --state all --limit 500 --json number,title,state,milestone,labels > issues.json`
2. `gh api repos/OWNER/REPO/milestones?state=all > milestones.json`
3. `python3 code/roadmap.py issues.json milestones.json > ROADMAP.md`
4. Milestones sort by due date; open issues are listed under each.

## Edge cases

- Over 500 issues: page with `--limit` or `gh api --paginate`.

## Don'ts

- Read only: never close/edit issues from this pack.

## Check

`lp pack check project-management/github-roadmap` runs outcome/checks.yaml.
