# R16-T026: Normalization with Offsets (Refactored Teaching Example)

This applied lab accompanies [Chapter 6, Section 4 (`chapters/en/chapter6/4.mdx`)](../../../4.mdx#applied-lab-r16-t026) and demonstrates whitespace normalization while retaining character-span offsets back into the original string.

## Lesson Alignment

- **Concept illustrated:** Chapter 6.4 explains that normalization cleans up redundant whitespace while pre-tokenization tracks original character offset intervals `(start, end)` so tokens map cleanly back to the raw input even when spaces collapse.
- **Baseline and refactor:** `example.py` first implements `normalize_with_offsets_baseline(text)`, then extracts the named responsibility `scan_whitespace_spans(text)` into `normalize_with_offsets(text)` while keeping the exact same return contract (`original`, `normalized`, and `tokens` with `[start, end)` spans and `slice`).
- **Equivalence proof:** `assert_contract_and_equivalence(baseline, refactored)` checks exact before/after equality and verifies that `original[start:end] == token` for every emitted token.

## Scope and Limitations

- Uses only Python 3 standard-library string scanning on small local fixtures (local deterministic example; no Hugging Face `tokenizers` download, pretrained model, GPU, or external API is used).
- Simplifications stop at whitespace-delimited splitting (`str.isspace()`): unlike `bert-base-uncased` or `gpt2` in Chapter 6.4, it does not lowercase, strip Unicode accents, apply NFC/NFKC normalization, split punctuation, or perform subword tokenization.

## Prerequisites

- Python 3 (standard library only)

## Invocation

Run the fixture equivalence script in a fresh process:

```bash
python3 chapters/en/chapter6/applied-labs/r16-t026/example.py
```

Run the unit tests:

```bash
python3 -m unittest discover -s chapters/en/chapter6/applied-labs/r16-t026 -p "test_*.py"
```

Run the verification script that writes evidence under `work/R16-T026/`:

```bash
python3 work/R16-T026/run_checks.py
```

## Expected Fixture and Output

- **Fixture input:** `"  red   apple "` (2 leading spaces, 3 middle spaces, 1 trailing space)
- **Normalized output:** `"red apple"`
- **Token spans:**
  - `"red"` at `[2, 5)` (`"  red   apple "[2:5] == "red"`)
  - `"apple"` at `[8, 13)` (`"  red   apple "[8:13] == "apple"`)
- **Before/after equivalence:** `baseline == refactored` is `True`; deliberate span or normalization tampering raises `AssertionError`.
