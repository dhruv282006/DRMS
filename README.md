# DRMS - Disaster Relief Management System

A flood risk dashboard for Indian districts, with a React frontend and a FastAPI backend. It combines district maps, XGBoost severity predictions, weather information, resource allocation, dispatch routing, alerts, and CSV reports.

This repository includes the application source, datasets, GeoJSON boundaries, saved prediction model, and project documentation. No separate database is required. Weather and routing API keys are optional: without them, the application uses simulated weather and estimated routes.

## Requirements on another device

- Git.
- **Python 3.12** (Python 3.11 is also suitable for the pinned backend dependencies). Use one of these versions rather than Python 3.13 or later for the existing NumPy/scikit-learn requirements.
- **Node.js 22.13 or later in the 22.x series, or Node.js 24.x**, with npm. These versions meet the frontend build and lint tool requirements.
- Internet access to install dependencies and load the map basemap tiles. Live weather and road routing also require internet access and your own provider keys.

## 1. Download the project

```sh
git clone https://github.com/dhruv282006/DRMS.git
cd DRMS
```

Downloading the GitHub ZIP and extracting it also works; open a terminal in the extracted project directory before continuing.

## 2. Start the backend

Choose the commands for your operating system. Run them from the `DRMS` directory. Keep this terminal running while using the dashboard.

### Windows (PowerShell or Command Prompt)

```powershell
cd flood-dashboard/backend
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install --upgrade pip
.venv\Scripts\python.exe -m pip install -r requirements.txt
copy .env.example .env
.venv\Scripts\python.exe -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

If you installed Python 3.11, use `py -3.11` when creating the environment. If the `py` launcher is unavailable, use `python -m venv .venv` after checking that `python --version` is 3.11 or 3.12. Calling the environment's Python directly avoids PowerShell script activation restrictions.

### macOS / Linux

```sh
cd flood-dashboard/backend
python3.12 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements.txt
cp .env.example .env
.venv/bin/python -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

Use `python3.11` instead if that is your installed version. On Linux, install your distribution's matching Python venv package if environment creation reports that `venv` or `ensurepip` is unavailable.

The saved model at `flood-dashboard/backend/models/flood_model.joblib` is included. Startup loads it automatically; if the file is absent, the backend trains a replacement from the included CSV. You do not need to train the model manually for a normal first run.

Check the running backend:

- Health: <http://127.0.0.1:8000/health> (returns `{"status":"ok"}`).
- Interactive API documentation: <http://127.0.0.1:8000/docs>.
- State catalogue: <http://127.0.0.1:8000/api/states>.

## 3. Start the frontend

Open a **second terminal** in the `DRMS` directory.

### Windows

```powershell
cd flood-dashboard/frontend
npm.cmd ci
npm.cmd run dev
```

### macOS / Linux

```sh
cd flood-dashboard/frontend
npm ci
npm run dev
```

Open **<http://localhost:5173>** and select a state to view the dashboard. Keep both terminals running. The frontend forwards `/api` requests to `http://127.0.0.1:8000` through the Vite development proxy, so no frontend API key or URL configuration is needed.

To stop the project, press `Ctrl+C` in both terminals.

## Optional: live weather and routing

Edit `flood-dashboard/backend/.env` on the new device:

```dotenv
OPENWEATHER_API_KEY=
ORS_API_KEY=
DATA_PATH=data/national_unified_dataset.csv
CORS_ORIGINS=http://localhost:5173
```

- `OPENWEATHER_API_KEY`: your OpenWeather key for current weather and forecasts.
- `ORS_API_KEY`: your OpenRouteService key for road directions.
- `DATA_PATH`: the dataset path, relative to the backend directory unless you provide an absolute path.
- `CORS_ORIGINS`: comma-separated allowed browser origins.

Leave the keys empty for the demo fallback mode. Restart the backend after changing `.env`. The weather status endpoint at <http://127.0.0.1:8000/api/weather/status> shows whether live weather is active. Estimated routes and simulated weather are used when providers are unavailable.

Your local `.env` is excluded from Git. Create it from `.env.example` on each device and enter your own keys locally.

