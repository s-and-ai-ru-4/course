# Mean Imputation: Fit and Transform

## Goal

Learn how to handle missing values without leaking validation data
into the training process.

## Requirements

- Python 3
- Local repository checkout
- No external packages required

## Example

Training data:

    [2, None, 4]

The mean is calculated using only available training values:

    (2 + 4) / 2 = 3

Validation data:

    [100, None]

The stored training mean is used to replace None:

    [100, 3]

The validation data is never used to calculate or update the mean.

## Run the example

    python3 chapters/en/chapter3/applied-labs/r16-t022/example.py

## Run tests

    python3 -m unittest discover -s chapters/en/chapter3/applied-labs/r16-t022 -p "test_*.py" -v

## Boundary cases

- One valid training observation: [5] gives mean 5.
- All-missing training data: [None, None] raises ValueError.
- Transform before fitting raises ValueError.

## Scope and limitations

This is a local educational simulation of mean imputation.
It does not train a machine learning model or connect to an
external service or physical hardware.
