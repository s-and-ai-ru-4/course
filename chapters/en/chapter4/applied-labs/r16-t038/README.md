# R16-T038: Token-Budget Preflight

## Purpose

This local teaching example checks whether a prompt exceeds a configured
token budget before processing it.

It demonstrates:
- Keeping tokens up to the configured budget
- Counting removed tokens
- Reporting whether truncation occurred
- Handling empty and invalid input
- Recovering by processing the next valid input

## Important limitation

This example uses Python's `str.split()` to split text on whitespace.

This is only a teaching approximation. It is NOT an actual language-model
tokenizer and does not predict the exact token count of a real model.

The example runs locally and does not call a cloud service or a language model.

## Run the example

From the repository root:

```bash
python3 chapters/en/chapter4/applied-labs/r16-t038/example.py
