
def tokenize_word(word, vocab):
    if vocab is None:
        raise ValueError("Vocabulary is missing.")

    if not isinstance(word, str) or not word:
        raise ValueError("Word must be a non-empty string.")

    tokens = []
    start = 0

    while start < len(word):
        match = None

        for end in range(len(word), start, -1):
            if start == 0:
                piece = word[start:end]
            else:
                piece = "##" + word[start:end]

            if piece in vocab:
                match = piece
                break

        if match is None:
            return ["[UNK]"]

        tokens.append(match)
        start += len(match.replace("##", ""))

    return tokens


if __name__ == "__main__":
    vocab = {"play", "##ing", "cat"}

    try:
        tokenize_word("playing", None)
    except ValueError as error:
        print("Error:", error)

    print("Recovery successful!")
    print("Output:", tokenize_word("playing", vocab))

    print("cat:", tokenize_word("cat", vocab))
    print("dog:", tokenize_word("dog", vocab))
