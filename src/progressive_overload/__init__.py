import itertools
import operator
import math


def apply_remainder(values, order, remainder, step, operator):
    indexes = itertools.cycle(order)

    i = next(indexes)
    while remainder > step:
        values[i] = operator(values[i], step)
        remainder -= step
        i = next(indexes)
    values[i] = operator(values[i], remainder)
    return values


def add_remainder(numbers, remainder, step):
    """
    Adds `remainder` to a list of values cyclically forwards incrementing by
    `increment` and then adds the rest.
    """

    return apply_remainder(numbers, range(len(numbers)), remainder, step, operator.add)


def subtract_remainder(numbers, remainder, step):
    """
    Subtracts `remainder` from a list of values cyclically backwards
    decrementing by `increment` and then subtracts the rest.
    """

    return apply_remainder(
        numbers, range(len(numbers) - 1, -1, -1), remainder, step, operator.sub
    )


def divide_evenly(value, count, step):
    """
    Divide a by b evenly returning a list of all the numbers. It works by
    distributing the remainder evenly across all elements in the list
    incrementing by `step`.
    """

    starting_value = math.floor(value / float(count))
    values = [starting_value] * count

    remainder = value - sum(values)
    return add_remainder(values, remainder, step)


def calculate_suggested_set(
    minimum_weight, minimum_volume, max_no_reps, weight_increment
):
    """
    Calculate the best weight x reps for a given minimum volume, the minimum
    weight across all sets, the maximum number of sets, and the weight
    increment.
    """

    weight = minimum_weight
    reps = math.ceil(minimum_volume / weight)

    while reps > max_no_reps:
        weight += weight_increment
        reps = math.ceil(minimum_volume / weight)

    return reps, weight


def calculate_suggested_sets(
    minimum_weight, minimum_volumes, max_reps, weight_increment
):
    """
    Calculates the new sets given the current weight, the minumum volumes of
    each set, the maximum number of reps and the weight increment.
    """

    suggested_sets = []

    for i, minimum_volume in enumerate(minimum_volumes):
        weight, reps = calculate_suggested_set(
            minimum_weight, minimum_volume, max_reps, weight_increment
        )

        suggested_sets.append((weight, reps))

        remainder = reps * weight - minimum_volume

        if minimum_volumes[i + 1 :]:
            minimum_volumes[i + 1 :] = subtract_remainder(
                minimum_volumes[i + 1 :], remainder, weight_increment
            )

    return suggested_sets


def progressive_overload(
    minimum_weight, minimum_volume, maximum_reps, weight_increment, sets, increments=1
):
    target_volume = minimum_volume + (weight_increment * increments)
    minimum_volumes = divide_evenly(target_volume, sets, weight_increment)
    return calculate_suggested_sets(
        minimum_weight, minimum_volumes, maximum_reps, weight_increment
    )
