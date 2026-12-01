# R16-T034: Token-Budget Preflight — Invariant and State Trace

> **Note:** `example.py` uses whitespace splitting (`str.split()`) as a deterministic **teaching approximation**. It is **not** a model's real tokenizer (such as BPE, WordPiece, or SentencePiece), and it makes no claim about real hardware or model performance.

## Prerequisites

- Python 3 (standard library only; no external packages, model downloads, or GPUs required)

## Invocation

Run the state-trace script from the repository root:

```bash
python3 chapters/en/chapter4/applied-labs/r16-t034/example.py
```

Run the unit test suite in a fresh process:

```bash
python3 -m unittest discover -s chapters/en/chapter4/applied-labs/r16-t034 -p 'test_*.py'
```

## Expected Output

```text
Whitespace-Token Budget State Trace (teaching approximation, not a real model tokenizer)
step=input: {'prompt': 'one two three four', 'budget': 3}
step=tokens: {'tokens': ['one', 'two', 'three', 'four'], 'total_tokens': 4}
step=budget: {'budget': 3, 'total_tokens': 4}
step=retained: {'retained_tokens': ['one', 'two', 'three'], 'retained_count': 3}
step=removed: {'removed_count': 1, 'truncated': True}
step=final: {'prompt': 'one two three four', 'budget': 3, 'total_tokens': 4, 'retained_tokens': ['one', 'two', 'three'], 'removed_count': 1, 'truncated': True}
```

## State Trace and Invariants

Each run records six ordered `TraceStep` entries (`input`, `tokens`, `budget`, `retained`, `removed`, `final`) and checks:

- `len(retained) + removed_count == len(tokens)` (token conservation)
- `len(retained) <= budget` and `retained == tokens[:budget]` (budget cap and prefix order)
- `final["retained_tokens"] == retained` and `final["removed_count"] == removed_count` (trace-to-output consistency)

## Limitations

- Whitespace splitting does not reflect subword tokenization, special tokens, or model-specific truncation strategies.
