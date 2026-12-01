"""Offline Hub/Space integration decision table and deterministic local adapter.

This module illustrates Chapter 9, Section 5 ("Integrations with the Hugging Face Hub")
using an offline callable adapter interface and small local fixtures. All Hub/Space
lookups are simulated/mocked locally: no network calls, Gradio launch, model download,
GPU, or paid provider is used.
"""

from __future__ import annotations

import copy
import json
from typing import Any, Callable, Mapping, Sequence

HubMetadataAdapter = Callable[[str], Mapping[str, Any] | None]

LOCAL_HUB_FIXTURES: dict[str, dict[str, Any]] = {
    "huggingface/EleutherAI/gpt-j-6B": {
        "exists": True,
        "kind": "model",
        "inference_api_enabled": True,
        "requires_auth": False,
    },
    "spaces/abidlabs/remove-bg": {
        "exists": True,
        "kind": "space",
        "runtime_ready": True,
        "supported_input_overrides": ["image", "webcam"],
    },
}

MOCK_LIMITATIONS: tuple[str, ...] = (
    "Does not test live HTTP requests, DNS/TLS, rate limits, or Hugging Face Hub auth tokens.",
    "Does not verify real Inference API cold starts, queueing, timeouts, or model output quality.",
    "Does not verify live Space container builds, Gradio runtime versions, or hardware limits.",
    "Does not launch a real Gradio Interface or embed/render browser iframes or webcam streams.",
)


def local_hub_adapter(reference: str) -> dict[str, Any] | None:
    """Deterministic local mock adapter for Hub model and Space metadata."""
    entry = LOCAL_HUB_FIXTURES.get(reference)
    return copy.deepcopy(entry) if entry is not None else None


def parse_hub_reference(reference: Any) -> tuple[str, str] | None:
    """Parse a Gradio Interface.load reference into (kind, canonical_reference)."""
    if not isinstance(reference, str):
        return None
    cleaned = reference.strip()
    if not cleaned:
        return None

    for prefix, kind, canonical_prefix in (
        ("huggingface/", "model", "huggingface/"),
        ("model/", "model", "huggingface/"),
        ("spaces/", "space", "spaces/"),
    ):
        if cleaned.startswith(prefix):
            slug = cleaned[len(prefix) :].strip("/")
            if slug:
                return kind, f"{canonical_prefix}{slug}"
            return None
    return None


def decide_hub_integration(
    input_facts: Mapping[str, Any],
    hub_adapter: HubMetadataAdapter = local_hub_adapter,
) -> dict[str, Any]:
    """Evaluate input facts through the callable Hub adapter and return a decision."""
    parsed = parse_hub_reference(input_facts.get("reference"))
    if parsed is None:
        return {
            "decision": "REJECT_MISSING_METADATA",
            "canonical_reference": None,
            "kind": None,
            "simulated_adapter": True,
        }

    kind, canonical_ref = parsed
    metadata = hub_adapter(canonical_ref)
    if metadata is None or not metadata.get("exists", False):
        return {
            "decision": "REJECT_MISSING_METADATA",
            "canonical_reference": canonical_ref,
            "kind": kind,
            "simulated_adapter": True,
        }

    if kind == "model":
        inference_api_enabled = metadata.get("inference_api_enabled")
        if not isinstance(inference_api_enabled, bool):
            decision = "REJECT_MISSING_METADATA"
        elif input_facts.get("prefer_remote_inference", True) and inference_api_enabled:
            decision = "LOAD_VIA_INFERENCE_API"
        else:
            decision = "REJECT_INFERENCE_API_UNAVAILABLE"
        return {
            "decision": decision,
            "canonical_reference": canonical_ref,
            "kind": kind,
            "simulated_adapter": True,
        }

    runtime_ready = metadata.get("runtime_ready")
    supported_overrides = metadata.get("supported_input_overrides")
    if not isinstance(runtime_ready, bool) or not isinstance(supported_overrides, Sequence) or isinstance(supported_overrides, (str, bytes)):
        decision = "REJECT_MISSING_METADATA"
    elif not runtime_ready:
        decision = "REJECT_SPACE_NOT_READY"
    else:
        input_override = input_facts.get("input_override")
        if input_override is None:
            decision = "LOAD_SPACE_DEFAULT"
        elif input_override in supported_overrides:
            decision = "LOAD_SPACE_WITH_OVERRIDE"
        else:
            decision = "REJECT_UNSUPPORTED_OVERRIDE"

    return {
        "decision": decision,
        "canonical_reference": canonical_ref,
        "kind": kind,
        "simulated_adapter": True,
    }


