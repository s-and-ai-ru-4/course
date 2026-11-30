"""Pure callback contract for a text-analysis UI, without a UI dependency."""
def analyze_text(text: str) -> dict[str, int]:
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    words = text.split()
    return {"word_count": len(words), "unique_count": len(set(words))}

if __name__ == "__main__":
    print(analyze_text("red red apple"))
