# Progressive overload

Python library for calculating progressive overload.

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
