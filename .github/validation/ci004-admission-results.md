# CI-004 admission preparation

Control adaptation commit b7c9f027eb658e305fdf320bb241562e07fcb41a. Request trigger changed to tgcv-web-request-004.json; request validator, collector and aggregate schema use PT0-WEB-CI-004.

Executed with V8 and mocked interfaces: admission 10/10 (valid, old ID, forced push, retry, wrong branch, extra file, invalid SHA, wrong mode, remote mismatch, wrong event). Replayed persisted PC02 instrument 5/5, PC02 aggregate 27/27, PC03 12/12. PC01 collector/validator replay: 9/9 preparation/cleanup combinations, with REQUEST_ID=PT0-WEB-CI-004; G05/G09 matched expected statuses. Total 63/63. Native Node/Bash and actual browser validation not performed. No request creation or CI activation authorized by this record.

G01–G10 source review: all ten controls implemented, none empirically accredited for CI-004. G01/G10 require external review. PC01 mock replay repeated with exact baseline filename tgcv-integrity-baseline.json and explicit clean-integrity assertion: 9/9 PASS (not additional unique cases). Native syntax/actionlint and Bash harness verification remain pending. No activation.
