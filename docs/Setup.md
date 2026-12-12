# SmartLogix RL · Phases 14 + 15 · 1.5.0

## Windows quick start

1. Pause the old app and stop its terminal with Ctrl+C. Extract this ZIP in a new folder. Keep the original project.
2. Optional history transfer before first launch. With the old server closed, copy the old backend/history.sqlite file into the new backend folder. Never overwrite an existing database. The old terminal mission records appear under Mission control & saved history. Phase 11 session summaries remain readable.
3. Double-click Start.cmd in SmartLogix-RL or use the following command in PowerShell from that folder.

```powershell
.\Start.cmd
```

Use 64-bit Python 3.12 if possible. The launcher also checks 3.11 and 3.13. Internet is required on first launch for packages including PyTorch. Node is only needed for development. The launcher opens the first available local port from 8000 to 8009. Use the dashboard link printed in the terminal, normally http://127.0.0.1:8000/dashboard/, and check PHASE 15 · 1.5.0. Ctrl+F5 refreshes cached assets. The root address returns API status. Local API documentation is at /docs.

![SmartLogix dashboard](dashboard.png)

## Phase 14 · Interactive digital twin

Use Scenarios, choose High demand and press Load scenario. Select 8 ticks/s and Start. Press Overview to return to the warehouse. Drag to orbit, right-drag to pan and scroll to zoom. Select a robot on the map or in the dropdown, then choose Follow. Use Top view for narrow aisles, the reset camera icon for the overview and Escape to leave fullscreen. Lines are planned routes, dots are recent positions and outlined squares are current targets. Package visibility follows the pickup stage. Charging robots pulse. Amber and red cells mark accumulated conflicts. Use 2D / Edit to choose a pickup and drop-off or toggle obstacles. WebGL2 failures switch to the 2D editor.

## Phase 15 · Release and verification

[Architecture, setup, API and deployment](Architecture.md) · [OpenAPI schema](openapi.json) · [Test log](../verification/tests.txt) · [Browser checks](../verification/browser.txt)

The navigation rail opens the relevant section. Analytics shows per-robot task counts and interactive trend bars. Predictions displays the current run ID, total completions and number of measured forecasts. ETA history retains up to 100 recent measured deliveries per run. The 90-mission High demand test with seed 42 finished at tick 721 with exactly 90 ETA observations. Additional tasks can change totals. The previous pasted 100-sample output cannot be attributed to a specific run without its original ID.

Source changes include frontend/src/Twin.tsx, App.tsx, Intelligence.tsx, main.tsx and release.css, the frontend dependency lock, backend/app/core/engine.py and warehouse.py, history.py, main.py, launch.py and test files. The ZIP contains a prebuilt UI. Git excludes generated dist files. Set SMARTLOGIX_DB or SMARTLOGIX_MODELS as process environment variables if needed. The example file is illustrative.

## Phase 12 · RL laboratory

Use the RL laboratory panel. Choose bundled and ppo-42-c7f2c267. Select Mixed, 20 routes and first seed 10000. Click Evaluate. For the longer benchmark use 1000 routes. The supplied 65,536-step policy is active by default. Use model changes future plans and persists across restarts. The original navigation.zip remains available as bundled. Only use trusted local checkpoints.

Train new model creates a separate MaskablePPO run. The form accepts 1,000 to 1,000,000 steps, rounded up to complete 256-step rollouts. A midpoint checkpoint and finished policy are saved separately. Stop job preserves the training log and any checkpoint already written. Keep the backend open. The 50-episode curves use completed episodes. Invalid moves are attempts into an obstacle or boundary in the single-robot environment. Training rewards combine Manhattan distance improvement, step cost, invalid move penalty and goal bonus. The training environment has no peer robots. Select CPU for reproducibility. CUDA requires a compatible PyTorch installation. Inference runs on CPU.

backend/app/rl/trainer.py handles training, logs and checkpoints. lab.py implements comparisons and model selection. environment.py implements the configurable task. app/api/routes.py exposes POST /api/v1/rl/train, /compare, /select and /stop under the RL prefix. Training is asynchronous. Poll GET /api/v1/rl/status. The original synchronous evaluation endpoint remains available. frontend/src/Intelligence.tsx provides both panels.

## Phase 13 · Predictive intelligence

Load a scenario, start the clock and open Predictive intelligence. backend/app/core/forecast.py uses the latest 60 ticks of observations. After ten ticks it extrapolates battery, task throughput and conflicts. Battery times assume continued use without charging. The 25% trigger applies to free robots. For delivery, route length is adjusted by recent movement relative to busy ticks with smoothing. A missing ETA means no usable plan. The first available delivery forecast is scored when the task finishes. Shared cells in the next 12 planned moves flag possible bottlenecks. Traffic predictions are checked against later 30-tick windows. MAE means mean absolute error. The confidence label describes sample availability only. The clock, layout and queue can change. The estimates do not direct fleet decisions.

