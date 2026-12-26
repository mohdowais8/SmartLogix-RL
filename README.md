# SmartLogix RL · Warehouse robot navigation with MaskablePPO and A*

**Mohd Owais** · Galgotias University · BCA (AI & ML) · v2.2.0

[Project portfolio](https://smartlogix-rl.poisedbetta9.chatgpt.site/) · [Technical report](https://smartlogix-rl.poisedbetta9.chatgpt.site/SmartLogix-RL-Report.pdf) · [Replay data and Python checks](https://smartlogix-rl.poisedbetta9.chatgpt.site/evidence.zip)

Four simulated robots share aisles and chargers while a learned navigation policy proposes routes. A* checks the route length and fills in when the policy falls short.

[Interactive replay](https://mohdowais8.github.io/SmartLogix-RL/) · [40-second video](https://mohdowais8.github.io/SmartLogix-RL/SmartLogix-Demo.mp4) · [Download the Windows project and source](https://github.com/mohdowais8/SmartLogix-RL/raw/refs/heads/main/SmartLogix-RL.zip)

[![Four robots at tick 241 of a high-demand warehouse simulation](docs/SmartLogix-Cover.png)](https://mohdowais8.github.io/SmartLogix-RL/)

## How a route is chosen

The React dashboard sends missions to FastAPI. The simulator asks MaskablePPO for a route and computes an A* reference. If the learned route is incomplete or longer, the simulator uses A*. Fleet traffic can still trigger a replan.

## Reproduce the run

1. Download SmartLogix-RL.zip above and extract it into a fresh directory.
2. With 64-bit Python 3.12 installed, open Start.cmd. Allow time for the first dependency install. Choose a 12–128 character password and confirm it in the setup window.
3. Sign in as admin, open Scenarios and load High demand with seed 42. Select 8 ticks/s and press Start. The reference run finishes at tick 721.
4. Use Enable-Training.cmd after stopping the app to install optional training dependencies.

## What the tests show

Four robots completed **90 deliveries in 721 ticks** with 17 traffic replans. At tick 436, R-02 was charging while the other three robots were working.

Separately, each policy saw the same 1,000 single-robot trials on a fixed layout, seeds 10000–10999.

| Policy | Goals reached | Matched shortest length | A* replacements |
|---|---:|---:|---:|
| Original | 886 | 327 | 673 |
| Midpoint | 984 | 603 | 397 |
| Final | 1,000 | 879 | 121 |

The shortest-route match rate rose from 32.7% to 87.9% (+55.2 percentage points). Replacing 121 detours removed 360 steps from the final policy’s 14,894 steps. Computing A* for every trial means this comparison cannot establish a speed advantage.

The final guarded routes totalled 14,534 cells, matching the A* reference. The test measures path length on one map. Real-world savings and performance on unfamiliar layouts remain open questions.

[Raw evaluation results](docs/comparison22.jsonl) · [Release checks and limitations](docs/REPORT.md)

Run `python docs/verify_replay.py` from the repository root with Python 3 to check the 722 recorded frames for rack entries, shared cells, position jumps and head-on swaps. The script also checks the aggregate policy counts. It runs on recorded data without retraining.

## Project layout inside the ZIP

- **backend** contains FastAPI, SQLite sessions, dispatch, simulation, forecasting and MaskablePPO training and evaluation.
- **frontend** contains React, TypeScript, Three.js, the 2D editor and a prebuilt dashboard.
- **verification** includes the benchmark, Python tests and HTTP check results.
- **site** contains a read-only replay that works offline.

The local app includes admin and viewer roles, a password setup window, cached NumPy inference for shipped models and a 3D warehouse. The public page plays recorded simulation data. Keep credentials, history databases and local environments private.

From backend, run these checks with the application dependencies installed.

    python -m unittest -v
    python http_check.py
    python -m app.rl.lab
    python optimize.py

Mohd Owais · BCA AI/ML · Galgotias University. Student project developed with AI-assisted coding and documentation.

