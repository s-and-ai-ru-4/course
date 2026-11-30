# R16-T019: BPE pair counting and one merge step

Local, stdlib-only example for `chapters/en/chapter6/5.mdx`. No model download, provider, GPU or device.

## Run
```
python3 chapters/en/chapter6/applied-labs/r16-t019/example.py
python3 -m unittest discover -s chapters/en/chapter6/applied-labs/r16-t019 -p "test_*.py"
```

## Contract
`count_pairs` counts adjacent pairs per word (overlaps count separately, pairs never cross words).
`apply_merge` merges a pair left to right without overlap and keeps order:
`[l,o,w,e,r]` + `(l,o)` -> `[lo,w,e,r]`; unmatched tokens stay separate; `[a,a,a]` + `(a,a)` -> `[aa,a]`.
Invalid input raises `ValueError`.

## Comparison (fixture words: lower, lowest, newer, wider, cycled)
| config | words | top pair (count) | tokens before -> after | reduction | pairs scanned |
|---|---|---|---|---|---|
| small | 1 | (l,o) (1) | 5 -> 4 | 0.2 | 4 |
| medium | 4 | (w,e) (3) | 21 -> 18 | 0.143 | 17 |
| large | 16 | (w,e) (12) | 84 -> 72 | 0.143 | 68 |

Observed trade-off: the best pair can change with corpus size (a one-word corpus favours (l,o) by tie order). Once the corpus is a repetition of the same words, the reduction ratio stays constant while counting work grows linearly.

## Limits
One merge step only; no vocabulary, training loop or real tokenizer. Counts are on 4 hand-picked words and say nothing about real-world model accuracy, hardware or cloud behavior.
