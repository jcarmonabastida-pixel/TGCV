# CI-004 admission preparation

Control adaptation commit b7c9f027eb658e305fdf320bb241562e07fcb41a. Request trigger changed to tgcv-web-request-004.json; request validator, collector and aggregate schema use PT0-WEB-CI-004.

Executed with V8 and mocked interfaces: admission 10/10 (valid, old ID, forced push, retry, wrong branch, extra file, invalid SHA, wrong mode, remote mismatch, wrong event). Replayed persisted PC02 instrument 5/5, PC02 aggregate 27/27, PC03 12/12. Total 54/54. Native Node/Bash and actual browser validation not performed. PC01-specific nine-case replay on this revision remains pending. No request creation or CI activation authorized by this record.
