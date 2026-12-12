# SmartLogix RL

**Can a learned route match A* in a busy warehouse?**

Mohd Owais · BCA Artificial Intelligence and Machine Learning · Galgotias University

[Download source, models and Windows launcher](https://github.com/mohdowais8/SmartLogix-RL/raw/refs/heads/main/SmartLogix-RL.zip)

[Interactive replay](https://mohdowais8.github.io/SmartLogix-RL/) · [42-second demo](docs/SmartLogix-Demo.mp4) · [Technical report](docs/SmartLogix-Report.pdf) · [Architecture](docs/Architecture.md) · [Installation and training](docs/Setup.md)

![Four simulated robots handling a high-demand workload](docs/dashboard.png)

## Explore the project

Download **SmartLogix-RL.zip** above and extract it and open **site/index.html** for the offline interactive replay. Jump to tick 436 to see R-02 charging while three robots deliver. The replay covers ticks 0–721. The underlying data comes from backend/export_replay.py.

For the full application on Windows, install Python 3.12 and run **Start.cmd**. The first launch downloads dependencies. Stop the server with Ctrl+C. The source folders and verification logs are inside the project ZIP.

For Docker, run docker compose up --build from the extracted project folder, then open [the dashboard](http://127.0.0.1:8000/dashboard/). Use one worker. This local simulator has no authentication. Publish only the site directory for an online demo.

## Design

React, TypeScript and Three.js render the digital twin. FastAPI owns the simulation clock. MaskablePPO proposes a path. A* supplies a reference route and replaces incomplete or longer proposals. The fleet engine manages occupancy, charging and dispatch. SQLite stores mission results and telemetry.

## Evidence

| Test | Result | Records |
| --- | --- | --- |
| Original policy | 327 optimal routes / 1,000 | `verification/comparison.jsonl` |
| Final policy | 879 optimal routes / 1,000 | `verification/comparison.jsonl` |
| Fleet coordination | 627 tasks completed in 24 simulated runs | `verification/forecast.json` |
| Regression suite | 19 passed | `verification/tests.txt` |

The final policy reached all 1,000 sampled goals. The guard replaced 121 detours. Guarded distance matched A* at 14,534 cells. These results measure path length and completion. All experiments use one fixed warehouse layout. Some endpoints repeat across seeds.

## Reproduce

Run these commands in backend with dependencies installed and the frontend built.

    python -m unittest -v
    python -m app.rl.lab
    python validate_forecast.py
    python export_replay.py

The last two commands refresh scenario results and replay data.

Student project developed with AI-assisted coding and documentation. Packaged checks used Linux CPU and Chromium.
