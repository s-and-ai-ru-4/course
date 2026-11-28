# R16-T036: Worked Decision Example

## Purpose

This local Python example demonstrates a small decision-making process and a refactoring that preserves its behaviour.

It connects to Chapter 8 of the course, which discusses debugging, understanding errors, and asking for help when a problem cannot be solved independently.

## Scenarios

The example contains three scenarios:

- **Normal:** A valid, authenticated file is accepted for upload.
- **Boundary:** A file of exactly 5000 MB is accepted because the Git LFS condition is strictly greater than 5000 MB.
- **Missing information:** If the file size or authentication information is missing, the decision is `NEED_INFORMATION`.

## Refactoring

The original `baseline_decide_action` function contains the complete decision logic.

The refactored version extracts the file-size decision into the named function `decide_size`. The main function handles missing information and authentication before delegating size-related decisions.

The tests compare the refactored output with the baseline output for every fixture.

## Running the example

Run one scenario in a fresh process:

```bash
python3 chapters/en/chapter8/applied-labs/r16-t036/example.py normal
python3 chapters/en/chapter8/applied-labs/r16-t036/example.py boundary
python3 chapters/en/chapter8/applied-labs/r16-t036/example.py missing
```

Run the tests:

```bash
python3 -m unittest discover -s chapters/en/chapter8/applied-labs/r16-t036 -p "test_*.py"
```

## Limitations

This is a deterministic teaching example, not a real file-upload service.

It does not upload files, contact a server, use a trained model, or verify real authentication. The decisions are based only on the local fixture values.

The baseline and refactored functions are compared on the provided scenarios. This demonstrates equivalence for those fixtures, not a formal proof of equivalence for every possible input.

A human should review whether the extracted responsibility and decision rules are appropriate.
