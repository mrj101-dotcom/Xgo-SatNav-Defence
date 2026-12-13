#!/usr/bin/env python3
"""
Xgo SatNav Defence — Route Planner Starter
Original starter template by Joel Garland / Xgo AI.

NON-WEAPON, NON-COMBAT route-planning starter for defence logistics
and training. Sample data only. No GPS, no real tracking, no
weapons, no targeting, no surveillance. Human review required.

The --simulate mode is SIMULATED tracking only: it animates a dot
moving along the made-up sample route. It reads no GPS, tracks no
real person, vehicle, or unit, and shows no real location.

Usage:
  python3 satnav.py                  # plan on sample_waypoints.json
  python3 satnav.py --file route.json
  python3 satnav.py --speed 80 --fuel-limit 120
  python3 satnav.py --simulate       # route simulation
  python3 satnav.py --simulate --interval 0.5 --time-scale 120

Standard library only. No network access. No API key needed.
"""
import argparse
import json
import math
import os
import sys
import time
from pathlib import Path

VERSION = "1.3.2"

EARTH_RADIUS_KM = 6371.0


def haversine_km(lat1, lon1, lat2, lon2):
    """Great-circle distance between two lat/lon points, in km."""
    p1 = math.radians(lat1)
    p2 = math.radians(lat2)
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dlon / 2) ** 2
    return 2 * EARTH_RADIUS_KM * math.asin(math.sqrt(a))


def _as_float(value, field, name):
    try:
        return float(value)
    except (TypeError, ValueError):
        raise ValueError(f"waypoint '{name}' has a bad {field}: {value!r} — it must be a number")


def load_waypoints(path):
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        raise ValueError(f"waypoints file not found: {path} — try: python3 satnav.py")
    except json.JSONDecodeError as exc:
        raise ValueError(f"waypoints file is not valid JSON: {exc}")
    except OSError as exc:
        raise ValueError(f"could not read waypoints file {path}: {exc}")
    if not isinstance(data, dict) or not isinstance(data.get("waypoints"), list):
        raise ValueError("waypoints file must be a JSON object with a 'waypoints' list")
    waypoints = data["waypoints"]
    if len(waypoints) < 2:
        raise ValueError("need at least 2 waypoints to plan a route")
    for w in waypoints:
        if not isinstance(w, dict):
            raise ValueError(f"each waypoint must be a JSON object, got: {w!r}")
        name = w.get("name", "?")
        for field in ("name", "lat", "lon"):
            if field not in w:
                raise ValueError(f"waypoint '{name}' is missing '{field}'")
        w["lat"] = _as_float(w["lat"], "lat", name)
        w["lon"] = _as_float(w["lon"], "lon", name)
        if not (-90 <= w["lat"] <= 90 and -180 <= w["lon"] <= 180):
            raise ValueError(f"waypoint '{name}' is out of range: lat {w['lat']}, lon {w['lon']}")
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

    print("Xgo SatNav Defence — Route Planner")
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
        print("\nNo alerts — route is within all limits.")
    print("\nHuman review required before acting on any plan.")
    return {"total_km": round(total_km, 1), "total_hours": round(total_hours, 1),
            "fuel_needed_l": round(fuel_needed, 1), "alerts": alerts}


