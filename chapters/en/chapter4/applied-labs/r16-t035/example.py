def decide_upload(size_gb, authenticated):

    if size_gb is None or authenticated is None:
        return "NEED_INFORMATION"

    if not authenticated:
        return "NEED_AUTHENTICATION"

    if size_gb < 0:
        return "INVALID_SIZE"

    if size_gb > 5:
        return "GIT_LFS"

    return "UPLOAD_FILE"


DECISION_TABLE = [
    {
        "name": "Normal case",
        "size_gb": 1.0,
        "authenticated": True,
        "expected": "UPLOAD_FILE",
    },
    {
        "name": "Boundary case",
        "size_gb": 5.1,
        "authenticated": True,
        "expected": "GIT_LFS",
    },
    {
        "name": "Missing information",
        "size_gb": None,
        "authenticated": True,
        "expected": "NEED_INFORMATION",
    },
]


def check_decision_table(table=DECISION_TABLE):

    for scenario in table:

        actual = decide_upload(
            scenario["size_gb"],
            scenario["authenticated"],
        )

        expected = scenario["expected"]

        assert actual == expected, (
            f"{scenario['name']}: "
            f"expected {expected}, got {actual}"
        )


def local_adapter(method, model_name):

    return {
        "status": "simulated",
        "method": method,
        "model": model_name,
    }


def run_example(size_gb, authenticated, model_name):

    decision = decide_upload(size_gb, authenticated)

    if decision in (
        "NEED_INFORMATION",
        "NEED_AUTHENTICATION",
    ):
        return {
            "decision": decision,
            "result": None,
        }

    result = local_adapter(decision, model_name)

    return {
        "decision": decision,
        "result": result,
    }


if __name__ == "__main__":

    check_decision_table()

    print("Decision table passed.")

    example = run_example(
        size_gb=1.0,
        authenticated=True,
        model_name="example-model",
    )

    print(example)
