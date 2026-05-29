from __future__ import annotations

from dataclasses import dataclass
from statistics import mean


@dataclass(frozen=True)
class MarketEvent:
    date: str
    event_type: str
    region: str
    market_move_pct: float


RAW_EVENTS = [
    {"date": "2026-05-20", "event_type": "inflation", "region": "US", "market_move_pct": -0.8},
    {"date": "2026-05-21", "event_type": "central_bank", "region": "Japan", "market_move_pct": 0.4},
    {"date": "2026-05-22", "event_type": "employment", "region": "US", "market_move_pct": 0.6},
    {"date": "2026-05-23", "event_type": "inflation", "region": "Japan", "market_move_pct": -0.3},
    {"date": "2026-05-24", "event_type": "energy", "region": "Global", "market_move_pct": -1.1},
    {"date": "2026-05-25", "event_type": "central_bank", "region": "New Zealand", "market_move_pct": 0.7},
]


def parse_events(rows: list[dict]) -> list[MarketEvent]:
    events: list[MarketEvent] = []

    for row in rows:
        required = {"date", "event_type", "region", "market_move_pct"}
        missing = required - row.keys()
        if missing:
            raise ValueError(f"Missing fields {missing} in row: {row}")

        events.append(
            MarketEvent(
                date=str(row["date"]),
                event_type=str(row["event_type"]).strip().lower(),
                region=str(row["region"]).strip(),
                market_move_pct=float(row["market_move_pct"]),
            )
        )

    return events


def average_abs_move_by_type(events: list[MarketEvent]) -> dict[str, float]:
    grouped: dict[str, list[float]] = {}
    for event in events:
        grouped.setdefault(event.event_type, []).append(abs(event.market_move_pct))

    return {
        event_type: round(mean(moves), 3)
        for event_type, moves in sorted(grouped.items())
    }


def largest_event(events: list[MarketEvent]) -> MarketEvent:
    if not events:
        raise ValueError("Cannot rank an empty event list.")
    return max(events, key=lambda event: abs(event.market_move_pct))


def main() -> None:
    events = parse_events(RAW_EVENTS)
    averages = average_abs_move_by_type(events)
    largest = largest_event(events)

    print("Average absolute market move by event type:")
    for event_type, avg_move in averages.items():
        print(f"- {event_type}: {avg_move}%")

    print("\nLargest single event:")
    print(
        f"- {largest.date} | {largest.event_type} | {largest.region} | "
        f"{largest.market_move_pct}%"
    )


if __name__ == "__main__":
    main()
