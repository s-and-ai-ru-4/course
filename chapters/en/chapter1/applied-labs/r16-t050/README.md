# R16-T050: Token budget scenario assessment

Run from the repository root with Python 3:

```sh
python3 chapters/en/chapter1/applied-labs/r16-t050/example.py
python3 -m unittest discover -s chapters/en/chapter1/applied-labs/r16-t050 -p "test_*.py"
```

This uses whitespace splitting as a teaching approximation, not a model tokenizer.

## Applied questions

1. **Predict:** With `one two three four` and budget `3`, what is retained? **Answer:** `one`, `two`, `three`; one token is removed and `truncated` is true. The executable check is `test_predict_output_question`.
2. **Diagnose:** Why does budget `-1` fail? **Answer:** A negative token budget is invalid; the function raises `ValueError`. The executable check is `test_diagnose_failure_question`.
3. **Choose a boundary policy:** At budget `0` for empty input, what should be retained? **Answer:** Nothing; no tokens are removed and truncation is false. The executable check is `test_choose_boundary_policy_question`.

These checks verify this local contract only. A production application would need the intended model tokenizer and its own truncation policy.
