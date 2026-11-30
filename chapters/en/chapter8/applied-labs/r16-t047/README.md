# R16-T047: Token budget preflight

Run from the repository root with Python 3:

```sh
python3 chapters/en/chapter8/applied-labs/r16-t047/example.py
python3 -m unittest discover -s chapters/en/chapter8/applied-labs/r16-t047 -p "test_*.py"
```

Expected output: `BudgetResult(retained=['one', 'two', 'three'], removed_count=1, truncated=True)`.

The local fixture splits on whitespace as a teaching approximation. Actual language-model tokenizers can split text differently. This example only reports a deterministic local preflight and does not invoke a model or service.
