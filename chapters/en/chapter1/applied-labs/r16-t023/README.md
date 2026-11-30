# R16-T023: Token Budget Demonstration

## Purpose

This lab demonstrates a simple local token budget using Python whitespace splitting.

This is a teaching approximation, not a real model tokenizer. Real AI models may split text differently.

## How it works

The program:
1. Splits input text into whitespace-separated tokens.
2. Retains tokens up to the given budget.
3. Counts removed tokens.
4. Reports whether truncation occurred.

## Run the example

From the repository root, run:

```bash
python3 chapters/en/chapter1/applied-labs/r16-t023/example.pypython3 -m unittest discover -s chapters/en/chapter1/applied-labs/r16-t023 -p "test_*.py" -v