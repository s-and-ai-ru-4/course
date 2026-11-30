"""Render a small instruction template without interpreting user data."""
from string import Formatter

TEMPLATE = "Answer the topic: {topic}\nStudent: {name}"
REQUIRED_FIELDS = {"name", "topic"}


def validate_template(template: str, values: dict[str, str]) -> None:
    fields = {field for _, field, _, _ in Formatter().parse(template) if field}
    missing = fields - values.keys()
    unknown = values.keys() - fields
    if missing or unknown:
        raise ValueError(f"template keys mismatch: missing={sorted(missing)}, unknown={sorted(unknown)}")
    if fields != REQUIRED_FIELDS:
        raise ValueError(f"template must use exactly {sorted(REQUIRED_FIELDS)}")


def render_prompt(name: str, topic: str) -> str:
    values = {"name": name, "topic": topic}
    validate_template(TEMPLATE, values)
    # str.format substitutes fields once; braces inside values stay literal.
    return TEMPLATE.format(**values)


if __name__ == "__main__":
    print(render_prompt("Anjan", "safe {topic} text"))
