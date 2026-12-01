"""Unit tests for the Chapter 9.5 offline Hub/Space integration decision table."""

from __future__ import annotations

import copy
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))

from example import (  # noqa: E402
    MOCK_LIMITATIONS,
    PUBLISHED_DECISION_TABLE,
    check_decision_table,
    decide_hub_integration,
    local_hub_adapter,
    run_fixture,
)


class HubIntegrationDecisionTests(unittest.TestCase):
    """Test normal, boundary, missing-information, adapter injection, and checker failures."""

    def test_published_decision_table_passes_checker(self) -> None:
        rows = check_decision_table(PUBLISHED_DECISION_TABLE, hub_adapter=local_hub_adapter)
        by_name = {row["scenario"]: row for row in rows}

        self.assertEqual(set(by_name.keys()), {"normal", "boundary", "missing_information"})
        self.assertEqual(by_name["normal"]["actual_decision"], "LOAD_VIA_INFERENCE_API")
        self.assertEqual(by_name["boundary"]["actual_decision"], "REJECT_UNSUPPORTED_OVERRIDE")
        self.assertEqual(
            by_name["missing_information"]["actual_decision"],
            "REJECT_MISSING_METADATA",
        )

    def test_normal_model_prefix_equivalence_and_space_supported_override(self) -> None:
        via_model_prefix = decide_hub_integration(
            {"reference": "model/EleutherAI/gpt-j-6B", "prefer_remote_inference": True}
        )
        self.assertEqual(via_model_prefix["decision"], "LOAD_VIA_INFERENCE_API")
        self.assertEqual(via_model_prefix["canonical_reference"], "huggingface/EleutherAI/gpt-j-6B")

        supported_space = decide_hub_integration(
            {"reference": "spaces/abidlabs/remove-bg", "input_override": "webcam"}
        )
        self.assertEqual(supported_space["decision"], "LOAD_SPACE_WITH_OVERRIDE")

    def test_boundary_and_missing_information_cases(self) -> None:
        local_only = decide_hub_integration(
            {"reference": "huggingface/EleutherAI/gpt-j-6B", "prefer_remote_inference": False}
        )
        self.assertEqual(local_only["decision"], "REJECT_INFERENCE_API_UNAVAILABLE")

        missing_prefix = decide_hub_integration({"reference": "EleutherAI/gpt-j-6B"})
        self.assertEqual(missing_prefix["decision"], "REJECT_MISSING_METADATA")

        incomplete_metadata = decide_hub_integration(
            {"reference": "huggingface/org/partial"},
            hub_adapter=lambda ref: {"exists": True, "kind": "model"},
        )
        self.assertEqual(incomplete_metadata["decision"], "REJECT_MISSING_METADATA")

    def test_callable_adapter_interface_receives_canonical_lookup(self) -> None:
        seen_lookups: list[str] = []

        def fake_adapter(ref: str) -> dict[str, object] | None:
            seen_lookups.append(ref)
            return {
                "exists": True,
                "kind": "model",
                "inference_api_enabled": True,
            }

        result = decide_hub_integration(
            {"reference": "model/custom/demo-lm", "prefer_remote_inference": True},
            hub_adapter=fake_adapter,
        )
        self.assertEqual(seen_lookups, ["huggingface/custom/demo-lm"])
        self.assertEqual(result["decision"], "LOAD_VIA_INFERENCE_API")

    def test_deliberate_wrong_decision_fails_checker(self) -> None:
        tampered = copy.deepcopy(list(PUBLISHED_DECISION_TABLE))
        tampered[1]["decision"] = "LOAD_SPACE_WITH_OVERRIDE"

        with self.assertRaises(AssertionError):
            check_decision_table(tampered, hub_adapter=local_hub_adapter)

        missing_scenario = copy.deepcopy(list(PUBLISHED_DECISION_TABLE))[:2]
        with self.assertRaises(AssertionError):
            check_decision_table(missing_scenario, hub_adapter=local_hub_adapter)

    def test_fixture_explicitly_lists_mock_limitations(self) -> None:
        output = run_fixture()
        self.assertTrue(output["simulated_adapter"])
        self.assertEqual(len(output["mock_limitations"]), len(MOCK_LIMITATIONS))
        self.assertGreaterEqual(len(output["mock_limitations"]), 3)


if __name__ == "__main__":
    unittest.main()
