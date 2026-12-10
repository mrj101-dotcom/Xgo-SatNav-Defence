#!/usr/bin/env python3
"""
Garland SatNav Defence — Route Planner Starter
Original starter template by Joel Garland / Garland AI.

NON-WEAPON, NON-COMBAT route-planning demo for defence logistics
and training. Demo data only. No live GPS, no real tracking, no
weapons, no targeting, no surveillance. Human review required.

The --simulate mode is SIMULATED tracking only: it animates a dot
moving along the made-up sample route. It reads no GPS, tracks no
real person, vehicle, or unit, and shows no real location.

Usage:
  python3 satnav.py                  # demo on sample_waypoints.json
  python3 satnav.py --file route.json
  python3 satnav.py --speed 80 --fuel-limit 120
  python3 satnav.py --simulate       # simulated tracking demo
  python3 satnav.py --simulate --interval 1 --time-scale 120

Standard library only. No network access. No API key needed.
"""
import argparse
import json
import math
import os
import sys
import time

EARTH_RADIUS_KM = 6371.0


def haversine_km(lat1, lon1, lat2, lon2):
    """Great-circle distance between two lat/lon points, in km."""
    p1 = math.radians(lat1)
    p2 = math.radians(lat2)
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dlon / 2) ** 2
    return 2 * EARTH_RADIUS_KM * math.asin(math.sqrt(a))


