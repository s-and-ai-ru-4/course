def preflight(prompt, budget):
    if not isinstance(prompt, str):
        raise ValueError("prompt must be a string")

    if not isinstance(budget, int) or isinstance(budget, bool):
        raise ValueError("budget must be an integer")

    if budget < 0:
        raise ValueError("budget must be non-negative")

    # Teaching approximation: split on whitespace.
    tokens = prompt.split()

    retained = tokens[:budget]
    removed = len(tokens) - len(retained)

    return {
        "retained_tokens": retained,
        "removed_tokens": removed,
        "truncated": removed > 0,
    }


def main():
    budget = 3
    prompt = "one two three four"

    print("Teaching approximation: whitespace tokenization")
    print("Input:", prompt)
    print("Budget:", budget)
    print("Result:", preflight(prompt, budget))

    print("Empty input:", preflight("", budget))

    try:
        preflight(None, budget)
    except ValueError as error:
        print("Invalid input:", error)

    print("Recovery:", preflight("next valid input", budget))


if __name__ == "__main__":
    main()
