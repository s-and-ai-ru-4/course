"""
Local whitespace-token budget demonstration.

This is a teaching approximation, not a real model tokenizer.
"""


def apply_budget(text, budget):
    if not isinstance(budget, int) or isinstance(budget, bool):
        raise TypeError("Budget must be an integer")

    if budget < 0:
        raise ValueError("Budget cannot be negative")
    if budget < 0:
        raise ValueError("Budget cannot be negative")

    tokens = text.split()
    retained = tokens[:budget]
    removed = len(tokens) - len(retained)

    return {
        "original_tokens": len(tokens),
        "budget": budget,
        "retained_tokens": retained,
        "removed_tokens": removed,
        "truncated": removed > 0
    }


if __name__ == "__main__":
    sample_text = "one two three four"
    budget = 3

    result = apply_budget(sample_text, budget)

    print("Input:", sample_text)
    print("Budget:", budget)
    print("Original tokens:", result["original_tokens"])
    print("Retained tokens:", result["retained_tokens"])
    print("Removed tokens:", result["removed_tokens"])
    print("Truncated:", result["truncated"])