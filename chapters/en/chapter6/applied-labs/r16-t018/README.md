
# R16-T018: WordPiece Failure and Recovery

## Overview

This project demonstrates a simplified local implementation
of WordPiece tokenization using a small vocabulary.

It uses longest-prefix vocabulary matching and `##` for
continuation tokens.

## Prerequisites

- Python 3
- Python standard library
- Local repository checkout

No model download, GPU, paid API or physical device is required.

## Vocabulary Fixture

```python
vocab = {"play", "##ing", "cat"}
```

## Expected Results

| Input | Expected Output |
|---|---|
| playing | ["play", "##ing"] |
| cat | ["cat"] |
| dog | ["[UNK]"] |

## Run the Example

From the repository root:

```bash
python3 chapters/en/chapter6/applied-labs/r16-t018/example.py
```

## Failure and Recovery

The example first passes missing vocabulary (`None`).

It raises a ValueError with the message:

`Vocabulary is missing.`

The error is caught, and the program continues
with the next valid input and vocabulary.

Expected recovery output:

```text
Error: Vocabulary is missing.
Recovery successful!
Output: ['play', '##ing']
```

## Run Tests

```bash
python3 -m unittest discover -s chapters/en/chapter6/applied-labs/r16-t018 -p "test_*.py"
```

## Scope and Limitations

This is a local simulation using a fixed vocabulary.

It demonstrates longest-prefix matching, continuation
markers, unknown-word handling, and missing-data recovery.

It is not a complete production WordPiece tokenizer.
It does not download or use a trained model.
