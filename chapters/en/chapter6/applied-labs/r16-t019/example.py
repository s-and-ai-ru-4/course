"""R16-T019: BPE pair counting and a single merge step (local, stdlib only).

Simplifications: one merge step, whitespace-free pre-tokenized words, no
vocabulary, no training loop, no real tokenizer. Metrics are counts on
tiny fixtures and say nothing about real-model accuracy.
"""
from collections import Counter


def _validate_tokens(tokens):
    if not isinstance(tokens, (list, tuple)) or not all(isinstance(t, str) and t for t in tokens):
        raise ValueError("tokens must be a list of non-empty strings")


def count_pairs(corpus):
    """Count adjacent token pairs over a list of token lists.

    Overlapping occurrences count separately: [a,a,a] has (a,a) twice.
    Pairs never span two words.
    """
    counts = Counter()
    for tokens in corpus:
        _validate_tokens(tokens)
        for left, right in zip(tokens, tokens[1:]):
            counts[(left, right)] += 1
    return counts


def apply_merge(tokens, pair):
    """Merge `pair` left to right without overlap, preserving token order.

    [l,o,w,e,r] + (l,o) -> [lo,w,e,r]; [a,a,a] + (a,a) -> [aa,a].
    """
    _validate_tokens(tokens)
    if not (isinstance(pair, tuple) and len(pair) == 2 and all(isinstance(p, str) and p for p in pair)):
        raise ValueError("pair must be a tuple of two non-empty strings")
    out, i = [], 0
    while i < len(tokens):
        if i + 1 < len(tokens) and (tokens[i], tokens[i + 1]) == pair:
            out.append(pair[0] + pair[1])
            i += 2
        else:
            out.append(tokens[i])
            i += 1
    return out


def top_pair(counts):
    """Most frequent pair; ties broken by first-seen order (Counter insertion order)."""
    if not counts:
        raise ValueError("no pairs to choose from")
    best = max(counts.values())
    return next(p for p, c in counts.items() if c == best)


WORDS = ["lower", "lowest", "newer", "wider"]
CONFIGS = {"small": 1, "medium": 4, "large": 16}  # number of words from the fixture cycle


def build_corpus(n_words):
    return [list(WORDS[i % len(WORDS)]) for i in range(n_words)]


def evaluate(n_words):
    """Merge the top pair across a corpus of n_words; report counts."""
    corpus = build_corpus(n_words)
    counts = count_pairs(corpus)
    pair = top_pair(counts)
    merged = [apply_merge(t, pair) for t in corpus]
    before = sum(len(t) for t in corpus)
    after = sum(len(t) for t in merged)
    return {
        "words": n_words,
        "pair": pair,
        "pair_count": counts[pair],
        "tokens_before": before,
        "tokens_after": after,
        "reduction": round(1 - after / before, 3),
        "pairs_scanned": sum(counts.values()),
    }


def main():
    print("tokens", apply_merge(list("lower"), ("l", "o")))
    for name, n in CONFIGS.items():
        r = evaluate(n)
        print(name, r)


if __name__ == "__main__":
    main()
