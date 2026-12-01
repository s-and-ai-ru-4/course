# R16-T025: Offline Service Adapter and Worked Decision Table for Hub Integrations

This applied lab accompanies [Chapter 9, Section 5 (`chapters/en/chapter9/5.mdx`)](../../../5.mdx#applied-lab-r16-t025) and provides a deterministic, offline worked decision example for integrating Gradio `Interface.load()` with Hugging Face Hub models and Spaces.

## Lesson Alignment

- **Concept illustrated:** Chapter 9.5 covers loading Hugging Face Hub models with `"huggingface/<model>"` (or `"model/<model>"`) so inference runs via the Hugging Face Inference API instead of local memory, and loading Hugging Face Spaces with `"spaces/<space>"` while optionally overriding parameters such as `inputs="webcam"`.
- **Worked decision table:** `PUBLISHED_DECISION_TABLE` models three explicit scenarios—`normal`, `boundary`, and `missing_information`—each represented as `input_facts`, an expected `decision`, and a `rationale` tied to Chapter 9.5.
- **Offline service adapter:** The external Hub/Space lookup sits behind the callable `HubMetadataAdapter` interface (`Callable[[str], Mapping[str, Any] | None]`) and uses the deterministic local fixture adapter `local_hub_adapter`.
- **Checker behavior:** `check_decision_table()` evaluates every scenario through the callable adapter and raises `AssertionError` if any expected decision is deliberately altered or if a required scenario/rationale is missing.

## Published Decision Table

| Scenario | Input Facts | Expected Decision | Lesson Rationale Summary |
| --- | --- | --- | --- |
| `normal` | `reference="huggingface/EleutherAI/gpt-j-6B"`, `input_override="textbox"`, `prefer_remote_inference=True` | `LOAD_VIA_INFERENCE_API` | Valid Hub model prefix with Inference API enabled delegates inference remotely rather than loading weights in local RAM. |
| `boundary` | `reference="spaces/abidlabs/remove-bg"`, `input_override="audio"`, `prefer_remote_inference=True` | `REJECT_UNSUPPORTED_OVERRIDE` | Space exists and supports `["image", "webcam"]` overrides; `"audio"` is outside the supported override boundary and is rejected before launch. |
| `missing_information` | `reference="huggingface/unknown/unregistered-demo"`, `input_override=None`, `prefer_remote_inference=True` | `REJECT_MISSING_METADATA` | Adapter returns `None` (no Hub/Space metadata), so integration cannot verify existence or runtime mode and is rejected. |

## Scope and What the Mock Does Not Establish

All Hub/Space metadata lookups in `example.py` are **simulated/mocked** using `LOCAL_HUB_FIXTURES`. No `gradio` server, model download, GPU, paid API, or network request is used. Specifically, this local mock **does not establish**:

1. Live HTTP reachability, DNS/TLS behavior, Hub rate limits, or authentication tokens for private/gated repositories.
2. Real Hugging Face Inference API cold starts, model-loading timeouts, request queueing, or inference output quality.
3. Live Space container builds, Gradio version compatibility, Space runtime status, or CPU/GPU/RAM hardware limits.
4. Real Gradio UI launch, `<iframe>` rendering, or browser webcam/audio permissions.

## Prerequisites

- Python 3 (standard library only)

## Invocation

Run the worked decision table checker in a fresh process:

```bash
python3 chapters/en/chapter9/applied-labs/r16-t025/example.py
```

Run the unit tests:

```bash
python3 -m unittest discover -s chapters/en/chapter9/applied-labs/r16-t025 -p "test_*.py"
```

Run the verification script that saves evidence under `work/R16-T025/`:

```bash
python3 work/R16-T025/run_checks.py
```