## Demo

Choose Charger overload, Load scenario, 8 ticks/s and Start. Two robots reserve docks, two queue. The simulation pauses after the last task and charge. Open Compare saved runs & evaluations. Load Congested and start again. The first task goes from (3,1) to (22,14) and 35 tasks share (5,1) to (21,1), all submitted at tick zero. This reproduces the route mix, with different timing from manual entries. Select Show congestion for conflict locations. Refresh archive to compare. JSON downloads include session summary, sampled telemetry, events and missions.

For custom routes use Reset, then Map selection > Set pickup. Click two free cells and choose Create mission. Set priority 5 for highest. Load scenario and Reset replace the live queue. Archived runs are read-only and do not resume on startup. History search and filters apply to terminal missions. CSV gives a compact summary and JSON includes the full matching records.

## Implementation

- Phase 10. backend/app/history.py keeps the existing SQLite missions table and adds sessions, events, samples, evaluations and speed settings. A checkpoint commits related rows together. Telemetry is sampled every ten ticks, on commands and completions. Each run records initial robots, latest layout, pending tasks, seed and totals. The API adds GET /api/v1/sessions, /sessions/{run} and /evaluations under the same prefix. SMARTLOGIX_DB overrides the default backend/history.sqlite path.
- Phase 11. backend/app/core/fleet.py, scenarios.py and engine.py implement route-cost dispatch with workload and battery penalties, waiting priority, charger reservations, live occupancy, next-cell cycle detection, replanning and yielding. Robots draw 0.15 battery points per cell. Free robots at 25% or lower request reachable chargers. Docks add 3 points/tick until at least 95%. Predicted mission cost includes return distance and 10 points of reserve. The live 15% estimate is a separate historical projection. Charging uses A*. Mission routes retain the bundled guarded MaskablePPO model.
- backend/app/api/routes.py adds POST /api/v1/scenario?name=Normal&seed=42 and checks obstacle connectivity. The breakdown scenario starts with one offline robot until tick 40. Dynamic obstacle inserts a route obstruction at tick 4 when eligible. backend/app/models/entities.py adds lifecycle timestamps in ticks and power states. backend/app/main.py updates the API version.
- frontend/src/App.tsx and phase3.css add scenario controls, dock occupancy, archived comparisons, map selection, congestion and history filters. Production files are provided in frontend/dist. The updated launcher checks available ports and waits for the health endpoint.

## Reproduce the checks

From the project root after setup run in PowerShell.

```powershell
cd backend
.\.venv\Scripts\python.exe -m unittest -v
.\.venv\Scripts\python.exe benchmark.py
 .\.venv\Scripts\python.exe -m app.rl.lab
.\.venv\Scripts\python.exe validate_forecast.py
# Optional fresh training
.\.venv\Scripts\python.exe -m app.rl.trainer --steps 65536 --seed 42
cd ..\frontend
npm.cmd ci
npm.cmd run build
```

## Test evidence

The verification folder contains 19 test results, browser observations, comparison.jsonl and fleet/forecast outputs. The retained Phase 13 policy benchmark uses the same trained files. On mixed single-robot routes with seeds 10000–10999, baseline direct success was 886/1000 and optimal acceptance 327/1000. The new model reached 1000/1000 and accepted 879/1000. Guarded travel and A* both used 14,534 steps. Guarding computes A* for comparison. These figures measure path length, not planning speed. Routes can repeat. All tests used the same 24 × 16 layout as training.

Across eight fleet scenarios and seeds 42, 73 and 107, all 627 tasks completed. Some scenarios have fixed endpoints. The benchmark checks unique cells, legal moves, no position swaps and exclusive dock reservations every tick. Average absolute delivery error was about 1.37 ticks. Conflict count error was about 1.14 per 30-tick window over 151 windows. These are weighted averages from rounded scenario errors. The ETA heuristic was tuned using seed 42. Seeds 73 and 107 alone averaged about 1.44 ticks. Battery and workload estimates have no calibrated accuracy guarantee. Release checks used Linux CPU and Chromium with software WebGL2. The browser test deliberately stops the server and disables WebGL to exercise fallback. Corresponding errors in its log are expected. Vite warns about the lazy 3D chunk (575 kB minified, about 143 kB compressed). Windows, CUDA, hosted CI and container execution remain unverified.

Single-process local simulation only. Keep it bound to localhost. Fixed 24 by 16 grid and four robots. Replanning and yielding cannot guarantee progress on every custom map. Active missions are not preempted for charging. Large histories can increase database size and browser load. Scenario summaries measure simulated ticks, not real time. 
