# R16-T024: Capability Negotiation and Pre-Dispatch Feature Gating

This applied lab accompanies [Chapter 1, Section 6 (`chapters/en/chapter1/6.mdx`)](../../../6.mdx#applied-lab-r16-t024) and demonstrates capability discovery, set intersection, pre-dispatch feature gating, and intermediate state invariant checking.

## Lesson Alignment

- **Concept illustrated:** Before dispatching a capability call between a client and server, both sides advertise their supported capabilities, compute the intersection (`client_caps & server_caps`), and gate every invocation against that negotiated set before executing any handler.
- **State trace and invariant:** Each call records intermediate state transitions (`discover -> intersect -> gate`, followed by `dispatch` only when allowed). `verify_state_invariant` checks that the final output (`negotiated`, `ok`, `dispatched`, `output`, `error`) strictly matches the recorded intermediate states.

## Scope and Limitations (Simulated / Mocked)

- All handlers and capability sets in `example.py` are **simulated/mocked** local deterministic fixtures.
- No model downloads, GPUs, paid providers, external APIs, or network transport are used.
- Simplifications stop at static string capability sets and an in-memory handler dictionary rather than live protocol framing, dynamic capability updates, or real model execution.

## Prerequisites

- Python 3 (standard library only)

## Invocation

Run the fixture example in a fresh process:

```bash
python3 chapters/en/chapter1/applied-labs/r16-t024/example.py
```

Run the unit test suite:

```bash
python3 -m unittest discover -s chapters/en/chapter1/applied-labs/r16-t024 -p "test_*.py"
```

Run the verification script that writes evidence under `work/R16-T024/`:

```bash
python3 work/R16-T024/run_checks.py
```

## Expected Fixture and Output

- **Inputs:** `client_caps = {"tools", "resources"}`, `server_caps = {"tools", "prompts"}`
- **Negotiated intersection:** `["tools"]`
- **Allowed call (`"tools"`):** Trace is `discover -> intersect -> gate -> dispatch`; output has `"ok": true`, `"dispatched": true`, `"error": null`, and simulated echo payload.
- **Rejected call (`"resources"`):** Trace stops at `discover -> intersect -> gate`; output has `"ok": false`, `"dispatched": false`, `"output": null`, and `"error": "capability_not_negotiated: resources"`.
- **Negative invariant check:** Tampering with `dispatched` or `negotiated` causes `verify_state_invariant` to raise `AssertionError`, and failing unit tests exit non-zero.