PUBLISHED_DECISION_TABLE: tuple[dict[str, Any], ...] = (
    {
        "scenario": "normal",
        "input_facts": {
            "reference": "huggingface/EleutherAI/gpt-j-6B",
            "input_override": "textbox",
            "prefer_remote_inference": True,
        },
        "decision": "LOAD_VIA_INFERENCE_API",
        "rationale": (
            "Chapter 9.5 explains that passing 'huggingface/<model>' (or 'model/<model>') "
            "to gr.Interface.load() uses the Hugging Face Inference API instead of loading "
            "large model weights into local memory."
        ),
    },
    {
        "scenario": "boundary",
        "input_facts": {
            "reference": "spaces/abidlabs/remove-bg",
            "input_override": "audio",
            "prefer_remote_inference": True,
        },
        "decision": "REJECT_UNSUPPORTED_OVERRIDE",
        "rationale": (
            "Chapter 9.5 shows that Spaces loaded via 'spaces/<space>' can customize parameters "
            "such as inputs='webcam'. Requesting an override ('audio') outside the Space's "
            "supported input modalities (['image', 'webcam']) crosses the compatibility boundary "
            "and is rejected before launch."
        ),
    },
    {
        "scenario": "missing_information",
        "input_facts": {
            "reference": "huggingface/unknown/unregistered-demo",
            "input_override": None,
            "prefer_remote_inference": True,
        },
        "decision": "REJECT_MISSING_METADATA",
        "rationale": (
            "When the Hub adapter returns no metadata for the requested reference, it cannot "
            "establish whether the target exists or supports the Inference API or Space runtime, "
            "so integration is rejected rather than assumed."
        ),
    },
)


def check_decision_table(
    table: Sequence[Mapping[str, Any]] = PUBLISHED_DECISION_TABLE,
    hub_adapter: HubMetadataAdapter = local_hub_adapter,
) -> list[dict[str, Any]]:
    """Verify every published scenario against the adapter-backed evaluator.

    Raises AssertionError if any scenario is malformed or if its expected
    decision differs from the evaluated decision.
    """
    if not table:
        raise AssertionError("Decision table must contain at least one scenario.")

    seen_scenarios: set[str] = set()
    rows: list[dict[str, Any]] = []

    for row in table:
        scenario = row.get("scenario")
        input_facts = row.get("input_facts")
        expected_decision = row.get("decision")
        rationale = row.get("rationale")

        if not isinstance(scenario, str) or not scenario:
            raise AssertionError(f"Invalid scenario identifier: {scenario!r}")
        if scenario in seen_scenarios:
            raise AssertionError(f"Duplicate scenario identifier: {scenario!r}")
        seen_scenarios.add(scenario)

        if not isinstance(input_facts, Mapping):
            raise AssertionError(f"Scenario {scenario!r} input_facts must be a mapping.")
        if not isinstance(expected_decision, str) or not expected_decision:
            raise AssertionError(f"Scenario {scenario!r} must declare a non-empty decision.")
        if not isinstance(rationale, str) or not rationale.strip():
            raise AssertionError(f"Scenario {scenario!r} must include a lesson rationale.")

        evaluated = decide_hub_integration(input_facts, hub_adapter=hub_adapter)
        actual_decision = evaluated["decision"]
        if actual_decision != expected_decision:
            raise AssertionError(
                f"Decision mismatch for scenario {scenario!r}: "
                f"expected {expected_decision!r}, evaluated {actual_decision!r}"
            )

        rows.append(
            {
                "scenario": scenario,
                "input_facts": dict(input_facts),
                "expected_decision": expected_decision,
                "actual_decision": actual_decision,
                "canonical_reference": evaluated["canonical_reference"],
                "kind": evaluated["kind"],
                "rationale": rationale,
            }
        )

    for required in ("normal", "boundary", "missing_information"):
        if required not in seen_scenarios:
            raise AssertionError(f"Decision table is missing required scenario {required!r}.")

    return rows


def run_fixture() -> dict[str, Any]:
    """Run the published decision table checker with the local deterministic adapter."""
    results = check_decision_table(PUBLISHED_DECISION_TABLE, hub_adapter=local_hub_adapter)
    return {
        "simulated_adapter": True,
        "mock_limitations": list(MOCK_LIMITATIONS),
        "scenarios": results,
    }


if __name__ == "__main__":
    print(json.dumps(run_fixture(), indent=2))
