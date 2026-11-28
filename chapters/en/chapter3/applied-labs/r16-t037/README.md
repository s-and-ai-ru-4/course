# R16-T037: Trainable Parameter Accounting

## Purpose

This example counts total and trainable parameters from a local
named-parameter manifest.

It also supports freezing parameters using name prefixes and reports
freeze prefixes that do not match any parameter.

## Example

Input:

```python
manifest = {
    "encoder": 100,
    "head": 20,
}

freeze_prefixes = ("encoder",)

