def count_parameters(manifest, freeze_prefixes=()):
    total = 0
    trainable = 0
    matched_prefixes = set()

    for name, count in manifest.items():
        total += count

        frozen = False

        for prefix in freeze_prefixes:
            if name == prefix or name.startswith(prefix + "."):
                frozen = True
                matched_prefixes.add(prefix)

        if not frozen:
            trainable += count

    unmatched = [
        prefix for prefix in freeze_prefixes
        if prefix not in matched_prefixes
    ]

    return {
        "total_parameters": total,
        "trainable_parameters": trainable,
        "unmatched_freeze_prefixes": unmatched,
    }


if __name__ == "__main__":
    manifest = {
        "encoder": 100,
        "head": 20,
    }

    result = count_parameters(
        manifest,
        freeze_prefixes=("encoder",)
    )

    print(result)
