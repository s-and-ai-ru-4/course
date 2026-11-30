# R16-T020: Local Prompt Token Budget Fixture

## Objective

This local example demonstrates how a prompt can be checked against a
configured token budget before processing.

It uses Python's standard library only.

## Important limitation

Whitespace splitting is a teaching approximation, not the actual tokenizer
used by a trained causal language model. Real tokenizers can split words
into multiple subword tokens.

This fixture does not download or train a model and does not simulate
real GPU memory, cloud services, or model performance.

## Prerequisites

- Python 3
- A local repository checkout

## Run the example

From the repository root:

    python3 chapters/en/chapter7/applied-labs/r16-t020/example.py --prompt "one two three four" --budget 3

Expected output:

    {
      "tokenizer": "whitespace teaching approximation",
      "budget": 3,
      "original_token_count": 4,
      "retained_tokens": [
        "one",
        "two",
        "three"
      ],
      "removed_tokens": 1,
      "truncated": true
    }

## Boundary examples

Empty prompt:

    python3 chapters/en/chapter7/applied-labs/r16-t020/example.py --prompt "" --budget 3

Expected: no retained tokens, zero removed tokens, truncated false.

Negative budget:

    python3 chapters/en/chapter7/applied-labs/r16-t020/example.py --prompt "one two" --budget -1

Expected: ValueError and a nonzero exit.

## Applied questions

### 1. Predict an output

Question: What happens when the prompt is "one two three four" and the budget is 3?

Answer: The retained tokens are ["one", "two", "three"], one token is removed,
and truncated is true.

Rationale: The fixture splits on whitespace and retains only the first
three tokens.

Executable check:

    python3 -m unittest discover -s chapters/en/chapter7/applied-labs/r16-t020 -p "test_*.py" -v

Test: test_normal_prompt

### 2. Diagnose a failure

Question: What happens if the configured budget is -1?

Answer: The function raises ValueError.

Rationale: A negative token budget is invalid and must be rejected before
truncation.

Executable check:

    python3 -m unittest discover -s chapters/en/chapter7/applied-labs/r16-t020 -p "test_*.py" -v

Test: test_negative_budget

### 3. Choose a boundary policy

Question: What should happen when the input prompt is empty?

Answer: Retain an empty list, report zero removed tokens, and set truncated
to false.

Rationale: There are no input tokens to retain or remove.

Executable check:

    python3 -m unittest discover -s chapters/en/chapter7/applied-labs/r16-t020 -p "test_*.py" -v

Test: test_empty_prompt

## Run all tests

    python3 -m unittest discover -s chapters/en/chapter7/applied-labs/r16-t020 -p "test_*.py" -v

The test suite also checks zero budget and a budget larger than the prompt.
