# PC02 regression evidence

Implementation: 3532398e5859f3300d5ab4c52ec889c5e2149ee9, 131fb4475245e0e2283f18d3e454bb8202408e57, 608872a910d1b61d26614ea1f3250d06fa08f894.

Executed in the conversation JavaScript runtime using extracted source bodies and mocked interfaces:
- Instrument: normal PASS; missing violation FAIL; false positive FAIL; invalid fixture FAIL; exception FAIL. All 5 expected outcomes matched.
- Collector and aggregate schema validator: all 27 combinations of three engine statuses matched expected G08 and passed schema validation. Integrity snapshot unavailable in mock; not an integrity acceptance test.

Reproduction from repository root:
```sh
node .github/validation/pc02-instrument-regression.mjs
node .github/validation/pc02-regression.mjs
```
These standalone files were persisted and reread; standalone Node execution and real browser/axe execution have not been performed. The instrument mock substitutes selector matching, not a DOM test. CI-004 remains separately authorized. No product or dependency changes.

## Final verification

Four JavaScript bodies parsed successfully in V8 after adapting imports and import.meta.url. Both persisted regression harness bodies were retrieved and executed with mocked filesystem, URL and assertion interfaces: instrument 5/5 PASS; aggregate 27/27 PASS. Initial mock URL adapter failed; corrected adapter and reran both successfully without changing repository harnesses. Native Node execution and real browser/axe validation remain pending. Implementation closure is limited to static and simulated regression scope; PT0 acceptance and CI-004 authorization remain separate.
