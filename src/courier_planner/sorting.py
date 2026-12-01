"""Stable Merge Sort for parcel prioritization."""

from collections.abc import Sequence

from .models import Parcel


def _priority_key(parcel: Parcel) -> tuple[int, int, int]:
    """Higher priority first, then nearer deadline, then higher reward."""
    return (-parcel.priority, parcel.deadline_hours, -parcel.reward_points)


def merge_sort_parcels(parcels: Sequence[Parcel]) -> list[Parcel]:
    """Sort parcels using a stable, recursive Merge Sort.

    The input is not modified. Equal-key parcels keep their original order.
    Time complexity: O(n log n). Auxiliary space: O(n).
    """
    items = list(parcels)
    if len(items) <= 1:
        return items

    middle = len(items) // 2
    left = merge_sort_parcels(items[:middle])
    right = merge_sort_parcels(items[middle:])

    merged: list[Parcel] = []
    left_index = right_index = 0

    while left_index < len(left) and right_index < len(right):
        # <= keeps Merge Sort stable when both keys are identical.
        if _priority_key(left[left_index]) <= _priority_key(right[right_index]):
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged
