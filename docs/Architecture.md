# Architecture and operation

```mermaid
flowchart TD
  UI[React control center] -->|commands and state| API[FastAPI]
  UI -->|recent tick poses| Twin[Three.js or SVG]
  API --> Lock[Simulation lock]
  Clock[Single clock] --> Lock
  Lock --> Engine[Fleet engine]
  Engine --> Planner[Masked policy and A*]
  Engine --> Forecast[Rolling forecasts]
  Engine -->|transaction| Archive[(SQLite)]
  API --> Jobs[Training and comparison worker]
  Jobs --> Models[Local checkpoints]
  Models --> Planner
  Jobs --> Archive
```

## State and rendering

One simulation lives in a single process. The server advances independently of the dashboard. Commands return a complete snapshot under a lock. Refresh waits 500 ms after each completed poll and suspends state polling while the tab is hidden. The 3D scene retains static rack instances across ticks. A 16-frame buffer records positions, robot status and load flags in robot order. Animation interpolates consecutive positions and snaps to the latest state if the buffer is exceeded. The renderer caps pixel density and skips offscreen and unchanged frames. Overlays use the latest snapshot and can lead moving robots slightly. The 2D editor is the source for layout changes. A* and the fleet engine determine actual movement.

The app serves a local demonstration. There is no identity layer or tenant isolation. Use one Uvicorn worker. Anyone with access can reset the simulation and launch training jobs. Keep it behind authenticated private access. Use trusted model archives only. Back up the SQLite file with the server stopped. Session reports are read-only. Restarting creates a new live run.

## API

Visit /docs or inspect docs/openapi.json for the full schema. The base path is /api/v1.

| Method | Route | Use |
| --- | --- | --- |
| GET | /state | Fleet, warehouse, paths, frames and forecasts |
| POST | /simulation/start, /simulation/pause, /simulation/reset | Clock and run control |
| POST | /simulation/step?ticks=1 | Advance 1–100 ticks |
| POST | /missions | Submit pickup, dropoff and priority |
| POST | /scenario?name=Congested&seed=42 | Replace current workload |
| GET | /sessions, /history | Archived runs and terminal missions |
| GET | /sessions/{run} | Export telemetry, events and mission results |
| GET | /rl/status | Training job and model registry |
| POST | /rl/train, /rl/compare, /rl/stop | Asynchronous jobs |

Example mission from PowerShell. Adjust the port to match the launcher output.

```powershell
Invoke-RestMethod -Method Post -Uri 'http://127.0.0.1:8000/api/v1/missions' -ContentType 'application/json' -Body '{"pickup":[3,1],"dropoff":[22,14],"priority":3}'
```

## Development

Use Node 24 and Python 3.12. From the extracted root, open two PowerShell terminals. The frontend dev proxy expects port 8000. Stop the packaged launcher first.

```powershell
cd backend
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000
```

```powershell
cd frontend
npm.cmd ci
npm.cmd run dev
```

Build with npm.cmd run build before running backend tests. The optional browser suite uses a temporary database and expects port 8094 free.

```powershell
cd backend
.\.venv\Scripts\python.exe -m pip install playwright
.\.venv\Scripts\python.exe -m playwright install chromium
.\.venv\Scripts\python.exe smoke.py
```

## Container and private deployment

From the extracted project root with Docker Compose installed, run the commands below. First build downloads CPU PyTorch and browser build dependencies. A named volume holds SQLite and model files. An existing volume keeps its existing model selection.

```powershell
docker compose up --build -d
docker compose ps
docker compose logs -f
```

Open http://127.0.0.1:8000/dashboard/. Stop with docker compose down. For a private VM use the same Compose file and an SSH tunnel from your computer, then open http://127.0.0.1:8080/dashboard/.

```powershell
ssh -L 8080:127.0.0.1:8000 user@your-private-host
```

The supplied workflow builds from source and runs unit and browser checks before a container build. No hosted deployment or remote repository push is included.
