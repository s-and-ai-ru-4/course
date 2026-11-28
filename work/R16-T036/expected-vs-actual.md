# R16-T036 Expected vs Actual Results

| Scenario | Expected | Baseline | Refactored Actual | Equivalent |
|---|---|---|---|---|
| normal | UPLOAD_FILE | UPLOAD_FILE | UPLOAD_FILE | True |
| boundary | UPLOAD_FILE | UPLOAD_FILE | UPLOAD_FILE | True |
| missing | NEED_INFORMATION | NEED_INFORMATION | NEED_INFORMATION | True |

All three scenarios were run individually in fresh Python processes.

Automated test result: 4 tests passed.
