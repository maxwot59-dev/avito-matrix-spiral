# QA review

Review was performed against the implementation and the stated Avito requirements.

## Findings

1. **Malformed row could be silently skipped — fixed.** In `avito_matrix/parser.py`, a line containing table separators but not matching the expected row structure was previously ignored. This could make a damaged response look valid if the remaining rows still formed a square matrix. The parser now raises `MatrixFormatError`; regression test: `test_reject_malformed_pipe_row`. Fix commit: https://github.com/maxwot59-dev/avito-matrix-spiral/commit/46565071d14be0b1bfc9873c6fe3a886d324521e
2. **Connection-refused and timeout branches are not covered by automated tests.** The HTTP client wraps both `aiohttp.ClientError` and `asyncio.TimeoutError`, but the current client tests exercise a successful local request and an HTTP 503 response only. Add dedicated network-failure tests to improve confidence.
3. **The official remote URL has not been exercised from the local test environment.** Unit tests use a local HTTP test server. The `run_example.py` script is provided for a separate live check against Avito's sample URL; that live check remains to be run by the project owner.

## What QA receives and returns

QA receives the library API `get_matrix(url)`, a URL pointing to a matrix, and the expected spiral-order list. QA returns the observed list or a documented exception for invalid input or download failures.