def simulate_route(waypoints, speed_kmh, interval=0.5, time_scale=60.0,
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

    print("Route simulation")
    print("Sample waypoints — simulation only.")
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
    print("Simulation complete — arrived at "
          f"{waypoints[-1]['name']}.")
    print("Simulation only.")


def write_html_report(path, waypoints, result, speed, fuel_limit):
    """Write a realistic tabbed HTML route report with an SVG route map."""
    lats = [w["lat"] for w in waypoints]; lons = [w["lon"] for w in waypoints]
    lo_lat, hi_lat, lo_lon, hi_lon = min(lats), max(lats), min(lons), max(lons)
    def xy(w):
        x = 40 + (w["lon"] - lo_lon) / (hi_lon - lo_lon or 1) * 520
        y = 40 + (hi_lat - w["lat"]) / (hi_lat - lo_lat or 1) * 260
        return round(x, 1), round(y, 1)
    pts = " ".join(f"{xy(w)[0]},{xy(w)[1]}" for w in waypoints)
    dots = "".join(f'<circle cx="{xy(w)[0]}" cy="{xy(w)[1]}" r="7" fill="#C9A227" stroke="#0F2A44" stroke-width="2"/><text x="{xy(w)[0]+10}" y="{xy(w)[1]+5}" font-size="13" fill="#1B2A3A">{w["name"]}</text>' for w in waypoints)
    legs = "".join(f"<tr><td>Leg {i}</td><td>{a['name']} → {b['name']}</td><td>{haversine_km(a['lat'], a['lon'], b['lat'], b['lon']):.1f} km</td></tr>" for i, (a, b) in enumerate(zip(waypoints, waypoints[1:]), start=1))
    alerts = "".join(f"<li>{a}</li>" for a in result.get("alerts", [])) or "<li>No alerts — route is within all limits.</li>"
    html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>SatNav Defence — Route Report</title>
<style>body{{font-family:Arial,sans-serif;background:#F4F6F8;color:#1B2A3A;font-size:18px;margin:0}}header{{background:#0F2A44;color:#fff;padding:20px 24px}}h1{{margin:0;font-size:26px}}h1 span{{background:#C9A227;color:#1B2A3A;font-size:14px;padding:3px 10px;border-radius:20px}}nav{{display:flex;gap:8px;background:#fff;border-bottom:2px solid #0E7C7B;padding:10px 24px;flex-wrap:wrap}}nav button{{font-size:17px;padding:10px 16px;border:1px solid #D8E0E8;background:#fff;border-radius:8px;cursor:pointer}}nav button.active{{background:#0E7C7B;color:#fff}}main{{max-width:960px;margin:0 auto;padding:24px}}.card{{background:#fff;border:1px solid #D8E0E8;border-radius:12px;padding:20px;margin-bottom:16px}}.screen{{display:none}}.screen.active{{display:block}}table{{width:100%;border-collapse:collapse;font-size:17px}}th,td{{text-align:left;padding:10px;border-bottom:1px solid #D8E0E8}}th{{background:#0F2A44;color:#fff}}svg{{width:100%;height:auto;background:#EEF3F6;border-radius:10px}}</style></head><body>
<header><h1>SatNav Defence — Route Report <span>v1.3.2</span></h1><p>{waypoints[0]['name']} → {waypoints[-1]['name']} · {result['total_km']} km · {result['total_hours']} h at {speed} km/h · Fuel {result['fuel_needed_l']} L (limit {fuel_limit} L)</p></header>
<nav><button data-s="map" class="active">Route map</button><button data-s="legs">Legs</button><button data-s="settings">Settings</button><button data-s="help">Help &amp; Privacy</button></nav><main>
<section class="screen active" id="map"><div class="card"><h2>Route map</h2><svg viewBox="0 0 600 340"><polyline points="{pts}" fill="none" stroke="#0E7C7B" stroke-width="4"/>{dots}</svg><h3>Alerts</h3><ul>{alerts}</ul></div></section>
<section class="screen" id="legs"><div class="card"><h2>Legs</h2><table><tr><th>Leg</th><th>From → To</th><th>Distance</th></tr>{legs}</table></div></section>
<section class="screen" id="settings"><div class="card"><h2>Settings</h2><p>Speed: {speed} km/h · Fuel limit: {fuel_limit} L · Change them with <code>--speed</code> / <code>--fuel-limit</code> or in <code>config.example.json</code> (speed, fuel limit, consumption, max leg / route / time).</p></div></section>
<section class="screen" id="help"><div class="card"><h2>Help &amp; Privacy</h2><p>Run <code>python3 satnav.py</code> for the text plan, <code>--simulate</code> for the animated simulation, or <code>--report route.html</code> for this report. See SAFETY.md and PRIVACY.md — this tool works offline, reads no GPS, sends nothing anywhere, and has no account or tracking.</p></div></section></main>
<script>document.querySelectorAll('nav button').forEach(b=>b.addEventListener('click',()=>{{document.querySelectorAll('.screen').forEach(s=>s.classList.remove('active'));document.getElementById(b.dataset.s).classList.add('active');document.querySelectorAll('nav button').forEach(x=>x.classList.toggle('active',x===b));}}));</script></body></html>"""
    Path(path).write_text(html, encoding="utf-8")
    print(f"HTML report written to: {path}")


def load_config(path):
    if path and os.path.exists(path):
        try:
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
            if not isinstance(data, dict):
                raise ValueError("config must be a JSON object")
            return data
        except (OSError, ValueError) as exc:
            print(f"Warning: could not read config {path} ({exc}); using defaults.",
                  file=sys.stderr)
    elif path:
        print(f"Warning: config file not found: {path}; using defaults.", file=sys.stderr)
    return {}


def _positive(value, name, default):
    """Return value if it is a positive number, else the default with a warning."""
    try:
        value = float(value)
        if value > 0:
            return value
    except (TypeError, ValueError):
        pass
    print(f"Warning: bad {name} ({value!r}); using {default}.", file=sys.stderr)
    return default


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    parser = argparse.ArgumentParser(description="Xgo SatNav Defence — Route Planner")
    parser.add_argument("--version", action="version", version="%(prog)s " + VERSION)
    parser.add_argument("--file", default=os.path.join(here, "sample_waypoints.json"),
                        help="Waypoints JSON file (default: sample_waypoints.json)")
    parser.add_argument("--config", default=os.path.join(here, "config.example.json"),
                        help="Config JSON file (default: config.example.json)")
    parser.add_argument("--speed", type=float, default=None, help="Speed in km/h")
    parser.add_argument("--fuel-limit", type=float, default=None, help="Fuel limit in litres")
    parser.add_argument("--simulate", action="store_true",
                        help="Route simulation only: animate a dot along "
                             "the sample route. No GPS is read.")
    parser.add_argument("--interval", type=float, default=0.5,
                        help="Seconds between simulated position updates (default: 0.5)")
    parser.add_argument("--report", default=None, metavar="FILE",
                        help="Also write a tabbed HTML route report to FILE")
    parser.add_argument("--time-scale", type=float, default=60.0,
                        help="How many times faster the simulated clock runs (default: 60)")
    args = parser.parse_args()

    if args.speed is not None and args.speed <= 0:
        parser.error("--speed must be more than 0, e.g. --speed 80")
    if args.fuel_limit is not None and args.fuel_limit < 0:
        parser.error("--fuel-limit cannot be negative")
    if args.interval <= 0:
        parser.error("--interval must be more than 0 seconds")
    if args.time_scale <= 0:
        parser.error("--time-scale must be more than 0")

    config = load_config(args.config)
    speed = _positive(args.speed if args.speed is not None else config.get("speed_kmh", 60),
                      "speed", 60)
    fuel_limit = args.fuel_limit if args.fuel_limit is not None else config.get("fuel_limit_litres", 100)
    try:
        fuel_limit = float(fuel_limit)
        if fuel_limit < 0:
            raise ValueError
    except (TypeError, ValueError):
        print(f"Warning: bad fuel limit ({fuel_limit!r}); using 100 L.", file=sys.stderr)
        fuel_limit = 100.0
    try:
        waypoints = load_waypoints(args.file)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    if args.simulate:
        simulate_route(waypoints, speed_kmh=speed,
                       interval=args.interval, time_scale=args.time_scale)
        return 0
    result = plan_route(
        waypoints,
        speed_kmh=speed,
        fuel_limit_litres=fuel_limit,
        fuel_per_100km=_positive(config.get("fuel_consumption_l_per_100km", 12),
                                 "fuel consumption", 12),
        max_leg_km=_positive(config.get("max_leg_km", 50), "max leg distance", 50),
        max_route_km=_positive(config.get("max_route_km", 300), "max route distance", 300),
        max_route_hours=_positive(config.get("max_route_hours", 8), "max route time", 8),
    )
    if args.report:
        write_html_report(args.report, waypoints, result, speed, fuel_limit)
    return 0


if __name__ == "__main__":
    sys.exit(main())
