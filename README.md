# Progressive overload

Python library for calculating progressive overload.

## Prerequisites

This project using [Mise][mise] to manage tool versions and tasks. On macOS
with Homebrew, it can be installed with:

```shell
$ brew install mise
```

[mise]: https://mise.jdx.dev/

## Running the tests

```shell
$ mise run test
```

## Usage

```py
from progressive_overload import progressive_overload

suggested_sets = progressive_overload(
    minimum_weight,
    minimum_volume,
    maximum_reps,
    weight_increment,
    len(example_sets),
)
```