def load_waypoints(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    waypoints = data.get("waypoints", [])
    if len(waypoints) < 2:
        print("Need at least 2 waypoints to plan a route.")
        sys.exit(1)
    return waypoints


def plan_route(waypoints, speed_kmh, fuel_limit_litres, fuel_per_100km,
               max_leg_km, max_route_km, max_route_hours):
    legs = []
    total_km = 0.0
    for a, b in zip(waypoints, waypoints[1:]):
        dist = haversine_km(a["lat"], a["lon"], b["lat"], b["lon"])
        legs.append((a, b, dist))
        total_km += dist
    total_hours = total_km / speed_kmh if speed_kmh > 0 else 0
    fuel_needed = total_km * fuel_per_100km / 100.0

    print("Garland SatNav Defence — Route Planner (DEMO)")
    print("=" * 55)
    for i, (a, b, dist) in enumerate(legs, start=1):
        eta_h = dist / speed_kmh if speed_kmh > 0 else 0
        flag = "  <-- LEG TOO LONG" if dist > max_leg_km else ""
        print(f"Leg {i}: {a['name']} -> {b['name']}")
        print(f"       {dist:.1f} km, about {eta_h:.1f} h at {speed_kmh} km/h{flag}")
    print("-" * 55)
    print(f"Total distance: {total_km:.1f} km")
    print(f"Total time:     {total_hours:.1f} h at {speed_kmh} km/h")
    print(f"Fuel needed:    {fuel_needed:.1f} L (limit {fuel_limit_litres} L)")

    alerts = []
    if total_km > max_route_km:
        alerts.append(f"Route exceeds distance limit ({total_km:.1f} km > {max_route_km} km).")
    if total_hours > max_route_hours:
        alerts.append(f"Route exceeds time limit ({total_hours:.1f} h > {max_route_hours} h).")
    if fuel_needed > fuel_limit_litres:
        alerts.append(f"Fuel needed exceeds limit ({fuel_needed:.1f} L > {fuel_limit_litres} L).")
    for i, (_, _, dist) in enumerate(legs, start=1):
        if dist > max_leg_km:
            alerts.append(f"Leg {i} is over the max leg distance ({dist:.1f} km > {max_leg_km} km).")

    if alerts:
        print("\nALERTS:")
        for alert in alerts:
            print(f"  ! {alert}")
    else:
        print("\nNo alerts — route is within all demo limits.")
    print("\nDemo data only. Not for operational navigation. Human review required.")
    return {"total_km": round(total_km, 1), "total_hours": round(total_hours, 1),
            "fuel_needed_l": round(fuel_needed, 1), "alerts": alerts}


def simulate_route(waypoints, speed_kmh, interval=2.0, time_scale=60.0,
                   steps_per_leg=5):
    """SIMULATED tracking demo only.

    Animates a dot moving along the made-up sample waypoints. No GPS
    is read, no real person/vehicle/unit is tracked, and no real
    location is shown. Positions are interpolated between the sample
    waypoints. The simulated clock runs time_scale times faster than
    real time, so a whole sample route finishes in under a minute.
    """
    legs = []
    total_km = 0.0
    for a, b in zip(waypoints, waypoints[1:]):
        dist = haversine_km(a["lat"], a["lon"], b["lat"], b["lon"])
        legs.append((a, b, dist))
        total_km += dist

    print("SIMULATED live tracking — demo only")
    print("No real GPS, no real people, no real locations.")
    print(f"Route: {waypoints[0]['name']} -> {waypoints[-1]['name']}")
    print(f"Total: {total_km:.1f} km at {speed_kmh} km/h "
          f"(simulated clock {time_scale:g}x real time)")
    print("=" * 55)

    travelled = 0.0
    sim_minutes = 0.0
    for leg_no, (a, b, dist) in enumerate(legs, start=1):
        for step in range(steps_per_leg + 1):
            # Skip the start of every leg after the first: it was
            # already printed as the end of the previous leg.
            if leg_no > 1 and step == 0:
                continue
            frac = step / steps_per_leg
            lat = a["lat"] + (b["lat"] - a["lat"]) * frac
            lon = a["lon"] + (b["lon"] - a["lon"]) * frac
            done = travelled + dist * frac
            remaining = max(total_km - done, 0.0)
            progress = done / total_km * 100 if total_km else 100
            eta_h = remaining / speed_kmh if speed_kmh > 0 else 0
            sim_minutes = done / speed_kmh * 60 if speed_kmh > 0 else 0
            print(f"[SIM T+{sim_minutes:5.1f} min] Leg {leg_no} "
                  f"{a['name']} -> {b['name']}: "
                  f"lat {lat:.4f}, lon {lon:.4f} | "
                  f"{done:.1f}/{total_km:.1f} km ({progress:.0f}%) | "
                  f"{remaining:.1f} km left, ETA {eta_h:.1f} h")
            if step < steps_per_leg:
                time.sleep(interval)
        travelled += dist
    print("=" * 55)
    print("SIMULATION COMPLETE — simulated dot arrived at "
          f"{waypoints[-1]['name']}.")
    print("Simulated tracking only. Not for operational navigation.")


def load_config(path):
    if path and os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return {}


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    parser = argparse.ArgumentParser(description="Garland SatNav Defence — Route Planner (demo)")
    parser.add_argument("--file", default=os.path.join(here, "sample_waypoints.json"),
                        help="Waypoints JSON file (default: sample_waypoints.json)")
    parser.add_argument("--config", default=os.path.join(here, "config.example.json"),
                        help="Config JSON file (default: config.example.json)")
    parser.add_argument("--speed", type=float, default=None, help="Speed in km/h")
    parser.add_argument("--fuel-limit", type=float, default=None, help="Fuel limit in litres")
    parser.add_argument("--simulate", action="store_true",
                        help="SIMULATED tracking demo only: animate a dot along "
                             "the sample route. No real GPS or tracking.")
    parser.add_argument("--interval", type=float, default=2.0,
                        help="Seconds between simulated position updates (default: 2)")
    parser.add_argument("--time-scale", type=float, default=60.0,
                        help="How many times faster the simulated clock runs (default: 60)")
    args = parser.parse_args()

    config = load_config(args.config)
    speed = args.speed if args.speed is not None else config.get("speed_kmh", 60)
    fuel_limit = args.fuel_limit if args.fuel_limit is not None else config.get("fuel_limit_litres", 100)
    waypoints = load_waypoints(args.file)
    if args.simulate:
        simulate_route(waypoints, speed_kmh=speed,
                       interval=args.interval, time_scale=args.time_scale)
        return
    plan_route(
        waypoints,
        speed_kmh=speed,
        fuel_limit_litres=fuel_limit,
        fuel_per_100km=config.get("fuel_consumption_l_per_100km", 12),
        max_leg_km=config.get("max_leg_km", 50),
        max_route_km=config.get("max_route_km", 300),
        max_route_hours=config.get("max_route_hours", 8),
    )


if __name__ == "__main__":
    main()
