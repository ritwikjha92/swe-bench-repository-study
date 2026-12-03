# SWE-bench Repository Engineering Study

A reproducible study workspace for analyzing real-world software issues and evaluating repository-level patches. This is a study harness and documentation template; it does not claim an upstream SWE-bench contribution or completed results on external repositories.

## Workflow
1. Select a public issue and record repository, commit, environment, and reproduction steps.
2. Create a minimal failing regression test before modifying implementation.
3. Implement a focused patch and record changed files.
4. Run targeted and full test suites where feasible.
5. Record outcomes, limitations, and patch review notes.

See `docs/experiment-template.md` and `tools/patch_audit.py`.
