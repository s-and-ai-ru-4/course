# R16-T045: Debugging Decision Example with Offline Service Adapter

- **Lesson connection & limit:** Models Chapter 8's debugging workflow (search known errors first, build a minimal repro, then open a forum issue) using a 3-scenario decision table (normal, boundary, missing-info) and an injectable callable lookup adapter (`local_issue_lookup_adapter`).
- **Mock boundaries:** The deterministic offline adapter does not establish live network latency, authentication, rate limits, or real Hub/GitHub search ranking.
- **Run tests:** `python3 -m unittest discover -s chapters/en/chapter8/applied-labs/r16-t045 -p "test_*.py"`
