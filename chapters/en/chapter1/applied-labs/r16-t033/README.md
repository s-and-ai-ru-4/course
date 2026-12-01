# R16-T033: Token-Budget Preflight — Compare Two Approaches

> **Note:** `example.py` uses whitespace splitting (`str.split()`) as a deterministic **teaching approximation**. It is **not** a model's real tokenizer (such as BPE, WordPiece, or SentencePiece), and it makes no claim about real model context limits or hardware performance.

## Prerequisites

- Python 3 (standard library only; no external packages, model downloads, or GPUs required)

## Invocation

Run the comparison script from the repository root:

```bash
python3 chapters/en/chapter1/applied-labs/r16-t033/example.py
```

Run the unit test suite in a fresh process:

```bash
python3 -m unittest discover -s chapters/en/chapter1/applied-labs/r16-t033 -p 'test_*.py'
```

## Expected Output

```text
Whitespace-Token Budget Preflight (teaching approximation, not a real model tokenizer)
[MATCH] prompt='one two three four' budget=3 -> direct=(retained=['one', 'two', 'three'], removed=1, truncated=True) | independent=(retained=['one', 'two', 'three'], removed=1, truncated=True)
[MATCH] prompt='one two three' budget=3 -> direct=(retained=['one', 'two', 'three'], removed=0, truncated=False) | independent=(retained=['one', 'two', 'three'], removed=0, truncated=False)
[MATCH] prompt='' budget=3 -> direct=(retained=[], removed=0, truncated=False) | independent=(retained=[], removed=0, truncated=False)
[MATCH] prompt='   \t\n  ' budget=3 -> direct=(retained=[], removed=0, truncated=False) | independent=(retained=[], removed=0, truncated=False)
[MATCH] prompt='one two' budget=0 -> direct=(retained=[], removed=2, truncated=True) | independent=(retained=[], removed=2, truncated=True)
```

## Comparison Focus

- **Direct implementation (`preflight_token_budget`):** Iterates over whitespace-split tokens, keeping indices `< budget` and counting discarded tokens.
- **Independent calculation (`independent_budget_calculation`):** Computes `tokens[:budget]` and `max(0, len(tokens) - budget)`.
- **Expected-result table (`EXPECTED_CASES`):** Verifies both implementations agree with each other and with pre-computed expectations on identical inputs.

## Limitations

- Whitespace splitting does not match subword tokenization used by Transformer models, where punctuation, numbers, and rare words often split into multiple tokens.
- Special tokens (`[CLS]`, `[SEP]`, BOS/EOS) and model-specific truncation policies are not modeled.
