# R16-T048: Chronological evaluation split

Run from the repository root with Python 3:

```sh
python3 chapters/en/chapter2/applied-labs/r16-t048/example.py
python3 -m unittest discover -s chapters/en/chapter2/applied-labs/r16-t048 -p "test_*.py"
```

Expected summary for ten ordered observations: `train=6, validation=2, test=2`.

The split sorts timestamped local observations, rejects duplicate timestamps, and allocates the earliest 60%, next 20%, and latest remainder to the respective sets. This simple fixture guards temporal ordering; real evaluation also depends on choosing a forecast origin, data quality, and a domain-appropriate split policy.

Failure and recovery: duplicate timestamps raise `ValueError` because ordering is ambiguous. Supplying a valid unique timestamp sequence on the next call succeeds. No model is trained or evaluated.
