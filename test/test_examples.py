import json
from pathlib import Path

from progressive_overload import progressive_overload


def load_examples():
    examples = []

    for path in (Path(__file__).parent / "examples").glob("*.json"):
        with path.open() as file:
            examples.append(json.load(file))

    return examples


def calculate_volume(example_sets):
    return sum(set["reps"] * set["weight"] for set in example_sets)


def test_examples():
    for example in load_examples():
        progression = example["progression"]
        weight_increment = example["weight-increment"]
        maximum_reps = example["maximum-reps"]

        minimum_volume = calculate_volume(progression[0])
        minimum_weight = min(example_set["weight"] for example_set in progression[0])

        for example_sets in progression[1:]:
            calculated_sets = progressive_overload(
                minimum_weight,
                minimum_volume,
                maximum_reps,
                weight_increment,
                len(example_sets),
            )

            calculated_sets_in_example_format = [
                {"reps": calculated_set[0], "weight": calculated_set[1]}
                for calculated_set in calculated_sets
            ]

            assert calculated_sets_in_example_format == example_sets

            minimum_volume = calculate_volume(example_sets)
