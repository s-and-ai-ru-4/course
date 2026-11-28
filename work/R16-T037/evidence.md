# R16-T037 Evidence

## Input

Parameter manifest:

- encoder: 100
- head: 20

Freeze prefix:

- encoder

## Expected output

- Total parameters: 120
- Trainable parameters: 20
- Unmatched freeze prefixes: []

## Actual output

```text
{'total_parameters': 120, 'trainable_parameters': 20, 'unmatched_freeze_prefixes': []}
## Tool versions

- Python: 3.13.0
- Test framework: Python unittest (standard library)
