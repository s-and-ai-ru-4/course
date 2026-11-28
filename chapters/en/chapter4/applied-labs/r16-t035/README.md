# R16-T035: Sharing pretrained models

## Purpose

This example demonstrates how to choose an upload method when sharing
pretrained models.

The decision is based on file size and authentication information.

## Worked scenarios

| Scenario | Input | Decision | Reason |
|---|---|---|---|
| Normal | 1 GB, authenticated | UPLOAD_FILE | The file is within the upload_file size limit. |
| Boundary | 5.1 GB, authenticated | GIT_LFS | Files larger than 5 GB require another upload approach, such as Git LFS. |
| Missing information | File size unknown | NEED_INFORMATION | The upload method cannot be selected without the file size. |

## Files

- `example.py` contains the decision function, decision table,
  checker, local adapter, and example execution.
- `test_example.py` contains automated tests.

## Run the example

From the repository root:

```bash
python3 chapters/en/chapter4/applied-labs/r16-t035/example.py
