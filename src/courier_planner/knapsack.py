"""0/1 Knapsack Dynamic Programming for one-trip parcel selection."""

from dataclasses import dataclass
import math
from collections.abc import Sequence

from .models import Parcel


@dataclass(frozen=True)
class KnapsackResult:
    selected_parcels: tuple[Parcel, ...]
    total_weight_kg: float
    total_reward_points: int
    capacity_kg: float

    @property
    def unused_capacity_kg(self) -> float:
        return max(0.0, self.capacity_kg - self.total_weight_kg)


def solve_knapsack(parcels: Sequence[Parcel], capacity_kg: float) -> KnapsackResult:
    """Choose the parcel subset with maximum reward under the weight limit.

    This is the classic 0/1 Knapsack problem: each parcel is either selected
    once or not selected. Parcel weights are rounded up to whole grams and the
    capacity is rounded down to whole grams, preventing a selected load from
    exceeding the requested limit because of fractional-gram rounding. On equal-value choices, the algorithm
    consistently prefers not to add the current parcel.

    Time and space complexity: O(n * W), where W is capacity in grams.
    """
    if capacity_kg < 0:
        raise ValueError("capacity_kg cannot be negative")

    items = list(parcels)
    capacity_grams = int(math.floor(capacity_kg * 1000 + 1e-9))
    count = len(items)

    # dp[i][c] is the best reward using the first i parcels and c grams.
    dp = [[0] * (capacity_grams + 1) for _ in range(count + 1)]

    for i, parcel in enumerate(items, start=1):
        weight = parcel.weight_grams
        value = parcel.reward_points
        previous_row = dp[i - 1]
        current_row = dp[i]
        for current_capacity in range(capacity_grams + 1):
            best_without = previous_row[current_capacity]
            best_with = -1
            if weight <= current_capacity:
                best_with = previous_row[current_capacity - weight] + value
            current_row[current_capacity] = max(best_without, best_with)

    # Reconstruct which parcels produced the optimal DP value.
    chosen: list[Parcel] = []
    remaining_capacity = capacity_grams
    for i in range(count, 0, -1):
        if dp[i][remaining_capacity] != dp[i - 1][remaining_capacity]:
            parcel = items[i - 1]
            chosen.append(parcel)
            remaining_capacity -= parcel.weight_grams

    chosen.reverse()
    total_weight = sum(parcel.weight_kg for parcel in chosen)
    total_reward = sum(parcel.reward_points for parcel in chosen)

    return KnapsackResult(
        selected_parcels=tuple(chosen),
        total_weight_kg=round(total_weight, 3),
        total_reward_points=total_reward,
        capacity_kg=round(capacity_kg, 3),
    )
