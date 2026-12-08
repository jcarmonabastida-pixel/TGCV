# PC01 — Bash regression evidence

Module source commit: 6d86d49eb39918f7acda9898ec8a306e2bd2408c
Module Git blob: 1009ed6f876c3c20e5841fbfc0572041d0dae406
Regression harness commit: 1dcfa2e20b986d203d040467bfa6b82bdf43fd34

Reproduce from repository root:

```sh
bash -n .github/validation/chromium-apparmor.sh
python3 .github/validation/pc01-regression.py .github/validation/chromium-apparmor.sh
```

Observed output from local execution on 2026-12-08:

```text
normal: 0/0 PASS
existing: 1/1 PASS
disabled: 1/1 PASS
addfail: 1/0 PASS
partial: 1/0 PASS
removefail: 0/1 PASS
residual: 0/1 PASS
flagchange: 0/1 PASS
inventory: 0/1 PASS
9/9 PASS; 18 invocations
```

Bash syntax check returned zero. The harness verifies the original Git blob and substitutes OS/kernel paths and sudo/node interfaces in a temporary directory. No real AppArmor changes or browser launches were performed. This is implementation regression evidence, not runner acceptance or authorization for CI-004.
