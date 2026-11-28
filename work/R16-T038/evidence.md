# R16-T038 Evidence

## Environment
- Python: 3.13.0
- Execution: local MacBook environment
- Tokenization: deterministic whitespace-splitting approximation

## Example
Command:
`python3 chapters/en/chapter4/applied-labs/r16-t038/example.py`

Expected:
- Input: `one two three four`
- Budget: `3`
- Retained: `one`, `two`, `three`
- Removed: `1`
- Truncated: `True`

Actual output was checked locally.

## Tests
Command:
`python3 -m unittest discover -s chapters/en/chapter4/applied-labs/r16-t038 -p "test_*.py"`

Result: 5 tests passed.

## Scope and limitations
This is a local teaching approximation, not a real model tokenizer.
It does not call a cloud model or claim model performance.
