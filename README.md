# Garland SatNav Defence — Route Planner Starter

**Price: US$79 one-off — By Joel Garland — Garland AI**

A simple, non-weapon, non-combat navigation / route-planning demo for
defence logistics and training. Demo data only.

## What it does

- Loads waypoints from a JSON file (8 made-up sample waypoints included)
- Calculates leg distances with the haversine formula
- Calculates ETAs at a given speed, total route distance and time
- Estimates fuel needed
- Flags legs that are too far apart, and routes that exceed your
  distance, time, or fuel limits
- **Simulated live tracking demo** (`--simulate`): animates a dot
  moving along the sample route, printing its position, ETA and
  progress every few seconds. **Simulated only — no real GPS, no
  real people, no real locations.** See SAFETY.md.

## What it does NOT do

- **No weapons, no targeting, no surveillance, no tracking people.**
- **No live GPS, no live location tracking, no real-time navigation.**
- Not for operational navigation. Not a replacement for certified GPS,
  maps, or official navigation systems.
- No network access, no API key, no classified or real defence data.
- No autonomous decisions — human review is required before any
  route is used.

## Setup — 5 steps

1. Install Python 3 (3.8 or newer). No extra packages needed.
2. Unzip this kit into a folder.
3. Open a terminal in that folder.
4. Run the demo: `python3 satnav.py`
5. Edit `sample_waypoints.json` or point it at your own file:
   `python3 satnav.py --file my_route.json`

## Options

- `--speed 80` — plan at 80 km/h instead of the config default (60)
- `--fuel-limit 120` — set a 120-litre fuel limit
- `--config config.example.json` — use a different config file

## Simulated live tracking

Run the simulated tracking demo:

```
python3 satnav.py --simulate
```

It prints the simulated dot's position (lat/lon), distance travelled,
progress, distance remaining and ETA every 2 seconds, using only the
made-up sample waypoints. The simulated clock runs 60x real time, so
the whole sample route finishes in under a minute.

Options:

- `--interval 1` — update every 1 second instead of 2
- `--time-scale 120` — run the simulated clock 120x real time

**This is simulated tracking only.** It reads no GPS, tracks no real
person, vehicle or unit, and shows no real location. It is a demo of
what a tracking display could look like, for training purposes only.

Edit `config.example.json` to change the defaults: speed, fuel limit,
fuel consumption, max leg distance, max route distance and time.

## Limits

Demo / educational only. Coordinates in the sample file are made-up
and are not real military locations, bases, or routes. Distances are
straight-line (great-circle) distances, not road distances. Always
check a route against real maps and official sources, and get proper
authorisation before any real defence work.

## Files

- `satnav.py` — the route planner (standard library only)
- `sample_waypoints.json` — 8 made-up sample waypoints
- `README.md` — this file
- `SAFETY.md` — safety statement
- `config.example.json` — example settings, no real keys
