# R16-T043: Token-to-Character Alignment

- **Lesson connection & limit:** Illustrates half-open `[start, end)` character offsets from fast tokenizers on `"red apple"` with spans `[(0, 3), (4, 9)]`. Local simulation only; does not load a pretrained Rust `PreTrainedTokenizerFast` or handle special tokens/subword normalization.
- **Comparison:** Verifies that `char_to_token_direct` matches the independent per-character table `char_to_token_table` across every character index (`char 5 -> 1`, `char 3 -> None`).
- **Run tests:** `python3 -m unittest discover -s chapters/en/chapter6/applied-labs/r16-t043 -p "test_*.py"`
