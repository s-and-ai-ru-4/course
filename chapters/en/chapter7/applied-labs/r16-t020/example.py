"""
Local prompt budget fixture.

Whitespace tokenization is a teaching approximation.
It is not the real tokenizer of a trained language model.
"""

import argparse
import json


def check_prompt_budget(prompt, budget):
    """Check prompt length and retain at most the configured budget."""

    if budget < 0:
        raise ValueError("Budget cannot be negative")

    tokens = prompt.split()

    retained_tokens = tokens[:budget]
    removed_tokens = len(tokens) - len(retained_tokens)

    return {
        "tokenizer": "whitespace teaching approximation",
        "budget": budget,
        "original_token_count": len(tokens),
        "retained_tokens": retained_tokens,
        "removed_tokens": removed_tokens,
        "truncated": removed_tokens > 0,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Local prompt budget teaching fixture"
    )

    parser.add_argument(
        "--prompt",
        default="one two three four"
    )

    parser.add_argument(
        "--budget",
        type=int,
        default=3
    )

    args = parser.parse_args()

    result = check_prompt_budget(args.prompt, args.budget)

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