## Using the dashboard

- **Dashboard:** select a state, inspect district risk on the map, and review priority areas.
- **Weather / Analytics:** review weather, severity, rainfall trends, and resource gaps.
- **Resources / Routing:** inspect suggested allocations and calculate dispatch routes.
- **Alerts / Reports:** inspect alert details and export district reports as CSV.

## Project structure

```text
DRMS/
  README.md
  flood-dashboard/
    backend/
      app.py                 FastAPI entry point
      config.py              Paths and environment configuration
      .env.example           Optional provider configuration template
      requirements.txt       Pinned Python dependencies
      data/                  Runtime CSV and GeoJSON
      models/                Saved model, predictor, and allocation logic
      routers/               API endpoints
      services/              Weather, routing, and alert services
    frontend/
      package.json           Frontend commands and dependencies
      package-lock.json      Locked npm dependency versions
      vite.config.js         Development server and API proxy
      public/                Map data and public assets
      src/                   Pages, components, charts, and state
    docker-compose.yml       Deployment scaffold (see note below)
    render.yaml              Deployment scaffold (see note below)
  docs/                      Architecture, demonstration script, reports,
                             interview guide, and document build scripts
  national_unified_dataset.csv
  india_districts_drms.geojson
  maharashtra.json
  extract_coords.py
  extract_geojson.py
  test_report.csv
  walkthrough.md
```

The runtime uses the files inside `flood-dashboard/backend/data/` and `flood-dashboard/frontend/public/`; the root-level data and preprocessing scripts are included as project materials. Files under `docs/` are optional for running the application. Some document-generation scripts require additional packages or Microsoft Word; these are separate from the application setup above.

## Frontend build

From `flood-dashboard/frontend`, run `npm run build` (`npm.cmd run build` on Windows). This generates `dist/` for hosting. A deployed frontend needs a web server that forwards `/api` to FastAPI and supports React Router paths. The local development instructions above already provide the API proxy.

**Deployment note:** the included Docker Compose and Render manifests reference a `Dockerfile` that is not present in this project. The backend currently exposes the API only and does not serve the frontend build. Use the two-terminal setup above to run this checkout; container deployment requires completing those pieces first.

## Troubleshooting

| Problem | What to check |
| --- | --- |
| Python packages fail to install | Create the virtual environment with Python 3.11 or 3.12 and install `requirements.txt` inside it. |
| `npm.ps1 cannot be loaded` in PowerShell | Use `npm.cmd` as shown in the Windows commands. |
| Frontend tool reports an unsupported Node version | Check `node --version` against the requirements above, then run `npm ci` again. |
| Dashboard opens but data does not load | Keep the backend running on port 8000; check `/health` and `/api/states`. Start the frontend with `npm run dev` so its API proxy is active. |
| Port 5173 or 8000 is already in use | Stop the application using that port. The frontend proxy expects the backend on port 8000. |
| Model loading fails after changing Python packages | Reinstall the pinned requirements in a fresh environment. If needed, retrain using the command below. |
| Basemap tiles are blank | Check internet access; map tiles are downloaded from an external provider. |
| Weather is simulated or routes are estimated | Configure valid provider keys in `.env`, restart the backend, and check the weather status endpoint. |

To retrain the model, stop the backend and run this from `flood-dashboard/backend` using your environment's Python:

```powershell
# Windows
.venv\Scripts\python.exe -m models.flood_predictor
```

```sh
# macOS / Linux
.venv/bin/python -m models.flood_predictor
```

Retraining overwrites the local saved model. Restart the backend afterward.

## Later runs and updates

After setup, start the backend with the same environment's `python -m uvicorn app:app --reload --host 127.0.0.1 --port 8000` command and start the frontend with `npm run dev`. Dependency installation and copying `.env.example` are first-time steps; keep your configured `.env` on later runs.

To get newer code, stop both servers, run `git pull` from the repository root, reinstall the backend requirements and run `npm ci` in the frontend directory if dependencies changed, then restart both servers.

This is an academic/demo project. No formal software license is currently included.
