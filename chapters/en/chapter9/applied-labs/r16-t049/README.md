# R16-T049: UI callback contract

Run from the repository root with Python 3:

```sh
python3 chapters/en/chapter9/applied-labs/r16-t049/example.py
python3 -m unittest discover -s chapters/en/chapter9/applied-labs/r16-t049 -p "test_*.py"
```

Expected output: `{'word_count': 3, 'unique_count': 2}`.

The callback is pure Python and its result schema can be validated independently of Gradio. A controlled input-size comparison gives:

| Input | Word count | Unique count | Correct |
| --- | ---: | ---: | --- |
| `red` | 1 | 1 | yes |
| `red red` | 2 | 1 | yes |
| `red red apple` | 3 | 2 | yes |

All three inputs pass the same contract. The trade-off measured here is only the count of words processed; this is not a latency benchmark or a claim about model accuracy. No UI, model, or remote service is launched.
