# Evidence: issue-flow

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check issue-flow`.

## Checks

```yaml
checks:
  - {"name": "reference-flow", "run": "python3 code/refflow.py scenario code/schema.json outcome/fixtures/scenario.json --out outcome/out", "expect_stdout": "FLOW OK"}
  - {"name": "export-readable", "run": "python3 -c \"import glob,os;fs=glob.glob('outcome/out/*.csv')+glob.glob('outcome/out/*.json');assert fs and all(os.path.getsize(f)>20 for f in fs);print('EXPORTS',len(fs))\"", "expect_regex": "EXPORTS [1-9]"}
rubric:
  - "The outcome works for a real user: Move issues through backlog, todo, in progress, review and done with points, then export"
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:29:52 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T18:00:35 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.2 |
| 2026-12-04T18:00:36 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.28 |
| 2026-12-04T18:00:36 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.2 |
| 2026-12-04T18:17:17 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T18:17:17 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T18:17:18 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.16 |

## Inputs (fixtures)

- `outcome/fixtures/scenario.json`

