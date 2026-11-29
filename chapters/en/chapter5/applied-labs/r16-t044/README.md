# R16-T044: Worked Dataset Strategy Decision Example

- **Lesson connection & limit:** Illustrates choosing between standard `load_dataset()` caching and `streaming=True` using a 3-scenario decision table (normal, boundary, missing-info) with step-by-step state traces. Local simulation only; does not download datasets or inspect real hardware.
- **Invariant tested:** Final decision always matches the recorded `validate_inputs` and `memory_check` trace state, and tampering with any expected decision raises `AssertionError`.
- **Run tests:** `python3 -m unittest discover -s chapters/en/chapter5/applied-labs/r16-t044 -p "test_*.py"`
