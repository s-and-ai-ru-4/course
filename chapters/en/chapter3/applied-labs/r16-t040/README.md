# R16-T040: Gradient-Accumulation Accounting & Scenario Assessment

- **Lesson connection & limit:** Simulates `Trainer` optimizer-step scheduling with `gradient_accumulation_steps`, including explicit final partial-group flushing (`10` batches, accum `4` -> `[4, 8, 10]`; `0` batches -> `[]`). Pure Python 3 accounting simulation; does not run PyTorch autograd, loss scaling, or GPU hardware.
- **Applied assessment:** Includes 3 applied questions (`Q1_predict_output`, `Q2_diagnose_failure`, `Q3_boundary_policy`) verified by `verify_applied_questions()`.
- **Run tests:** `python3 -m unittest discover -s chapters/en/chapter3/applied-labs/r16-t040 -p "test_*.py"`
