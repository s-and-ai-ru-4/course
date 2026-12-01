"""Unit tests for capability discovery, intersection, and pre-dispatch gating."""

from __future__ import annotations

import copy
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))

from example import (  # noqa: E402
    DEFAULT_CLIENT_CAPABILITIES,
    DEFAULT_SERVER_CAPABILITIES,
    negotiate_and_invoke,
    run_fixture,
    verify_state_invariant,
)


class CapabilityNegotiationTests(unittest.TestCase):
    """Test normal, boundary, failure, and invariant-violation scenarios."""

    def test_normal_negotiates_tools_and_dispatches(self) -> None:
        calls: list[tuple[str, object]] = []
        handlers = {
            "tools": lambda payload: calls.append(("tools", payload)) or {"ran": True},
            "resources": lambda payload: calls.append(("resources", payload)) or {"ran": True},
        }

        result = negotiate_and_invoke(
            DEFAULT_CLIENT_CAPABILITIES,
            DEFAULT_SERVER_CAPABILITIES,
            "tools",
            payload={"arg": 1},
            handlers=handlers,
        )

        verify_state_invariant(result)
        self.assertTrue(result["ok"])
        self.assertTrue(result["dispatched"])
        self.assertEqual(result["negotiated"], ["tools"])
        self.assertEqual(calls, [("tools", {"arg": 1})])
        self.assertEqual([step["step"] for step in result["trace"]], ["discover", "intersect", "gate", "dispatch"])

    def test_failure_rejects_unnegotiated_resources_before_dispatch(self) -> None:
        calls: list[tuple[str, object]] = []
        handlers = {
            "tools": lambda payload: calls.append(("tools", payload)) or {"ran": True},
            "resources": lambda payload: calls.append(("resources", payload)) or {"ran": True},
        }

        result = negotiate_and_invoke(
            DEFAULT_CLIENT_CAPABILITIES,
            DEFAULT_SERVER_CAPABILITIES,
            "resources",
            payload={"uri": "local://doc/1"},
            handlers=handlers,
        )

        verify_state_invariant(result)
        self.assertFalse(result["ok"])
        self.assertFalse(result["dispatched"])
        self.assertEqual(result["negotiated"], ["tools"])
        self.assertEqual(result["error"], "capability_not_negotiated: resources")
        self.assertIsNone(result["output"])
        self.assertEqual(calls, [], "Handler must not be called when capability is not negotiated")
        self.assertEqual([step["step"] for step in result["trace"]], ["discover", "intersect", "gate"])

    def test_boundary_disjoint_and_empty_capability_sets(self) -> None:
        disjoint = negotiate_and_invoke({"resources"}, {"prompts"}, "resources")
        verify_state_invariant(disjoint)
        self.assertFalse(disjoint["ok"])
        self.assertFalse(disjoint["dispatched"])
        self.assertEqual(disjoint["negotiated"], [])

        empty_client = negotiate_and_invoke(set(), {"tools"}, "tools")
        verify_state_invariant(empty_client)
        self.assertFalse(empty_client["ok"])
        self.assertFalse(empty_client["dispatched"])
        self.assertEqual(empty_client["negotiated"], [])

    def test_boundary_invalid_inputs_and_missing_handler(self) -> None:
        with self.assertRaises(ValueError):
            negotiate_and_invoke({"tools", ""}, {"tools"}, "tools")

        with self.assertRaises(ValueError):
            negotiate_and_invoke({"tools"}, {"tools"}, "   ")

        with self.assertRaises(KeyError):
            negotiate_and_invoke({"tools"}, {"tools"}, "tools", handlers={})

    def test_deliberate_wrong_result_breaks_invariant(self) -> None:
        fixture_output = run_fixture()
        tampered_rejected = copy.deepcopy(fixture_output["rejected_invocation"])
        tampered_rejected["dispatched"] = True

        with self.assertRaises(AssertionError):
            verify_state_invariant(tampered_rejected)

        tampered_negotiated = copy.deepcopy(fixture_output["allowed_invocation"])
        tampered_negotiated["negotiated"] = ["tools", "resources"]

        with self.assertRaises(AssertionError):
            verify_state_invariant(tampered_negotiated)


if __name__ == "__main__":
    unittest.main()
