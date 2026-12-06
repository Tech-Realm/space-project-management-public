# Evidence: github-roadmap

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check github-roadmap`.

## Checks

```yaml
checks:
  - {"name": "roadmap", "run": "mkdir -p outcome/out && python3 code/roadmap.py outcome/fixtures/issues.json outcome/fixtures/milestones.json > outcome/out/ROADMAP.md && grep -c '' outcome/out/ROADMAP.md >/dev/null && head -3 outcome/out/ROADMAP.md", "expect_regex": "## v1.0 \\(due 2026-12-20\\) - 50% done \\(1/2\\)"}
  - {"name": "gh-cli-read-only", "run": "command -v gh >/dev/null && gh issue list --help | head -1", "expect_regex": "List issues"}
rubric:
  - "The outcome works for a real user: Turn GitHub issues and milestones into a markdown roadmap with % done (read-only)"
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:29:51 | gh-cli | default | darwin-a8f040c2 | PASS | 0.46 |
| 2026-12-04T18:00:35 | gh-cli | default | darwin-a8f040c2 | PASS | 0.37 |
| 2026-12-04T18:00:36 | gh-cli | default | darwin-a8f040c2 | PASS | 0.42 |
| 2026-12-04T18:00:36 | gh-cli | default | darwin-a8f040c2 | PASS | 0.42 |
| 2026-12-04T18:17:17 | gh-cli | default | darwin-a8f040c2 | PASS | 2.52 |
| 2026-12-04T18:17:17 | gh-cli | default | darwin-a8f040c2 | PASS | 0.18 |
| 2026-12-04T18:17:17 | gh-cli | default | darwin-a8f040c2 | PASS | 0.24 |

## Inputs (fixtures)

- `outcome/fixtures/issues.json`
- `outcome/fixtures/milestones.json`

