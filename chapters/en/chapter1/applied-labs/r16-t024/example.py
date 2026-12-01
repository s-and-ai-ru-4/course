"""Local capability discovery, intersection, and pre-dispatch feature gating example.

All handlers and capability sets in this module are local deterministic fixtures
(simulated/mocked behavior); no model download, paid provider, GPU, or network
service is used.
"""

from __future__ import annotations

import json
from typing import Any, Callable, Iterable, Mapping

DEFAULT_CLIENT_CAPABILITIES: frozenset[str] = frozenset({"tools", "resources"})
DEFAULT_SERVER_CAPABILITIES: frozenset[str] = frozenset({"tools", "prompts"})

HandlerFn = Callable[[Any], Any]


def _default_mock_handlers() -> dict[str, HandlerFn]:
    """Return local simulated handlers for negotiated capabilities."""
    return {
        "tools": lambda payload: {
            "simulated": True,
            "capability": "tools",
            "echo": payload,
        },
        "resources": lambda payload: {
            "simulated": True,
            "capability": "resources",
            "echo": payload,
        },
        "prompts": lambda payload: {
            "simulated": True,
            "capability": "prompts",
            "echo": payload,
        },
    }


def normalize_capabilities(caps: Iterable[str]) -> frozenset[str]:
    """Validate and normalize an iterable of capability names into a frozenset."""
    normalized: set[str] = set()
    for item in caps:
        if not isinstance(item, str) or not item.strip():
            raise ValueError(f"Capability name must be a non-empty string, got {item!r}")
        normalized.add(item.strip())
    return frozenset(normalized)


def negotiate_and_invoke(
    client_caps: Iterable[str],
    server_caps: Iterable[str],
    capability: str,
    payload: Any = None,
    handlers: Mapping[str, HandlerFn] | None = None,
) -> dict[str, Any]:
    """Discover capabilities, intersect sets, gate the request, and optionally dispatch.

    Records the intermediate state after each step in ``trace`` and rejects any
    capability not in the negotiated intersection before dispatch.
    """
    if not isinstance(capability, str) or not capability.strip():
        raise ValueError(f"Requested capability must be a non-empty string, got {capability!r}")
    requested = capability.strip()

    trace: list[dict[str, Any]] = []

    # Step 1: Discover local/client and server capability sets.
    client_set = normalize_capabilities(client_caps)
    server_set = normalize_capabilities(server_caps)
    trace.append(
        {
            "step": "discover",
            "client_caps": sorted(client_set),
            "server_caps": sorted(server_set),
        }
    )

    # Step 2: Intersect capability sets to determine negotiated capabilities.
    negotiated_set = client_set & server_set
    negotiated_list = sorted(negotiated_set)
    trace.append(
        {
            "step": "intersect",
            "negotiated": negotiated_list,
        }
    )

    # Step 3: Gate invocation before dispatch.
    allowed = requested in negotiated_set
    reason = "negotiated" if allowed else f"capability_not_negotiated: {requested}"
    trace.append(
        {
            "step": "gate",
            "requested": requested,
            "allowed": allowed,
            "reason": reason,
        }
    )

    if not allowed:
        return {
            "ok": False,
            "requested": requested,
            "negotiated": negotiated_list,
            "dispatched": False,
            "output": None,
            "error": reason,
            "trace": trace,
        }

    # Step 4: Dispatch to local simulated handler only after gate passes.
    handler_table = dict(_default_mock_handlers()) if handlers is None else dict(handlers)
    if requested not in handler_table:
        raise KeyError(f"No handler registered for negotiated capability {requested!r}")

    output = handler_table[requested](payload)
    trace.append(
        {
            "step": "dispatch",
            "capability": requested,
            "dispatched": True,
            "handler_output": output,
        }
    )

    return {
        "ok": True,
        "requested": requested,
        "negotiated": negotiated_list,
        "dispatched": True,
        "output": output,
        "error": None,
        "trace": trace,
    }


def verify_state_invariant(result: Mapping[str, Any]) -> None:
    """Assert the invariant linking intermediate trace states to the final output."""
    trace = result.get("trace")
    if not isinstance(trace, list) or len(trace) < 3:
        raise AssertionError(f"Expected at least 3 trace steps, got {trace!r}")

    discover_step, intersect_step, gate_step = trace[0], trace[1], trace[2]
    if discover_step.get("step") != "discover":
        raise AssertionError(f"Step 0 must be 'discover', got {discover_step!r}")
    if intersect_step.get("step") != "intersect":
        raise AssertionError(f"Step 1 must be 'intersect', got {intersect_step!r}")
    if gate_step.get("step") != "gate":
        raise AssertionError(f"Step 2 must be 'gate', got {gate_step!r}")

    expected_negotiated = sorted(
        set(discover_step["client_caps"]) & set(discover_step["server_caps"])
    )
    if intersect_step.get("negotiated") != expected_negotiated:
        raise AssertionError(
            f"Intersect state {intersect_step.get('negotiated')!r} != {expected_negotiated!r}"
        )
    if result.get("negotiated") != expected_negotiated:
        raise AssertionError(
            f"Final negotiated {result.get('negotiated')!r} != {expected_negotiated!r}"
        )

    expected_allowed = result.get("requested") in expected_negotiated
    if gate_step.get("allowed") is not expected_allowed:
        raise AssertionError(
            f"Gate allowed={gate_step.get('allowed')!r} != expected {expected_allowed!r}"
        )

    if result.get("dispatched") is not expected_allowed:
        raise AssertionError(
            f"Final dispatched={result.get('dispatched')!r} != gate allowed={expected_allowed!r}"
        )
    if result.get("ok") is not expected_allowed:
        raise AssertionError(
            f"Final ok={result.get('ok')!r} != expected {expected_allowed!r}"
        )

    if expected_allowed:
        if len(trace) != 4 or trace[3].get("step") != "dispatch":
            raise AssertionError(f"Allowed invocation must record 4th 'dispatch' step: {trace!r}")
        if result.get("error") is not None:
            raise AssertionError(f"Allowed invocation must have error=None, got {result.get('error')!r}")
    else:
        if len(trace) != 3:
            raise AssertionError(f"Rejected invocation must stop after 3 steps: {trace!r}")
        if result.get("output") is not None:
            raise AssertionError(f"Rejected invocation must have output=None, got {result.get('output')!r}")


def run_fixture() -> dict[str, Any]:
    """Run the standard fixture for negotiated ('tools') and rejected ('resources') calls."""
    allowed_result = negotiate_and_invoke(
        DEFAULT_CLIENT_CAPABILITIES,
        DEFAULT_SERVER_CAPABILITIES,
        "tools",
        payload={"name": "local_echo"},
    )
    verify_state_invariant(allowed_result)

    rejected_result = negotiate_and_invoke(
        DEFAULT_CLIENT_CAPABILITIES,
        DEFAULT_SERVER_CAPABILITIES,
        "resources",
        payload={"uri": "local://doc/1"},
    )
    verify_state_invariant(rejected_result)

    return {
        "fixture": {
            "client_caps": sorted(DEFAULT_CLIENT_CAPABILITIES),
            "server_caps": sorted(DEFAULT_SERVER_CAPABILITIES),
            "negotiated": ["tools"],
        },
        "allowed_invocation": allowed_result,
        "rejected_invocation": rejected_result,
    }


if __name__ == "__main__":
    print(json.dumps(run_fixture(), indent=2))
