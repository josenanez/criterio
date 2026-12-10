---
name: travel-record
description: "How an executive's trip goes into its record: every flight in the itinerary with its number, its route, and its departure and arrival with date, time and time zone, each one with its citation. Use it when processing the itineraries in 30-viajes/. Travel itinerary, flight record, trip against the calendar. Itinerario, vuelos, viajes del ejecutivo."
---

# The record of a trip

One per itinerary in `30-viajes/`, in `<estado>/viajes/<file name without extension>.json`:

```json
{
  "file": "30-viajes/2026-11-03-itinerario-quito.md",
  "trip": "Quito",
  "flights": [
    {"flight": "AV 9341", "from": "Bogotá", "to": "Quito",
     "depart": "2026-11-03T06:00-05:00", "arrive": "2026-11-03T07:35-05:00",
     "source": "30-viajes/2026-11-03-itinerario-quito.md, line 7"},
    {"flight": "AV 9342", "from": "Quito", "to": "Bogotá",
     "depart": "2026-11-05T18:00-05:00", "arrive": "2026-11-05T19:35-05:00",
     "source": "30-viajes/2026-11-03-itinerario-quito.md, line 8"}
  ]
}
```

## The rules

1. **One flight per leg**, in the itinerary's order, with the number exactly as the document writes it. A hotel or a transfer is not a flight: it does not go in.
2. **`depart` and `arrive` carry date, time and time zone**, `YYYY-MM-DDTHH:MM±HH:MM`: the local time of the departure city and of the arrival city, with the offset the itinerary states. If the itinerary does not say the zone of a time, the flight stays without that time and the run says so: the engine does not match a flight with half a time.
3. **`from` and `to` are the cities** as the itinerary names them, not the airport codes if it brings the name. The engine takes the departure city of the first flight as the executive's city, and if the last flight returns to it, the time between the two is the trip.
4. **Every flight with its citation**, `<file>, line N`, to the itinerary line that brings it.
5. **The match is done by the engine**: which meeting falls during a flight, which in-person meeting in the executive's city falls while they are traveling and which flight is not in the calendar. A flight is in the calendar when an event carries its number in the title. You do not mark overlaps or move meetings.
