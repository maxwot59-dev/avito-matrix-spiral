# QA review

Review was performed against the implementation and the stated Avito requirements.

## Findings

1. **Malformed row could be silently skipped — fixed.** In `avito_matrix/parser.py`, a line containing table separators but not matching the expected row structure was previously ignored. This could make a damaged response look valid if the remaining rows still formed a square matrix. The parser now raises `MatrixFormatError`; regression test: `test_reject_malformed_pipe_row`. Fix commit: https://github.com/maxwot59-dev/avito-matrix-spiral/commit/46565071d14be0b1bfc9873c6fe3a886d324521e
2. **Connection-refused and timeout branches are not covered by automated tests.** The HTTP client wraps both `aiohttp.ClientError` and `asyncio.TimeoutError`, but the current client tests exercise a successful local request and an HTTP 503 response only. Add dedicated network-failure tests to improve confidence.
3. **The official remote URL should be checked separately from unit tests.** Unit tests use a local HTTP test server, so they do not prove that the public sample URL is reachable. The project owner ran `python run_example.py` against Avito's official sample URL and confirmed that it returned the expected 16-element list. This live check passed; it is recorded separately from the automated test suite.

## What QA receives and returns

QA receives the library API `get_matrix(url)`, a URL pointing to a matrix, and the expected spiral-order list. QA returns the observed list or a documented exception for invalid input or download failures.
