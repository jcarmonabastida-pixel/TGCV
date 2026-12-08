# PC03 regression evidence

Technical implementation: 9dc81c32b35c4152bd0b3e6e48ad59851b914499, 4c70fc93adb71eddcfcb2e4df5334890e65958b0, 60a04dbbe4306b646f9d3fed53f37c2524a9f8f5.

Executed using retrieved GitHub source bodies in V8 with mocked interfaces:
- PC02 persisted instrument harness: 5/5.
- PC02 persisted aggregate harness: 27/27.
- PC03 collector and validator: 6/6 (multiple failures, unknown reason, wrong stage, PASS conflict, blocked sandbox, unconfirmed installation); validator also rejected injected unauthorized reason in each case.
- PC03 preflight loop: 6/6 (simultaneous capture/axe/close failures, DOM, installation, launch, AppArmor, sandbox).
- PC01 collector/validator compatibility: 9/9 combinations of AppArmor preparation and cleanup PASS/FAIL/BLOCKED, with mocked clean integrity snapshot; G05 and G09 matched expected statuses.
- JavaScript preflight and collector bodies parsed in V8.

Total functional scenarios: 53/53. This is not native Node, Bash, actual AppArmor, browser or axe validation. The PC01 Bash harness was not rerun here. PC03 standalone regression harness and final documentation consolidation remain pending. No CI-004 activation.
