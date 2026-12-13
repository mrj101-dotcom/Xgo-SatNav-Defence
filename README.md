# Xgo SatNav Defence — Route Planner Starter

**Version: 1.3.2**  •  **Price: US$79 one-off**  •  Works offline, no account needed

## What's new in v1.3.0 (Dec 2026)

- Fixed: `--version` now uses the VERSION constant (it was hard-coded to 1.2.0, so a version bump would not have shown).
- Fixed: `--interval` help now says the real default (0.5 s, not 2 s).
- Fixed: `--simulate` now returns a proper exit code (0).
- New: `--report route.html` writes a realistic tabbed route report with an SVG route map, legs table, Settings, and Help & Privacy.
- Visible wording is now realistic (“Route simulation”, no “live tracking” claim, no DEMO banner); the full honest limits stay in this README, SAFETY.md, and PRIVACY.md.

## Settings, help, privacy & offline mode

- **Settings:** in-app Settings screen (HTML products) or `config.example.json` / `--settings` (Python products). Change names, defaults, and limits there — no code editing needed for everyday changes.
- **Help:** in-app Help screen, plus this README. Every screen and button is labelled in plain English.
- **Privacy:** see `PRIVACY.md` in this pack. Works offline, no account, no tracking, nothing sent anywhere.
- **Offline mode:** the built-in features run on your own device with no internet connection and no API key. A live connection, if you want one later, needs your own account/API key — see the Honest limits section below.


**Price: US$79 one-off — By Joel Garland — Xgo AI**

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

## Try it — example output

```bash
python3 satnav.py
python3 satnav.py --help
python3 satnav.py --simulate --interval 0.2   # simulated tracking demo
```

```
Total distance: 114.0 km
Total time:     1.9 h at 60 km/h
Fuel needed:    13.7 L (limit 100 L)

No alerts — route is within all demo limits.
```

A missing file, bad JSON, a waypoint missing a name/lat/lon, or a
latitude/longitude out of range gives a clear `Error:` message and
exit code 1 — not a crash. A speed of 0 or less, or a negative
interval, is rejected with a clear message too.

## Simulated live tracking

Run the simulated tracking demo:

```
python3 satnav.py --simulate
```

It prints the simulated dot's position (lat/lon), distance travelled,
progress, distance remaining and ETA every 0.5 seconds by default, using only the
made-up sample waypoints. The simulated clock runs 60x real time, so
the whole sample route finishes in under a minute.

Options:

- `--interval 1` — update every 1 second instead of 0.5
- `--interval 0.2` — update every 0.2 seconds for the fastest display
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

## Speed — quicker response time

- **Route planning is instant.** The demo calculates 7 legs / 114 km in well under a second, offline, with no network, no account, and no artificial delays.
- **Simulated tracking is the only deliberate pause:** it updates every 0.5 seconds by default (was 2 seconds), so the whole sample route finishes in under a minute. Use `--interval 0.2` to make it update even faster, or `--time-scale 120` for a faster simulated clock.
- Live speed, where it applies, depends on the buyer's computer — not on Xgo.
- Speed here means the demo is instant and the simulation is quick — not a claim to be faster than ChatGPT, Grok, or any big platform.

## How Xgo compares with the big platforms — honestly

- **Simple:** single-file or standard-library code a buyer can read, edit, and run on their own computer. No hidden service, no black box, no 100-file install.
- **Offline demo, no subscription:** the demo runs with no account, no API key, and no internet connection. One-off price, no monthly fee, no per-message bill.
- **Yours to keep:** the files are the buyer's to run and change. No account to be locked out of, no platform change that takes a feature away overnight.
- **Honest limits, in writing:** every pack says what it does not do.

We do **not** claim to outperform Grok / xAI, OpenAI, or any big platform on capability, speed, or scale. They are far bigger systems, built by far bigger teams. Xgo wins on being small, simple, readable, cheap, and yours.

## Google Gemini (1.3.2)

**What Gemini can do:** Google's Gemini models (for example `gemini-3.8-flash`) understand text and images, handle long documents, and answer fast through the Gemini API. You use your own API key from Google AI Studio — see `GEMINI.md` for the exact endpoint, model, and setup.

**Gemini 3 models (Dec 2026):** default `gemini-3.8-flash` — 1,048,576-token context, up to 64,000 tokens of output, multimodal text/image/audio/video input, $0.75/$3.75 per 1M tokens intro, rising to $1.50/$7.50 after 31 Dec 2026. Pro option `gemini-3-pro` — $1.25/$5.00 per 1M tokens, 2M context for paid customers. Gemini 3 Flash Preview — $0.50/$3.00, 1M context.

No Gemini 5 exists as of Dec 2026 — latest is Gemini 3.8 Flash / Gemini 3 Pro. Updated Dec 2026.

**What this product does with it:** Optional upgrade: ask Gemini to turn a route report into a plain-language briefing for a training debrief. Only ever use the made-up sample waypoints — never real operational data. The planner itself stays local and offline.

**Honest limits:** This product does not beat Gemini on raw capability, model size, or scale — Gemini is Google's model, and this starter simply gives you a simple way to use it. Gemini needs internet, your own key, and Google's usage terms (which may include charges). The product still works fully offline without Gemini. Gemini can get things wrong, so check its answers before acting on them. What Xgo offers instead is honest and simple: a one-off price, no subscription, no account needed, and a starter made to help people.

## Future-proofing (v1.3.2 — Dec 2026)

- **Version:** 1.3.2.
- **New in 1.3.2:** Gemini 3 models — default `gemini-3.8-flash`, pro option `gemini-3-pro` — see `GEMINI.md`; version bump only, no price change. Python tools print it with `--version`; HTML products carry it in this README and in a comment at the top of the file.
- **How to run it:** python3 satnav.py --demo (or --simulate for the animated route). Run the demo first after any change — if the demo works, the product works.
- **How to update it:** Edit the files in this folder, re-run the demo / checks above, then re-zip the folder. Keep the price and the honest limits in this README the same unless you deliberately change them.
- **If a platform changes its API:** There is no external API here: it uses made-up waypoints and plain maths. Nothing a platform changes can break it — just re-run it after a Python upgrade.
- **No API keys included:** No key, token, password or account is included in this product. Any live connection needs the buyer's own key/token, kept in an environment variable or in their own config file — never in the code, and never shared.
- **What stays working:** The offline demo needs nothing from the internet and no account, so it keeps working even if a platform, a model provider or a browser changes. That is the part to re-test first.
