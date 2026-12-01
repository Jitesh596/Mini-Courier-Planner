"""Loading and saving project datasets and planning results."""

import csv
import json
from pathlib import Path
from typing import Any

from .graph import Graph, build_graph
from .models import Parcel


def load_parcels_csv(path: str | Path) -> list[Parcel]:
    parcels: list[Parcel] = []
    with Path(path).open("r", encoding="utf-8", newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        required = {
            "parcel_id", "recipient", "destination", "weight_kg",
            "priority", "deadline_hours", "reward_points",
        }
        if not reader.fieldnames or not required.issubset(reader.fieldnames):
            missing = sorted(required - set(reader.fieldnames or []))
            raise ValueError(f"Parcel CSV is missing required column(s): {', '.join(missing)}")
        for row_number, row in enumerate(reader, start=2):
            try:
                parcels.append(
                    Parcel(
                        parcel_id=row["parcel_id"].strip(),
                        recipient=row["recipient"].strip(),
                        destination=row["destination"].strip(),
                        weight_kg=float(row["weight_kg"]),
                        priority=int(row["priority"]),
                        deadline_hours=int(row["deadline_hours"]),
                        reward_points=int(row["reward_points"]),
                    )
                )
            except (TypeError, ValueError) as exc:
                raise ValueError(f"Invalid parcel data on CSV row {row_number}: {exc}") from exc
    return parcels


def load_graph_json(path: str | Path) -> tuple[Graph, str]:
    with Path(path).open("r", encoding="utf-8") as json_file:
        raw: dict[str, Any] = json.load(json_file)
    graph = build_graph(raw.get("nodes", []), raw.get("edges", []))
    depot = str(raw.get("depot", "")).strip()
    if not depot:
        raise ValueError("Graph JSON must define a non-empty 'depot'")
    if depot not in graph:
        raise ValueError(f"Depot '{depot}' is not listed in graph nodes")
    return graph, depot


def save_json(path: str | Path, payload: dict[str, Any]) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8") as output_file:
        json.dump(payload, output_file, indent=2, ensure_ascii=False)
