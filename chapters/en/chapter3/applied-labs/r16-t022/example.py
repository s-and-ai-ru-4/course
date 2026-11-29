class MeanImputer:
    def __init__(self):
        self.mean = None

    def fit(self, training_data):
        valid_values = [
            value for value in training_data
            if value is not None
        ]

        if not valid_values:
            raise ValueError("No valid training values.")

        self.mean = sum(valid_values) / len(valid_values)
        return self

    def transform(self, data):
        if self.mean is None:
            raise ValueError("Fit before transform.")

        return [
            self.mean if value is None else value
            for value in data
        ]


if __name__ == "__main__":
    training_data = [2, None, 4]
    validation_data = [100, None]

    imputer = MeanImputer()
    imputer.fit(training_data)

    result = imputer.transform(validation_data)

    print("Training data:", training_data)
    print("Learned mean:", imputer.mean)
    print("Validation data:", validation_data)
    print("Result:", result)
