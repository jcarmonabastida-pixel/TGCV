# DEC-C10-S-THETAA-AUDIT-REPLAY-IDENTITY-001 — Primary audit and deterministic replay workflow

**Status:** ACCEPTED — TECHNICAL IDENTITY AND VALIDATION REGISTERED  
**Date:** 2026-11-30  
**Canonical branch:** `main`

## Purpose

Register the exact, technically validated workflow for the read-only primary audit and deterministic replay of the completed C10-S bounded synthetic confirmatory result package. This record does not amend scientific design, acceptance criteria, or the execution authorization. It does not execute assignments.

## Validated identity

- Workflow: `.github/workflows/c10-s-theta-a-confirmatory-replay.yml`
- Validated workflow blob: `f7b4a5f8e81e78fc51b0708a524dc1f647a436bb`
- Research branch: `research/c10-s-consolidation-draft`
- Validated source commit: `d7bb4ef552ea7f70df72f6554e4441f5ea547046`
- Technical validation Run: `46533889188`
- Run URL: https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46533889188
- Validation artifact ID: `15433313780`
- Validation artifact SHA-256: `83122e021dfe0a5c5ba0f2a751022312b9776cc5f7812e56d237d150429d2efc`
- Run conclusion: `success`; all 24 technical stages passed, including actionlint of the exact replay workflow, dependency installation, scientific execution barrier, six-checkpoint read-only rehearsal, non-confirmatory actual-aggregator rehearsal, and performance checks.
- Confirmatory assignments executed by validation: **0**.

## Scope of replay workflow

The workflow downloads by exact artifact ID and verifies archive digests and provenance for:
- frozen seed bank artifact `15341979150`;
- five original successful partition artifacts from Run `46484902243`;
- recovered sixth partition artifact `15425857749` from Run `46513791307`;
- original aggregated result package artifact `15425857834` from Run `46513791307`.

It then independently audits the 10,000 bank/result assignment identities and the ten scenario-world cells, and re-runs only the production aggregation path over the six immutable partition artifacts. It compares deterministic outputs byte-for-byte. It performs no assignment execution and does not modify any original artifact.

## Dispatch

The workflow is read-only and requires `confirm_read_only_replay=true`. If any artifact, provenance, bank identity, audit criterion, replay output, or deterministic hash check fails, the workflow must fail. Its output is evidence for primary audit and replay only; final scientific audit and governance closure remain separate.

## Scientific limits

The result remains a `BOUNDED_SYNTHETIC_REFERENCE_CASE`. It does not establish a general causal `ΔT_acc → ΔV` claim, nor generalize beyond the frozen synthetic scenarios, worlds, and design.
