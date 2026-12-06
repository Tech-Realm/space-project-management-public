# issue-flow

## Goal

Move issues through backlog, todo, in progress, review and done with points, then export. Our reference flow (`code/refflow.py`, stdlib sqlite) proves the records, allowed moves, numbers and export; the same rules carry over to the self-hosted app.

## Steps

1. Statuses and allowed moves live in the schema (no jumping in_progress -> done without review).
2. Points per issue; rollup of points per status = board totals.
3. Export CSV for the weekly report.

## Edge cases

- Reopening a done issue goes back to review.

## Don'ts

- Don't track customer data in issue titles.

## Check

`lp pack check project-management/issue-flow` runs outcome/checks.yaml.
