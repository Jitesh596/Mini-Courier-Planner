"""Core data models for the Mini-Courier Planner."""

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class Parcel:
    """A parcel waiting to be assigned to a delivery trip.

    Attributes:
        parcel_id: Unique parcel identifier.
        recipient: Person receiving the parcel.
        destination: Destination node ID in the delivery graph.
        weight_kg: Parcel weight in kilograms.
        priority: Integer from 1 (low) to 5 (urgent).
        deadline_hours: Simulated hours remaining until the delivery deadline.
        reward_points: Planning value used by the knapsack objective.
    """

    parcel_id: str
    recipient: str
    destination: str
    weight_kg: float
    priority: int
    deadline_hours: int
    reward_points: int

    def __post_init__(self) -> None:
        if not self.parcel_id.strip():
            raise ValueError("parcel_id cannot be empty")
        if not self.recipient.strip():
            raise ValueError(f"recipient cannot be empty for {self.parcel_id}")
        if not self.destination.strip():
            raise ValueError(f"destination cannot be empty for {self.parcel_id}")
        if not math.isfinite(self.weight_kg) or self.weight_kg <= 0:
            raise ValueError(f"weight_kg must be finite and positive for {self.parcel_id}")
        if self.priority not in range(1, 6):
            raise ValueError(f"priority must be between 1 and 5 for {self.parcel_id}")
        if self.deadline_hours < 0:
            raise ValueError(f"deadline_hours cannot be negative for {self.parcel_id}")
        if self.reward_points < 0:
            raise ValueError(f"reward_points cannot be negative for {self.parcel_id}")

    @property
    def weight_grams(self) -> int:
        """Return weight rounded to the nearest gram for integer DP states."""
        return int(math.ceil(self.weight_kg * 1000 - 1e-9))

    def to_dict(self) -> dict[str, object]:
        return {
            "parcel_id": self.parcel_id,
            "recipient": self.recipient,
            "destination": self.destination,
            "weight_kg": self.weight_kg,
            "priority": self.priority,
            "deadline_hours": self.deadline_hours,
            "reward_points": self.reward_points,
        }
