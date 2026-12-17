# DRMS Disaster Relief Management System

## Interview preparation guide

Prepared for Ajay | 30 October 2026 | Code-verified project edition

**Your goal:** Explain the project naturally, describe your actual contribution, understand every technology, defend the resume claims, and handle progressively deeper questions.

**How to practise:** Read the text labelled **Say** aloud. Learn the reasoning instead of memorising sentences. Completed-work language is appropriate only for work you personally did. Use **I would** for proposed improvements. Replace the personal-history placeholders before your interview. Code shows what exists; it cannot establish who wrote it or how long you worked on it.

**Scope:** This guide concerns the flood dashboard in this repository, not the separate donation application guide. React is implemented here. Node.js supports frontend tooling, while Python/FastAPI runs the application backend. Express, MongoDB, JWT, bcrypt, OAuth and OTP are not implemented in this project; Section 13 explains them as comparison and extension topics.

No document can predict every possible interview question. This guide gives you 160 project-specific questions with first-person answers and answered follow-ups, 12 longer cross-question conversations, architecture diagrams, formulas, whiteboard exercises and a preparation plan.

## 1. Start here: verified facts and resume corrections

### 1.1 Your submitted resume description

> Built a disaster relief platform processing 816 district-level records across 37 states for flood-risk monitoring, severity classification, and emergency planning.
>
> Developed a 12-feature XGBoost pipeline and 17 FastAPI endpoints for predictions, alerts, routing, resource allocation, GeoJSON maps, and analytics.

The core project is present, but some wording needs precision before you are challenged on it.

| Topic | What the current code/data proves | How to describe it professionally |
|---|---|---|
| Dataset size | Both unified CSV files contain 816 rows and 40 columns | 816 raw district-level records |
| Cleaned runtime size | Startup cleaning removes 84 duplicate rows across 12 duplicated district/state groups, leaving 732 unique pairs | 732 unique district/state entries after cleaning |
| Geographic coverage | 37 distinct source labels, including states, union territories and legacy labels | 37 state/UT labels in the source dataset; do not call these 37 current Indian states |
| Feature count | `FEATURES` in `flood_predictor.py` contains exactly 12 predictors | 12-feature XGBoost regression pipeline |
| Target | `Severity_Score` | Predict a numerical severity score, then apply rule thresholds |
| Endpoint count | 16 application `/api` operations; 2 additional manual routes `/` and `/health` | 16 domain API endpoints, plus service-info and health routes |
| Main dashboard | Uses simulated rainfall and a historical-severity adjustment formula | A fast heuristic planning dashboard |
| ML endpoint | `POST /api/predict` calls the trained XGBoost pipeline | A separate ML inference endpoint |
| Weather | OpenWeather integration exists; the dashboard itself simulates weather | Live-capable weather endpoints with simulation paths |
| Optimisation | Greedy allocation sorted by severity | Heuristic resource allocation; no active PuLP solver |
| Persistence/authentication | CSV, GeoJSON, joblib and in-process state; no database or login | Prototype without durable operational storage or user authentication |
| Performance/impact | No controlled production benchmark or field outcome supplied | Discuss functionality; do not invent accuracy, response time or lives saved |

**Say if asked about the counts:** “The input CSV has 816 records. After normalising names and removing duplicate district/state entries, the runtime dashboard works with 732 unique entries. The 37 figure refers to labels in the source data, including union territories and legacy administrative names. In the current version I can show 16 domain API endpoints plus two service routes; I would update the endpoint count on my resume.”

Do not invent a past 17-endpoint revision to defend the submitted number. You would need a real historical commit to make that claim.

### 1.2 Safer resume wording

> Built a React and FastAPI disaster-relief planning dashboard using 816 source records, cleaned into 732 unique district/state entries across 37 source state/UT labels.
>
> Implemented a 12-feature XGBoost severity-regression pipeline and 16 domain API endpoints for prediction, weather, alerts, resource planning, routing, GeoJSON maps and CSV reporting.

Use “implemented” only for the parts you personally implemented. If this was team work, write “contributed to” and name your owned modules. This wording describes an academic planning prototype, not a validated operational forecasting service.

### 1.3 Fill in these personal facts

- Team size: [actual number]. Duration: [actual dates]. Your role: [actual role].
- Modules you wrote: [actual paths]. Modules built by teammates or adapted: [actual details].
- One difficult bug you personally diagnosed: [symptom, cause, fix, verification].
- Original dataset sources and licence: [traceable source documents]. The CSV alone does not establish provenance.
- Exact severity-target and DFSI definitions: [original dataset documentation]. Do not guess what DFSI stands for.
- Any actual measured evaluation: [saved report, split, seed and metrics]. No verified numerical ML score is asserted in this guide.
- Hosting you personally completed: [URL and deployment evidence]. Configuration files alone do not prove deployment.

### 1.4 Evidence map: know which file to open

All paths below are relative to the repository root.

| Interview topic | Evidence to open |
|---|---|
| Dependencies and frontend versions | `flood-dashboard/frontend/package.json` and `package-lock.json` |
| Backend packages | `flood-dashboard/backend/requirements.txt` |
| Startup, router registration, CORS | `flood-dashboard/backend/app.py` |
| Paths, thresholds and dispatch centres | `flood-dashboard/backend/config.py` |
| Normalisation, deduplication and CSV loading | `flood-dashboard/backend/routers/states.py` |
| Features, training, inference and heuristic probability | `flood-dashboard/backend/models/flood_predictor.py` |
| Main dashboard formula | `flood-dashboard/backend/routers/dashboard.py` |
| Actual ML request path | `flood-dashboard/backend/routers/prediction.py` |
| Priority weights | `flood-dashboard/backend/models/priority_engine.py` |
| Greedy allocation and cost estimates | `flood-dashboard/backend/models/resource_optimizer.py` |
| Weather integration and fallbacks | `flood-dashboard/backend/services/weather_service.py`, `routers/weather.py` |
| Routing integration | `flood-dashboard/backend/services/routing_service.py` |
| Alert rules and stable IDs | `flood-dashboard/backend/services/alert_service.py` |
| Detail explanation and static water references | `flood-dashboard/backend/routers/alert_detail.py` |
| CSV columns and export | `flood-dashboard/backend/routers/reports.py` |
| Shared frontend state and HTTP actions | `flood-dashboard/frontend/src/store/floodStore.js` |
| Navigation and 10-minute refresh | `flood-dashboard/frontend/src/App.jsx` |
| Map matching and colours | `src/components/map/FloodMap.jsx`, `src/utils/colorScale.js` under frontend |
| Modal request hook | `flood-dashboard/frontend/src/hooks/useAlertDetail.js` |
| GeoJSON preprocessing | `flood-dashboard/preprocess_geojson.py` |

## 2. Introduce the project and explain your contribution

### 2.1 A 30-second introduction

**Say:** “My project is a disaster-relief planning dashboard focused on flood risk. It brings district-level severity information, weather views, alerts, resource gaps and route estimates into one interface. I used React for the frontend and Python with FastAPI for the backend. The repository also includes a 12-feature XGBoost model exposed through a prediction endpoint. The goal is to help an operator identify vulnerable districts and explore response plans.”

### 2.2 A 90-second explanation

**Say:** “The problem I focused on was that flood-risk information and response planning can be scattered across separate datasets and tools. I built a prototype that presents district data, severity maps, priority rankings, estimated resource requirements and routing in one workflow.

“The input contains 816 district-level records. The backend normalises names and removes duplicates, leaving 732 unique district/state entries across 37 source geographic labels. React renders seven views, Zustand shares the selected state and results, and Leaflet displays district polygons. FastAPI provides the data and decision endpoints.

“For machine learning, I used an XGBoost regressor with 12 features to estimate severity, followed by threshold-based categories. That model runs through a dedicated prediction endpoint. The main dashboard currently uses a faster historical-severity formula with simulated weather, so I describe those paths separately.

“My contribution was [your actual owned modules]. The main lesson was making the data, prediction logic and interface agree about names, units and risk meaning. The next steps are consistent scoring, stronger evaluation and operational data integration.”

### 2.3 A three-minute explanation structure

1. **Problem, 20 seconds:** “An operator needs to know where risk is high, what resources are missing and where response teams could travel.”
2. **Workflow, 30 seconds:** “Select a state, inspect the map and rankings, open an alert, review resource gaps, estimate a route and download a report.”
3. **Architecture, 45 seconds:** “React calls FastAPI; the backend loads CSV and GeoJSON, separates prediction from rule-based decision modules, and integrates weather and routing providers.”
4. **Your work, 45 seconds:** “I personally implemented [specific module], including [concrete request or algorithm].”
5. **Technical depth, 25 seconds:** “The ML model is a regressor; classification is applied after scoring. The allocation method is greedy, with explicit estimated supply and demand.”
6. **Limitation and improvement, 15 seconds:** “It is a planning prototype. I would first unify scoring and source metadata before validating it on independent flood events.”

### 2.4 “What exactly did YOU do?”

Use the version matching your actual ownership.

**If you built the entire project:** “I worked across the frontend, API and modelling layers. For example, I implemented the state-selection flow, connected the shared store to the dashboard API, prepared district data, exposed the prediction route and integrated the map, alert and resource views. I can walk through one path in code from the click to the final response.”

**If your role was frontend:** “My main ownership was the React dashboard: page components, Zustand actions, API integration, map interaction and loading/error states. The backend and model were [teammate's responsibility / existing modules]. I understand their contracts, but I would distinguish that from code I personally wrote.”

**If your role was backend/ML:** “I owned [actual routers/data preparation/model work]. I designed the inputs and outputs so the frontend could consume the results, and implemented [concrete function]. My frontend contribution was [actual scope].”

**Follow-up: “Show me one contribution.”** “I would open [owned file], show its caller and inputs, walk through the transformation, then show the response and how I checked it. For example, `selectState` requests a dashboard payload and distributes it to the shared state.”

### 2.5 Answering a question you cannot fully answer

**Say:** “I have not implemented that part in this project. My understanding is [accurate short explanation]. To add it, I would [concrete approach], and verify [important failure condition].”

For an implementation fact you cannot recall: “I do not want to guess the value. I can show the configuration or dependency file and explain how it affects the system.”

## 3. Architecture and complete request flows

### 3.1 Actual architecture

![DRMS actual architecture: dashboard heuristics and ML inference are distinct paths](DRMS_Architecture.png)

**Say:** “The browser runs a React single-page application. Zustand stores shared UI state and Axios sends requests to FastAPI. FastAPI loads the district CSV, simplified GeoJSON and model artefact at startup. Domain modules calculate rankings, allocations and alerts. Weather and routing services provide vendor integrations and fallback results. There is no database or authentication service in the current architecture.”

The diagram separates two important paths: the dashboard planning path uses historical severity plus simulated rainfall; `POST /api/predict` uses the XGBoost pipeline. Imports of `predict` in another file do not prove the function is called.

### 3.2 Selecting a state: the real browser-to-backend flow

![State selection, dashboard planning and separate XGBoost inference request flow](DRMS_Request_Flow.png)

1. `App` initially renders `StateSelector` and fetches the available state labels.
2. Selecting a state calls `useFloodStore.selectState(stateName)`.
3. The store resets relevant data, sets loading flags and requests `GET /api/dashboard/{state_name}`.
4. Vite's development proxy forwards `/api` to `http://127.0.0.1:8000`. A production host needs its own equivalent route configuration.
5. The dashboard router filters the in-memory dataframe for the normalised state.
6. For each district it simulates weather and adjusts historical severity. It then computes summary, priorities, allocation estimates and alerts.
7. The response contains `districts`, `summary`, `priorities`, `resources`, `alerts` and `weather_status`.
8. Zustand updates those fields, causing consuming React components to render the new data.
9. The store separately requests state GeoJSON. The map joins polygon names to district records and applies styles.
10. An interval refreshes the selected state's dashboard every ten minutes while that selection is active.

**Important:** API-key status is not provenance for every number on screen. The dashboard still calls simulation even when a weather key is active.

### 3.3 Training versus inference

**Training:** Read raw CSV → build historical plus synthetic weather features → fill missing values → 80/20 random split → fit StandardScaler and XGBRegressor → print test R² → persist pipeline with joblib.

**Inference:** Validate district request → look up district history in cleaned runtime data → use supplied rainfall, or simulate missing rainfall → construct 12 columns in fixed order → pipeline prediction → clamp score to 0–10 → thresholds and advisory fields → JSON response.

**Say:** “Training learns the model once from examples. Inference uses the saved model for a new input. The application loads the saved pipeline at startup; if the artefact is missing, the current loader trains it at startup, which I would avoid in production.”

### 3.4 Other flows you should know

**Weather:** A dedicated endpoint can call OpenWeather for current weather and forecast, returning source information. Bulk weather permits live calls for at most eight districts and applies a three-second combined timeout for each attempted district; the remaining districts use simulation. Global API availability does not imply every district is live.

**Alert detail:** Clicking an alert opens a modal. `useAlertDetail` tracks data/loading/error and requests the district detail. That backend path independently simulates weather and computes a heuristic severity, resource requirements, cost explanation and static water references.

**Routing:** The form posts coordinates and planning parameters. The service tries OpenRouteService with the `driving-car` profile; otherwise it returns Haversine-based estimated distance, ETA and a straight interpolated line. A `vehicle_type` field exists but does not currently select another provider profile.

**CSV:** The report route independently generates simulated conditions, priorities and alerts, writes 25 columns using Python's CSV module, and returns a download response. It does not export a frozen copy of the dashboard snapshot. Some column mappings need correction, discussed in Section 12.

## 4. Every technology: what it does and why this stack

Version strings here are declarations from this repository, not claims about the newest available releases. Frontend declarations use compatible-version ranges; consult the lockfile for exact resolved frontend versions. Python itself and Node.js runtime versions are not pinned in the inspected files.

| Technology/tool | Present role | Why it fits / interview wording |
|---|---|---|
| JavaScript and JSX | Frontend language and component markup | “I use JavaScript for browser behaviour and JSX to describe component structure.” |
| React `^19.2.5` / React DOM | Interactive page and component rendering | “Reusable components make it easier to keep map, panels and pages consistent.” |
| React Router DOM `^7.14.2` | Seven browser routes | “It switches views without a full page reload.” |
| Zustand `^5.0.12` | Shared client state and async actions | “Multiple pages need the same selected state and district data without prop drilling.” |
| Axios `^1.15.2` | Main JSON HTTP requests, base URL and timeouts | “It centralises common request settings and exposes response/error details.” |
| Browser Fetch API | CSV download | “The report button fetches a file response and turns it into a browser download.” |
| Vite `^8.0.10` | Dev server, bundling, React/Tailwind plugins, dev proxy | “It supports fast iteration and a production frontend build.” |
| Node.js and npm | Run Vite and manage frontend packages | “Node is a tooling runtime here, not the FastAPI application's backend.” |
| Tailwind CSS `^4.2.4` | Utility styling and theme CSS | “Utilities help me compose consistent spacing, layout and colour.” |
| Leaflet `^1.9.4` | Browser map engine | “It draws map layers and handles zoom, bounds and interactions.” |
| react-leaflet `^5.0.0` | React bindings for Leaflet | “It lets components declare map layers and synchronise them with React data.” |
| GeoJSON | District polygons and feature properties | “It carries boundaries; the CSV carries the risk-related values joined to those boundaries.” |
| CARTO tiles / OpenStreetMap data | Background basemap referenced by the map | “The basemap supplies geographical context, while district overlays are our data.” |
| Recharts `^3.8.1` | React charts for distributions and resource/rain views | “It maps JavaScript arrays into reusable chart components.” |
| lucide-react `^1.11.0` | Interface icons | “It provides consistent SVG icons; it has no prediction role.” |
| ESLint and React plugins | Static JavaScript and hooks checks | “Lint checks catch certain code-quality mistakes; they do not prove domain correctness.” |
| Python | Backend and modelling language | “The data-processing and ML libraries are already in Python, so I avoid a second application backend language.” |
| FastAPI `0.115.0` | HTTP routes, request handling, generated API schema | “Typed request models and automatic API documentation simplify integration.” |
| Pydantic | Transitive request-model dependency used via BaseModel | “It parses and validates request structure and types; domain bounds still need explicit rules.” |
| Uvicorn `0.30.6` | ASGI server | “It accepts HTTP connections and runs the FastAPI app.” |
| pandas `2.2.3` | CSV, dataframe cleaning, filtering, summaries | “The dataset is small enough for straightforward in-memory analysis.” |
| NumPy `1.26.4` | Numeric operations, missing/finite checks, training noise | “It supplies efficient numerical primitives used directly and by the ML ecosystem.” |
| scikit-learn `1.5.2` | Pipeline, StandardScaler and train/test split | “It packages preprocessing and prediction together.” |
| XGBoost `2.1.1` | Gradient-boosted tree regressor | “It is a reasonable candidate for nonlinear patterns in structured features, subject to evaluation.” |
| joblib `1.4.2` | Save/load fitted pipeline | “It avoids retraining the model for every request.” |
| HTTPX `0.27.2` | Async weather and routing provider HTTP calls | “It supports awaited network requests with timeouts.” |
| asyncio | Background verification, concurrent bulk weather tasks | “It lets network-bound tasks wait concurrently.” |
| python-dotenv `1.0.1` | Load development environment configuration | “It separates runtime configuration from source code.” |
| CSV / JSON / pathlib / math / datetime | Standard-library data, path, distance and time helpers | “These handle exports, geometry files, paths, formulas and timestamps.” |
| PuLP `2.9.0` | Listed dependency, unused in active allocation code | “The current allocator is greedy; I have not implemented an LP model with PuLP.” |
| Git | Repository versioning | “I can use commit history to explain changes, subject to my actual workflow.” |
| Docker Compose / Render YAML | Deployment configuration files | “They express deployment intent. The referenced Dockerfile is absent in the inspected tree, so the deployment path is incomplete.” |

The React introduction describes UI composition through components; FastAPI documents its typed API and schema features. These explain the roles above, while actual usage is established by the repository files. [React quick start](https://react.dev/learn), [FastAPI features](https://fastapi.tiangolo.com/features/).

**Development dependencies in plain words:** `@vitejs/plugin-react` connects React transformation and refresh behaviour to Vite. `@tailwindcss/vite` connects Tailwind processing. `@eslint/js` supplies JavaScript lint configurations; `eslint-plugin-react-hooks` checks hook rules; `eslint-plugin-react-refresh` checks refresh-related component-export conventions; `globals` supplies recognised environment global names. `@types/react` and `@types/react-dom` provide type declarations for tooling and editor assistance; their presence does not mean the application itself was written in TypeScript. These packages help build or check the frontend and do not run the flood model.

### 4.1 Why this stack instead of another one?

**Say:** “React fits a dashboard with repeated panels, maps and interactive filters. FastAPI keeps the API in the same language as pandas and XGBoost, so I can call the model directly without a separate Node-to-Python service. Zustand is enough for shared state at this scale. Leaflet and GeoJSON fit district-level mapping. CSV is acceptable for a small, mostly read-only prototype, though I would add a database for operational updates.”

**Do not say:** “React is always fastest,” “FastAPI is automatically secure,” “XGBoost is always most accurate,” “MongoDB cannot handle geospatial data,” or “a library is used just because it appears in requirements.” Tie choices to this problem and measured evidence.

### 4.2 Learn these comparisons

| Comparison | Spoken answer |
|---|---|
| React versus plain JavaScript | “Plain JavaScript is enough for simpler pages. React helps organise interacting views as reusable components.” |
| Zustand versus Context | “Context distributes values; Zustand gives a dedicated shared store with actions and subscriptions. I chose a small store for this dashboard's cross-page state.” |
| Zustand versus Redux | “Redux offers a more prescriptive ecosystem. Zustand required less setup for this prototype; neither is automatically faster in every application.” |
| Axios versus fetch | “Both make HTTP requests. Axios supplies convenient shared defaults; fetch is built into the browser and works well for this download.” |
| FastAPI versus Express | “Both can serve APIs. Python was convenient because the preprocessing and model code were already Python.” |
| FastAPI versus Django | “Django has broader built-in application features. This prototype mainly needs API endpoints, so FastAPI fits the narrower service.” |
| XGBoost versus linear regression | “Linear regression is an important simple baseline. Boosted trees can model nonlinear interactions, but I need a fair evaluation before claiming improvement.” |
| XGBoost versus random forest | “A forest generally averages independently trained trees; boosting adds trees sequentially to improve the current prediction.” |
| CSV versus database | “CSV is simple for this fixed dataset. A database becomes valuable for concurrent updates, queries, histories and access control.” |
| Leaflet versus Google Maps | “Leaflet supports custom overlays without tying the dashboard to one hosted map API. Tile terms and operational requirements still matter.” |

## 5. React and JavaScript explained in simple words

### 5.1 The actual component structure

```text
main.jsx: StrictMode > BrowserRouter > App
App, before selection: StateSelector
App, after selection: TopBar + Sidebar + Routes
  /            DashboardPage: map, KPIs, panels
  /weather     WeatherPage
  /analytics   AnalyticsPage
  /resources   ResourcesPage
  /routing     RoutingPage
  /alerts      AlertsPage
  /reports     ReportsPage
Shared UI: FloodMap, charts, panels, AlertDetailModal
Shared data: useFloodStore
Reusable request logic: useAlertDetail
```

**Say:** “A component is a function that describes one piece of the screen. I split the application into pages, layout components, map components, charts and alert details. That lets me work on one responsibility at a time.”

### 5.2 Props, state and rendering

**Props** are values a parent passes into a component, such as `factors` passed into `PredictionExplanation`. **Local state** belongs to one component, such as a search query or selected alert. **Shared state** belongs in the Zustand store when several views need it. **Rendering** means React calls components to calculate what the UI should look like; it does not mean every DOM element is replaced.

**Say:** “I keep temporary UI choices local and shared district data in the store. I update state through setters rather than mutating it directly, so React can render from the new values.”

### 5.3 Hooks you actually use

| Hook | Simple meaning | Project example | Follow-up answer |
|---|---|---|---|
| useState | Remember a changing local value | Alert filter, acknowledged set, modal selection | “A setter schedules a render; I should not expect the current variable to change immediately in the same function.” |
| useEffect | Synchronise with something outside rendering | Initial state-list request; refresh interval | “The dependency array controls when it reruns; cleanup clears the interval.” |
| useMemo | Cache a calculated value between renders | District lookup, filtered lists, chart arrays | “It is an optimisation, not durable storage or a correctness guarantee.” |
| useCallback | Cache a function reference between renders | Map styling/matching callbacks, alert request function | “It can help dependency stability; it does not automatically stop child renders.” |
| Custom hook | Package reusable stateful logic | useAlertDetail | “It bundles fetch, loading, error and retry behaviour; each hook call still has its own local state.” |
| useFloodStore | Subscribe to shared external-store state | Selected state and dashboard results | “Components receive shared values and call store actions.” |

`useRef`, `useReducer` and `useContext` are useful React concepts, but are not used in the inspected source. A ref can hold a DOM reference or mutable value without triggering rendering. A reducer expresses state transitions through actions. Context distributes a value through a subtree. Do not claim those hooks were used here.

### 5.4 JavaScript concepts tied to this code

**Destructuring:** `const { districts } = useFloodStore()` extracts a field. **Spread:** `{ ...s.loading, dashboard: true }` creates an updated object. **Optional chaining:** `error?.response?.data` safely checks possibly missing objects. **Nullish coalescing:** `score ?? 0` substitutes only for null/undefined. **map/filter/sort:** transform, select and order district arrays. `sort()` mutates its array, so copy shared arrays before sorting them.

**async/await:** An async function returns a Promise. `await` pauses that function while a request completes and lets the event loop do other work. It does not make CPU-heavy code run in parallel. `try/catch/finally` handles success/failure/cleanup.

**Promise.all:** Coordinates multiple Promises. In `selectState`, it currently wraps only one dashboard request, so it does not provide meaningful parallelism there. `asyncio.gather` in Python is the analogous concurrent-wait mechanism for bulk weather tasks, not the same runtime.

**Controlled input:** The input value comes from React state and an event updates that state. **Stable keys:** A list item needs an identity that survives ordering changes; a stable district identifier is better than an array index.

### 5.5 What to improve in the frontend

Rapidly selecting state A then state B can allow A's slower response to overwrite B. Both dashboard and GeoJSON calls need cancellation or a latest-request identity check. `useAlertDetail` similarly lacks cancellation. Some store actions swallow errors and leave the UI with limited diagnostic feedback. Subscribing to the entire store can cause unnecessary renders. A forced GeoJSON key rebuild on selection can be expensive. These are opportunities to explain engineering judgement, not claims of completed fixes.

## 6. Backend and API fundamentals in this project

### 6.1 The building blocks

**FastAPI** is the Python web framework: it connects URL operations to Python functions. **Uvicorn** is the server running that framework. **ASGI** is the interface between server and application, supporting asynchronous application behaviour. **Pydantic BaseModel** defines the expected JSON body. **APIRouter** groups related operations. A **service** handles provider integration; a **domain module** handles business calculations.

**Say:** “The request enters Uvicorn, reaches FastAPI routing and request validation, then the handler reads the in-memory district data and calls the required domain or service functions. The resulting dictionary becomes a JSON response.”

### 6.2 Method, path, query, body and status

`GET /api/states/BIHAR/districts` contains a path parameter. `GET /api/weather/bulk?state=BIHAR` contains a query parameter. `POST /api/predict` accepts a JSON body. GET operations read representations; POST fits submitting a computation request. A route plus method is an endpoint operation, not every possible parameter value.

**Status codes:** 200 successful response; 404 missing district/state in handlers that raise it; 422 invalid request schema; 503 GeoJSON unavailable. The code has inconsistent missing-state behaviour: some routes return an empty result or plain text with status 200. Do not promise uniform error handling that is not implemented.

### 6.3 Startup and memory

`lifespan` loads CSV, model and GeoJSON before serving requests and schedules API-key verification as a background task. Dataframes, model, state lists and GeoJSON indexes live in module-level memory. Each server worker would have its own copies; this is not a shared database or distributed cache. There is no automatic CSV hot reload.

### 6.4 CORS and configuration

**Say:** “During development the frontend is on port 5173 and the backend is on port 8000. The Vite proxy forwards `/api` requests. CORS configures which browser origins may read cross-origin API responses. CORS is not authentication, and it does not stop a direct server-to-server request.”

Provider keys are read from environment variables, optionally loaded by python-dotenv. A development `.env` file is not encryption or a full secret-management system. Keep provider keys on the backend and do not put them in frontend bundles.

### 6.5 A request you can explain line by line

```json
{
  "state": "BIHAR",
  "district": "Patna",
  "current_rainfall_mm": 12.0,
  "forecast_24hr_rain_mm": 80.0,
  "use_live_weather": false
}
```

**Say:** “The route normalises the state and matches the district case-insensitively. If it finds a row, it builds the historical district dictionary, fills missing rainfall from simulation and calls the model function. The fixed feature list ensures the dataframe columns have the expected order. The response contains severity, risk level, advisory factors and recommendation. The `use_live_weather` field currently has no effect in this handler.”

Rainfall values are illustrative inputs, not a measured flood event or expected prediction output. The request schema accepts types, but lacks explicit nonnegative rainfall bounds and realistic upper limits.

## 7. All 16 domain endpoints and how to discuss them

| # | Method and actual mounted path | Input | What it does / limitation |
|---|---|---|---|
| 1 | GET `/api/states` | None | Sorted runtime source-state labels |
| 2 | GET `/api/states/{state_name}/districts` | State path | District attributes from cleaned data |
| 3 | GET `/api/states/{state_name}/summary` | State path | Historical aggregate statistics |
| 4 | GET `/api/weather/status` | None | Provider key/activity status, not per-value provenance |
| 5 | GET `/api/weather/bulk` | Required `state` query | Live-capable first-eight district weather, timeout and simulated fallbacks |
| 6 | GET `/api/weather/district/{district_name}` | District path, required lat/lon query | Current weather and forecast, live or fallback |
| 7 | POST `/api/predict` | PredictionRequest JSON | Real XGBoost inference with supplied or simulated rainfall |
| 8 | GET `/api/priority/{state_name}` | State path | Heuristic severity and weighted priority ranking |
| 9 | GET `/api/resources/{state_name}` | State path | Heuristic severity and greedy resource planning |
| 10 | POST `/api/route` | RouteRequest JSON | ORS driving-car route, or approximate fallback |
| 11 | GET `/api/alerts` | Required `state` query | Rule-generated alerts from simulated/adjusted inputs |
| 12 | GET `/api/geojson/{state_name}` | State path | State-filtered boundary FeatureCollection |
| 13 | GET `/api/geojson` | None | Entire loaded boundary collection |
| 14 | GET `/api/reports/csv` | Required `state` query | Generated 25-column CSV; known mapping issues |
| 15 | GET `/api/dashboard/{state_name}` | State path | Unified planning payload; heuristic, not model inference |
| 16 | GET `/api/alert-detail/{state_name}/{district_name}` | State and district paths | Heuristic alert drill-down and static water references |

Also registered manually: `GET /` for service information and `GET /health` returning `{"status":"ok"}`. Framework-generated OpenAPI and documentation routes are not counted as domain endpoints. The hand-written list returned by `/` is incomplete and has an outdated weather-path entry; use actual route registrations or OpenAPI for the inventory.

**Say if asked to list the APIs:** “There are state and district data APIs, weather APIs, prediction, priority and resource planning, routing, alerts, GeoJSON, dashboard aggregation, detail views and CSV export. I can show the exact method-and-path table; I count 16 domain operations.”

## 8. Machine learning: understand the entire 12-feature pipeline

### 8.1 What machine learning means here

**Say:** “I provide examples with input attributes and a known severity score. XGBoost learns a function from those attributes to the score. It is supervised regression because the target is a number. I then use thresholds to assign risk categories. The algorithm does not directly learn emergency dispatch policy.”

Gradient boosting adds trees in stages, updating the current predictor to reduce an objective. XGBoost adds efficient implementation and controls for tree complexity and sampling. It is not a neural network or a language model. [XGBoost model introduction](https://xgboost.readthedocs.io/en/stable/tutorials/model.html).

### 8.2 Every feature, in actual order

| # | Feature | Simple explanation and source | Interview caution |
|---|---|---|---|
| 1 | Monsoon_Normal_Rain_mm | Typical monsoon rainfall from CSV | Historical normal, not current rainfall |
| 2 | Annual_Normal_Rain_mm | Typical annual rainfall from CSV | Different time window from monsoon total |
| 3 | Flood_Freq_Per_Year | Historical flood frequency | Verify source period and definition |
| 4 | Pct_Flooded_Area | Historical affected-area percentage | Confirm percentage scale and provenance |
| 5 | Avg_Duration_Days | Historical event duration | Must be known at prediction time for the intended task |
| 6 | DFSI_Score | Dataset-provided index | Verify its definition and overlap with target; do not invent expansion |
| 7 | Population | District population | Exposure, not rainfall |
| 8 | Urban_Rural_Ratio | Dataset urban/rural measure | Confirm whether it is a ratio or fraction |
| 9 | current_rainfall_mm | Training uses monsoon daily average plus noise; inference uses request or simulation | Hour/day semantics differ across the code |
| 10 | forecast_24hr_rain_mm | Training uses 0.7 × historical maximum daily rain plus noise | Synthetic proxy, not observed historical forecasts |
| 11 | rainfall_anomaly_ratio | Rainfall divided by annual daily average | Must compare compatible accumulation windows |
| 12 | consecutive_rain_days | Training uses 5 × flood frequency; inference uses forecast/current ratio formula | Neither is an actual measured consecutive-day sequence |

**Say:** “Eight features come from district history and exposure, and four represent weather conditions or proxies. The current training weather features are synthetic. I would replace them with timestamped observed and forecast weather, align units, and make feature definitions identical between training and serving.”

### 8.3 Exact configuration you should remember

```text
Target: Severity_Score
Input to training: raw configured CSV, 816 rows in the checked file
Split: test_size=0.2, random_state=42 -> 652 train / 164 test rows
Pipeline: StandardScaler -> XGBRegressor
n_estimators=200       max_depth=6       learning_rate=0.05
subsample=0.8          colsample_bytree=0.8
random_state=42        verbosity=0
Evaluation implemented: pipeline.score on test data (R²)
Artefact: backend/models/flood_model.joblib
```

**Say:** “The model has up to 200 boosting stages, depth up to six, and a learning rate of 0.05. Row and feature subsampling are both 0.8. These are configured values, not the result of a documented hyperparameter search.”

StandardScaler learns mean and scale on the training partition inside the pipeline. For this tree model scaling is generally unnecessary. A pipeline is still helpful for packaging transformations and inference consistently. Missing-value medians are currently computed before splitting, so the pipeline does not eliminate all leakage in this implementation. Scikit-learn explains why learned preprocessing belongs inside the training split. [Common ML pitfalls](https://scikit-learn.org/stable/common_pitfalls.html).

### 8.4 Severity and advisory fields

```text
Clamp model output to [0, 10]
CRITICAL: score >= 8      HIGH: 6 <= score < 8
MEDIUM:   4 <= score < 6  LOW:  2 <= score < 4
MINIMAL:  score < 2
```

The inference response maps MINIMAL to LOW in `severity_class`, but retains MINIMAL in `risk_level`. The UI colour helpers use different cutoffs: 7, 5, 3 and 1. Alert rules have their own conditions, including high-flood at 6.5. Discuss these as inconsistent policies that should be unified or explicitly named.

```text
flood_probability = sigmoid((severity - 4.5) * 0.8)
sigmoid(x) = 1 / (1 + exp(-x))
confidence_score = min(0.95, 0.6 + severity * 0.04)
```

**Say:** “Those fields are hand-defined transformations of severity. They are not calibrated event probability or statistically estimated confidence. A higher severity does not by itself mean a prediction is more certain.”

### 8.5 The evaluation answer you should give

**Say:** “The training function calculates test R², but I do not have a verified saved result to quote. Before claiming forecasting performance I would deduplicate before the split, fit imputation only on training data, audit target construction, align weather features and evaluate on separate events or time periods. I would report MAE, RMSE and R² for severity, then precision, recall and false-negative rate for the decision thresholds.”

**Why this matters:** Raw duplicates can appear on both sides of the random split. DFSI and other historical outcome-like features may encode information used to construct severity. Synthetic weather does not establish temporal forecasting skill. Different day/hour semantics and consecutive-day formulas create train/serve skew. None of these concerns is resolved by a high random-split score.

## 9. Priority, resources, alerts, routing and maps

### 9.1 Dashboard severity formula

```text
anomaly = simulated_rain / max(annual_average_daily_rain, 0.01)
adjusted_severity = min(10,
  historical_severity * (0.7 + 0.3 * min(anomaly, 3)))
```

**Say:** “The dashboard multiplies historical severity by a rainfall-based factor, capped so the result stays at most ten. This is a transparent heuristic, independent from the XGBoost endpoint. Its current rainfall units and simulation assumptions need review.”

Example for practising arithmetic, not a real prediction: historical severity 5 and anomaly 2 gives `5 × (0.7 + 0.6) = 6.5`. Anomaly capped at 3 gives a maximum multiplier of 1.6 before the final score cap.

### 9.2 Weighted priority formula

```text
priority = 100 * (
  0.35 * min(severity/10, 1)
  + 0.25 * population/max_state_population
  + 0.20 * resource_gap_score
  + 0.12 * min(current_rain/200, 1)
  + 0.08 * min(flood_frequency/3, 1)
)
```

**Say:** “Severity has the largest weight, but priority also considers population, existing shortage, rainfall and historical frequency. The weights add to one. They are design choices, not parameters learned by XGBoost, and would need domain review.”

If normalised values are severity 0.8, population 0.5, gap 0.7, rain 0.25 and frequency 0.5, the score is `100 × (0.28 + 0.125 + 0.14 + 0.03 + 0.04) = 61.5`.

### 9.3 Resource planning in plain words

1. Estimate local available teams, boats, medical units, camps and helicopters from population and an urban factor.
2. Estimate requirements from impact population multiplied by severity/10 and resource-specific divisors.
3. Create a modelled state pool from summed available resources multiplied by 1.5.
4. Sort districts by predicted severity descending, not by the weighted priority score.
5. For each resource type, compute `gap = max(0, required - local_available)` and allocate `min(gap, remaining_pool)`.
6. Decrease the pool, calculate remaining shortfall, estimate transport and assign a planning status.

**Say:** “The allocator is greedy: it fills high-severity districts first until the modelled reserve is exhausted. It is easy to explain and fast for the dataset, but it cannot guarantee globally optimal allocation or fair minimum coverage.”

The pool is estimated, not a verified warehouse inventory. Counting local stock as locally available and also deriving a pooled reserve from the same stock can double-count capacity. A production design should distinguish deployable central reserves from committed local assets.

**Coverage definition:** In this code, `coverage_pct` counts districts with remaining gap below 50%, divided by all districts. It does not mean all needs are met or that this percentage of people is protected.

### 9.4 Alerts

Five rules check extreme severity (≥8), high severity (≥6.5), rainfall above 2.5 times a historical reference, resource gap ≥0.85, or frequency >1.5 combined with forecast >80 mm. A district may trigger several alerts. Alerts are sorted by level and have six-hour expiry metadata. They are generated on request rather than stored in a durable notification system.

**Say:** “The rules convert modelled conditions into understandable advisory messages. They do not automatically contact emergency services or dispatch teams. Acknowledgement is a frontend state change and is not persisted on the server.”

### 9.5 Routing and cost

Haversine calculates great-circle distance between two latitude/longitude points. The route-service fallback multiplies it by 1.35 and assumes 40 km/h. The allocation module separately uses a 1.3 multiplier. OpenRouteService can return a road-network route when configured, but the code does not supply live flood closures or a flood-avoidance layer.

```text
estimated_cost = distance_km * 10 + team_size * 500 + affected_population * 2
```

**Say:** “Distance, duration and cost are planning estimates with explicit assumptions. I would not call the straight-line fallback a usable road route or claim that a driving-car route is verified safe during flooding.”

### 9.6 Geographic data

GeoJSON stores geometry and feature properties. Leaflet draws it; react-leaflet exposes that drawing through React components. The map normalises names, tries explicit aliases, reverse aliases and finally partial matches. Unmatched features are shown in grey. Feature-name ambiguity can create incorrect matches; stable administrative codes would be safer. Leaflet documents per-feature styling and interaction through GeoJSON layers. [Leaflet GeoJSON guide](https://leafletjs.com/examples/geojson/).

GeoJSON positions use longitude then latitude. Leaflet latitude/longitude arrays typically use latitude then longitude. The routing provider receives longitude/latitude. Swapping those orders is a common source of invalid placement.

The preprocessing script skips points to simplify rings. It is not a full topology-preserving Douglas–Peucker implementation despite a comment comparing it to that algorithm. A production map should validate resulting polygons and retain the required basemap attribution; the main map currently disables the visible attribution control.

## 10. Interview question bank: 160 answers and answered follow-ups

Start with Q001–Q020, Q061–Q090 and Q141–Q160. Then work through the remaining topics. Each **Say** is a suggested spoken answer grounded in this repository or explicitly phrased as a proposal. Personal contribution and personal history still require your confirmation.

### Project, ownership and resume: Q001–Q010

### Q001. Explain your project.

**Say:** “It is a flood-risk and disaster-relief planning dashboard. An operator can select a state, inspect district severity, view alerts, compare estimated resources and request route estimates. React handles the interface and FastAPI handles data and decisions. I also have a dedicated XGBoost severity-prediction endpoint. It is a prototype with simulated and estimated paths, rather than a validated emergency-response service.”

**Cross-question — Who uses it?** “The intended users are response planners and dashboard operators. I do not claim actual agency adoption without evidence.”

### Q002. What problem does it solve?

**Say:** “It brings risk and response information into one workflow. A district's rainfall or severity alone does not show how exposed its population is or what resources may be missing. The dashboard lets an operator inspect those dimensions together and compare districts, which supports planning and further investigation.”

**Cross-question — How did you measure usefulness?** “The repository demonstrates the workflow. A real effectiveness claim would need user studies or operational evaluation; I have not established that from the available evidence.”

### Q003. What did you personally do?

**Say:** “My owned work was [actual modules]. A concrete example is [actual function or screen]: it takes [input], performs [transformation] and returns [output]. I verified it through [actual check]. I can open the file and trace the request. Other parts were [team or reused work].”

**Cross-question — Why not just say you did everything?** “I want my contribution to be precise. I can explain the whole architecture while distinguishing implementation ownership.”

### Q004. Is it a full-stack project?

**Say:** “Yes. The browser interface, API integration and Python backend are present, along with data-processing and model code. The current storage is file-based and in-memory rather than a database. Full-stack here means I connect frontend interaction to backend behaviour; it does not imply every production feature is complete.”

**Cross-question — Where is the database layer?** “There is no database service in this version. The backend loads CSV and GeoJSON and keeps them in memory.”

### Q005. How do you justify 816 records?

**Say:** “816 is the raw row count of the unified CSV. The runtime loader normalises district and state names, then removes duplicate district/state entries by keeping the row with the highest population. That produces 732 unique entries. I distinguish raw input size from the number of cleaned operational records.”

**Cross-question — Is keeping the highest population always right?** “No. It is a deterministic prototype rule; a production merge should consider source date, authority and conflicting values.”

### Q006. How can you say 37 states?

**Say:** “I should say 37 source state/UT labels. The dataset includes union territories and legacy administrative labels, so that count is not a claim about the current number of Indian states. I would update the resume wording and maintain an administrative-code mapping for a production dataset.”

**Cross-question — Did you verify every boundary is current?** “No. Geographic coverage and administrative vintage require separate validation of the CSV and GeoJSON.”

### Q007. Where are the 17 endpoints on your resume?

**Say:** “The current source registers 16 domain API endpoints. It also registers service information and health routes, giving 18 manually defined routes in total. The resume count needs correction; I can show the route inventory rather than defend an inconsistent number.”

**Cross-question — Are Swagger routes included?** “No. Documentation and schema routes are generated by the framework and I exclude them from the domain API count.”

### Q008. What is the main achievement?

**Say:** “The main achievement is an end-to-end planning workflow connecting district data, maps, ranking, resources and reports through a React interface and a modular Python API. The ML pipeline is another concrete component. I would describe those implemented capabilities rather than invent a production impact or accuracy improvement.”

**Cross-question — Give a numerical result.** “The verifiable numbers are 816 source records, 732 cleaned entries, 12 model features and 16 domain endpoints.”

### Q009. What is unique about the project?

**Say:** “The useful aspect is combining district risk information with estimated response needs and geography in one interface. I am not claiming a new flood-science algorithm. The engineering work is integrating those pieces and making their inputs and outputs understandable.”

**Cross-question — How is it different from a weather app?** “It adds district vulnerability, prioritisation and resource-planning views, while a weather app primarily reports weather conditions.”

### Q010. What would you improve first?

**Say:** “I would first make scoring consistent across dashboard, detail and export, and show source and timestamp for each result. I would align rainfall units and training/serving features, then evaluate on independent events. After that I would add persistent operational data, access control and deployment checks.”

**Cross-question — Why not add more features first?** “An operator must be able to understand and trust the meaning of existing results before relying on a larger feature set.”

### Architecture and design: Q011–Q020

### Q011. Walk me through the architecture.

**Say:** “React renders pages and uses Zustand for shared data. Axios calls FastAPI. The backend reads a cleaned in-memory dataframe, uses domain modules for priorities, allocation and alerts, and serves boundary data for the map. The model is loaded from joblib for the prediction endpoint. Separate service modules integrate OpenWeather and OpenRouteService.”

**Cross-question — Is there a microservice architecture?** “No. This is a modular single backend with a separate browser frontend.”

### Q012. What happens when I select Bihar?

**Say:** “The store sets Bihar as selected, clears old dashboard fields and requests its unified dashboard endpoint. The handler filters the dataframe, computes district planning values, then returns summaries, priorities, resources and alerts. The store updates those fields and separately fetches Bihar GeoJSON. React renders the consuming panels and map.”

**Cross-question — Does that call XGBoost?** “No. This dashboard handler uses a historical-severity formula with simulated rainfall.”

### Q013. Why have a unified dashboard endpoint?

**Say:** “It reduces browser coordination and lets the main views receive related results from one calculation pass. It also avoids repeating the same district lookup for several first-load calls. The tradeoff is a larger response and more responsibilities in one request.”

**Cross-question — Is it a perfect snapshot?** “It is more internally coordinated for those returned fields, but detail and export still recompute independently and can disagree.”

### Q014. Why fetch GeoJSON separately?

**Say:** “Boundary data can be much larger than summary data and changes less frequently. Fetching it separately lets the dashboard values arrive independently and supports future caching. In this version the backend keeps it in memory, but the client action does not implement a full persistent cache or conditional request policy.”

**Cross-question — What caching would you add?** “ETags or versioned immutable boundary assets, with appropriate HTTP cache headers.”

### Q015. Why separate routers, services and models?

**Say:** “Routers handle the HTTP contract, services handle external providers, and domain modules implement prediction or planning calculations. This makes a provider change less likely to affect a UI contract and makes calculations easier to inspect. Some duplication remains across routers and should be extracted into shared functions.”

**Cross-question — Give a duplication example.** “Several routes independently simulate weather and adjust historical severity.”

### Q016. Is this MVC?

**Say:** “It separates presentation, request handlers and domain logic, but I would describe the actual folders rather than claim strict MVC. React is the presentation layer; FastAPI routers act as HTTP handlers; the Python model and service modules hold computation and integration code.”

**Cross-question — What does model mean here?** “It can mean a trained ML model, a request schema or a domain object, so I specify which meaning I intend.”

### Q017. What happens when the backend starts?

**Say:** “The lifespan function loads district data, the saved model and district boundaries before serving. It also starts a background weather-key verification task. This avoids reading the CSV and model from disk on every request, but the process needs memory for those objects and every worker would load its own copy.”

**Cross-question — What if the saved model is missing?** “The current loader trains it at startup. I would replace that with an explicit model-build step for deployment.”

### Q018. Where does state live?

**Say:** “Local React state holds temporary screen choices. Zustand holds shared frontend data such as selection and dashboard results. Backend module globals hold the dataframe, model and GeoJSON indexes. These are separate copies with different lifetimes. Neither a browser refresh nor a backend restart should be confused with durable operational storage.”

**Cross-question — Does Zustand survive refresh?** “This store does not use persistence middleware, so the shared selection resets.”

### Q019. What is the difference between frontend and backend routing?

**Say:** “React Router chooses which screen the browser renders, such as `/analytics`. FastAPI chooses the Python function for an API method and path, such as `GET /api/states`. Client navigation does not itself perform backend authorisation or calculate domain results.”

**Cross-question — What happens on a direct production page refresh?** “The host should return the SPA entry document for valid client routes while forwarding `/api` separately.”

### Q020. Why not use one language for everything?

**Say:** “JavaScript is the natural browser language, and Python makes pandas and XGBoost straightforward to use in the backend. FastAPI lets me call those Python functions directly. A Node backend could work too, but it would require a deliberate integration strategy for the Python pipeline or a different inference runtime.”

**Cross-question — Is two-language architecture always better?** “No. Team skills, deployment needs and existing libraries determine the tradeoff.”

### React components and hooks: Q021–Q030

### Q021. What is React and how did you use it?

**Say:** “React is a UI library that lets me express the interface as components driven by data. I used page components for dashboard, weather, analytics, resources, routing, alerts and reports, then shared components for layout, charts and map interactions.”

**Cross-question — Why components?** “They give each part a clear responsibility and let related screens reuse the same behaviour or visual structure.”

### Q022. What is JSX?

**Say:** “JSX is syntax for writing UI structure inside JavaScript. A component returns JSX that React uses to describe the screen. It looks like HTML, but it supports JavaScript expressions in braces and uses conventions such as `className`.”

**Cross-question — Does the browser execute JSX directly?** “No. The frontend toolchain transforms it into JavaScript the browser can execute.”

### Q023. What is the difference between props and state?

**Say:** “Props are inputs supplied by a parent. State is a component's remembered changing data. For example, explanation factors arrive as props, while an alert filter is local state. Data needed by many unrelated views belongs in the shared store.”

**Cross-question — Can a child change a prop directly?** “It should ask the owner to update state through a callback or action, rather than mutate the supplied data.”

### Q024. Explain useState with a project example.

**Say:** “`AlertsPage` uses state for the filter, acknowledged IDs and selected alert. Changing a filter through its setter tells React to render the page with the new selection. I should create a new Set or object for an update rather than mutate the existing state.”

**Cross-question — Why use a functional updater?** “When the next value depends on the previous value, it uses the latest queued state safely.”

### Q025. Explain useEffect with a project example.

**Say:** “The app uses an effect to fetch the state list and another to manage a ten-minute refresh interval. The interval effect depends on the selected state and returns cleanup to clear the old timer. Effects synchronise the rendered component with external work.”

**Cross-question — Why cleanup?** “Without it, changing selections or unmounting could leave timers running and trigger duplicate requests.”

### Q026. What is a dependency array?

**Say:** “It tells React which reactive values the effect uses. When one changes, the effect is resynchronised. An empty array represents no changing component dependencies, while omitting the array runs the effect after each committed render.”

**Cross-question — Does an empty array guarantee one execution?** “No. Development StrictMode can run an extra setup/cleanup cycle, and remounts create a new component lifetime.”

### Q027. Why use useMemo?

**Say:** “I use it for derived values such as district lookups, filtered lists and chart data, so unchanged dependencies can reuse a previous calculation. It is useful when calculation or reference stability matters. It is not a substitute for a data cache or a reason to memoise every expression.”

**Cross-question — Is the boolean canFetch worth memoising?** “Probably not for calculation cost. That expression is trivial; I would simplify unless there is a specific measured reason.”

### Q028. Why use useCallback?

**Say:** “Map matching, styling and detail-fetch functions use callbacks whose references depend on selected values. `useCallback` can keep a function reference stable until those dependencies change. It helps some hook and component interactions, but does not make the function's work faster by itself.”

**Cross-question — Does it stop all child renders?** “No. Child props, state, context and memoisation determine rendering behaviour.”

### Q029. What is your custom hook?

**Say:** “`useAlertDetail` accepts state and district names and manages the detail request, loading, error and retry state. The modal can focus on displaying the result rather than repeating request logic. I would add cancellation or a request identity check to prevent stale responses.”

**Cross-question — Is it a shared cache?** “No. Its data is local to each hook invocation.”

### Q030. What is StrictMode doing?

**Say:** “The app wraps the component tree in StrictMode to enable development checks that reveal unsafe assumptions about rendering and effects. That can expose missing cleanup. I would make effects safe to set up and clean up rather than remove the checks to hide a duplicate development request.”

**Cross-question — Does it intentionally double requests in production?** “No. The extra development checks are not the normal production behaviour.”

### State, JavaScript and frontend integration: Q031–Q040

### Q031. Why did you use Zustand?

**Say:** “Selection, district records, priorities and resources are needed on several pages. Zustand gives me a small shared store with values and actions, so I do not pass the same props through the entire layout. The current store also centralises most HTTP requests.”

**Cross-question — What is the downside?** “Broad subscriptions and unrelated fields can cause unnecessary renders or make state transitions harder to reason about.”

### Q032. What is prop drilling?

**Say:** “It is passing a value through intermediate components that only forward it to a deeper child. For a selected state used across sidebar, map and pages, a shared store avoids that repeated forwarding. I still use normal props for tightly related parent-child data.”

**Cross-question — Why not make everything global?** “Temporary component concerns such as a search box or open modal are easier to reason about locally.”

### Q033. How does React update the screen?

**Say:** “A state or store update causes subscribed components to render a new UI description. React reconciles that with the previous output and commits necessary DOM changes. I avoid saying it rebuilds the entire actual DOM on every state update.”

**Cross-question — What is reconciliation?** “It is the process of matching old and new rendered elements so React can preserve or update the appropriate nodes and state.”

### Q034. Why do lists need keys?

**Say:** “A key identifies an item across renders, particularly when a list is filtered or sorted. The identity should come from the data. An array index can refer to a different district after sorting, which can cause the wrong component state to be preserved.”

**Cross-question — Is district name globally unique?** “Not necessarily. A stable administrative ID, or at least a state-plus-district composite, is safer.”

### Q035. Explain async/await.

**Say:** “An async function returns a Promise. Await lets that function continue after an asynchronous result arrives while other event-loop work can proceed. I use it to request API data and update loading state around the response.”

**Cross-question — Does it make sorting a large array nonblocking?** “No. CPU work still occupies the JavaScript thread unless I restructure it or use a worker.”

### Q036. What does Promise.all do in your store?

**Say:** “It waits for the supplied promises and rejects if one rejects. In `selectState` it currently contains just the dashboard request, so that wrapper adds no real parallel-request benefit. GeoJSON is requested afterwards in a separate action.”

**Cross-question — When would allSettled help?** “When independent requests should each produce an outcome even if another request fails.”

### Q037. How do you handle loading and errors?

**Say:** “The store uses loading flags and an error field, and the alert-detail hook uses local loading/error/retry state. Components can show progress or a retry action. Some store actions currently catch errors without recording useful details, so error handling should be made consistent.”

**Cross-question — What should users see?** “An actionable message about the failed operation and whether previous results are stale, without leaking provider keys or internal traces.”

### Q038. What happens if I switch states quickly?

**Say:** “The current code has a race: an older response can arrive after a newer selection and overwrite the displayed data. I would cancel prior requests or compare the response's request ID with the latest active selection before committing dashboard and GeoJSON updates.”

**Cross-question — Is hiding the button sufficient?** “No. It may reduce interaction but does not address all overlapping requests or background refreshes.”

### Q039. What are controlled inputs?

**Say:** “A controlled input gets its current value from React state and updates it through an event handler. That makes form behaviour explicit. The routing page keeps selections such as team size and vehicle type in component state before submitting the request.”

**Cross-question — Where should validation happen?** “Both client-side for feedback and server-side for enforcement; client checks can be bypassed.”

### Q040. Does the frontend call the XGBoost endpoint automatically?

**Say:** “The main shared store's state-selection flow calls the dashboard endpoint, which uses heuristic severity. I do not see an automatic `/predict` call in that flow. I would demonstrate the model endpoint separately through its API contract, and avoid saying every dashboard number is an XGBoost output.”

**Cross-question — How would you integrate it?** “I would introduce a shared scoring service, batch district inference, and return explicit model version and input-source metadata.”

### Python, FastAPI and HTTP: Q041–Q050

### Q041. What is FastAPI?

**Say:** “FastAPI is the Python framework that exposes the project functions as HTTP APIs. I use routers for separate features and Pydantic models for structured request bodies. It also generates an OpenAPI schema and interactive documentation, which helps inspect requests and responses.”

**Cross-question — Why not just use Python functions?** “The functions perform computation, but an HTTP framework lets the browser call them over the network with defined contracts.”

### Q042. What is Uvicorn?

**Say:** “Uvicorn is the ASGI server that runs the FastAPI application. The command `uvicorn app:app --reload --port 8000` loads the `app` object from the `app` module. Reload is useful while developing, but I would use an appropriate production process setup when hosting.”

**Cross-question — Is Uvicorn the business framework?** “No. It handles the server interface; FastAPI defines the application routing and request handling.”

### Q043. What does Pydantic validate?

**Say:** “It validates and parses the declared request structure and types. For example, `PredictionRequest` requires state and district strings and accepts optional rainfall numbers. The current models do not express every domain rule, such as nonnegative rainfall or valid latitude ranges.”

**Cross-question — How would you add bounds?** “I would declare appropriate field constraints and test invalid, missing and extreme values at the API boundary.”

### Q044. What is an APIRouter?

**Say:** “It groups related API operations with a prefix and tags. For example, the weather router uses `/api/weather`, while several other routers use `/api`. The main app registers these routers, creating the final mounted paths.”

**Cross-question — Why count mounted paths?** “A decorator path alone can omit its router prefix. The actual endpoint is the combined method and mounted path.”

### Q045. What is REST?

**Say:** “REST is an architectural style for resource-oriented network interfaces. This project uses JSON over HTTP with clear GET and POST operations. I would call the APIs REST-style rather than claim the prototype demonstrates every formal REST constraint.”

**Cross-question — Why POST for prediction?** “The input is a structured computation request, so a JSON body is convenient and avoids putting all feature-related inputs in a URL.”

### Q046. What is the difference between 401 and 403?

**Say:** “401 means authentication is missing or invalid. 403 means the caller is not allowed to perform the operation. The current project has no user authentication layer, so these are concepts I would apply when adding protected operations.”

**Cross-question — Does a missing district return 401?** “No. That is a resource lookup failure, typically 404.”

### Q047. Explain CORS.

**Say:** “CORS is a browser mechanism controlling which origins can read cross-origin responses. The backend loads allowed origins from configuration. The local Vite proxy also lets browser `/api` requests go through the frontend dev origin.”

**Cross-question — Does CORS secure an endpoint from curl?** “No. Server-side authentication and authorisation must enforce access independently of browser CORS behaviour.”

### Q048. Does async def make an endpoint fast?

**Say:** “It helps when the handler awaits nonblocking I/O such as HTTPX requests. CPU-bound dataframe loops or model inference still use CPU time and can block the event loop when run directly in an async handler. I would profile and move expensive work to an appropriate thread, process or job architecture.”

**Cross-question — Are all endpoints asynchronous?** “No. This code includes both normal and async functions.”

### Q049. How are external calls protected from hanging?

**Say:** “HTTPX clients have explicit timeouts. The bulk weather router also wraps concurrent current and forecast calls in a three-second combined timeout and falls back if needed. The main browser Axios client has a fifteen-second default, with some operation-specific overrides.”

**Cross-question — Does a timeout prove failure at the provider?** “No. It means this caller stopped waiting; a retry policy must consider whether the operation is safe to repeat.”

### Q050. What is dependency injection and did you use it?

**Say:** “Dependency injection supplies a function's collaborators through defined inputs or framework hooks rather than hiding all construction inside it. FastAPI supports dependencies, but this project mainly imports module-level data and functions rather than using a formal `Depends` architecture.”

**Cross-question — Where would it help?** “Supplying a data repository, authenticated user or provider client would improve replacement and testing.”

### Data processing and quality: Q051–Q060

### Q051. What does pandas do here?

**Say:** “It reads the CSV into a dataframe, normalises and filters district records, fills missing numerical values and computes state summaries. It is convenient for this small tabular dataset and the model's feature matrix.”

**Cross-question — Is pandas a database?** “No. It is an in-process analysis library and does not give me durable transactions or shared multi-user storage.”

### Q052. What does NumPy do here?

**Say:** “NumPy provides numeric arrays and operations used by the data and modelling libraries. The code uses it for numeric dtype selection, NaN/infinity checks and Gaussian noise during preparation. It helps keep numerical operations consistent.”

**Cross-question — Why check infinity as well as NaN?** “An infinite number can also make model inputs or JSON responses invalid, especially after division.”

### Q053. Explain your cleaning pipeline.

**Say:** “At runtime I strip and uppercase state labels, remove asterisks and surrounding space from district names, apply the implemented coordinate checks, remove duplicate district/state rows and fill numerical missing values with medians. I then cache the sorted state list. This is useful cleaning, but not a complete provenance or geographical validation process.”

**Cross-question — Are district names uppercased too?** “Not by the basic runtime cleaner; matching logic normalises case separately.”

### Q054. How are duplicates removed?

**Say:** “The loader sorts by district, state and descending population, then drops duplicates on district and state. It retains one row for each pair. The inspected input loses 84 extra rows, going from 816 to 732 entries.”

**Cross-question — Does training use the same cleaned data?** “No. The training function reads the raw CSV directly, so that inconsistency is an evaluation concern.”

### Q055. Why use median imputation?

**Say:** “The median is a simple fill value that is less affected by large outliers than the mean. It lets the prototype continue when some numeric entries are missing. However, a missing value may have domain meaning, so I would track missingness and validate feature-specific choices.”

**Cross-question — Where should the training median be learned?** “Only on the training partition, then reused for validation and inference.”

### Q056. How do you validate coordinates?

**Say:** “The current runtime code checks longitude for missing or out-of-range values, attempts a few manual corrections and drops rows still failing that check. It does not comprehensively validate latitude or whether a point lies in its district. I would add those checks and review manual corrections against an authoritative source.”

**Cross-question — Is longitude within 180 enough?** “No. It can be numerically valid and still point to the wrong place.”

### Q057. What is your data source?

**Say:** “The application uses the unified CSV and district GeoJSON stored in this repository. To make an external-source claim, I need the original dataset documentation, release date, licence and transformation history. I would show those rather than assume that a filename establishes official provenance.”

**Cross-question — What does DFSI mean?** “It is a dataset-provided score used as a feature. I would verify its exact expansion and formula from the source documentation.”

### Q058. What is the difference between population and impact population?

**Say:** “Population is the total district population field. Impact population is a separate dataset measure intended to represent exposure or impact, whose original definition needs confirmation. Some runtime dictionaries cap it at total population to avoid impossible single-snapshot exposure values.”

**Cross-question — Could an original impact figure exceed population legitimately?** “Possibly if it sums repeated events. That is why source semantics matter before changing or presenting it as current exposure.”

### Q059. How do you join CSV and GeoJSON data?

**Say:** “The map builds a lookup from normalised district names, then tries direct names, known aliases, reverse aliases and finally partial matches against GeoJSON properties. A match provides the severity and population attributes for that polygon. Unmatched polygons are grey.”

**Cross-question — Is partial matching reliable?** “It can confuse similarly named districts. I would replace it with reviewed stable administrative IDs.”

### Q060. Is the dataset large enough for this project?

**Say:** “It is enough to demonstrate the interface and API workflow. It is small for proving a general flood predictor, particularly with duplicates and synthetic weather. The number of independent flood events, timestamps, regions and target quality matters more than the raw row count.”

**Cross-question — Would adding noisy copies solve it?** “No. Synthetic perturbations do not create independent real-world observations.”

### ML fundamentals and feature engineering: Q061–Q070

### Q061. What exactly does your model predict?

**Say:** “The XGBRegressor predicts `Severity_Score`, a continuous dataset target. The code clamps the result to zero through ten, then maps it to risk bands. It does not directly predict river height, exact flood arrival time or a scientifically calibrated flood probability.”

**Cross-question — Is it regression or classification?** “Regression first, followed by deterministic classification thresholds.”

### Q062. Explain XGBoost in simple words.

**Say:** “It combines many decision trees. Each stage adds a tree that improves the current prediction according to an optimisation objective. Small contributions from multiple trees can capture nonlinear relationships. Complexity controls and sampling help manage overfitting, but they do not replace good validation.”

**Cross-question — Does each tree predict the final score alone?** “No. The final result combines the stages with their learning-rate-scaled contributions.”

### Q063. Why choose XGBoost?

**Say:** “The inputs are structured numerical district attributes, where boosted trees are a reasonable candidate. They can model interactions without requiring a deep network. I would still compare against a mean predictor, linear regression and other tree models on the same leakage-safe split before claiming it is the best choice.”

**Cross-question — Did you perform that comparison?** “The inspected training script does not contain a baseline comparison report.”

### Q064. What are the 12 features?

**Say:** “They are monsoon normal rain, annual normal rain, flood frequency, flooded-area percentage, average duration, DFSI, population, urban/rural ratio, current rain, 24-hour forecast rain, rainfall anomaly and consecutive-rain-day proxy. The first eight are district attributes and the last four represent weather or constructed proxies.”

**Cross-question — Which is the most important?** “I would need measured feature importance or an appropriate analysis; I should not guess from the list.”

### Q065. How are weather features created for training?

**Say:** “Current rainfall starts from historical monsoon daily average. Forecast rainfall is 70% of historical maximum daily rain. Anomaly is derived from the annual daily average, and consecutive days is five times flood frequency. Gaussian multiplicative noise is applied to three weather columns. These are synthetic proxies, not historical observed forecast records.”

**Cross-question — Why is that a limitation?** “The model may learn the construction rules rather than generalise to real evolving weather.”

### Q066. What is rainfall anomaly?

**Say:** “It compares rainfall with a normal reference. In the prediction function it is current rainfall divided by annual average daily rainfall. A ratio above one indicates more rainfall than that reference only if the units and accumulation windows match.”

**Cross-question — Do they match in this code?** “Not consistently. Some current fields are named hourly while reference values are daily, so I would fix that before interpreting the ratio physically.”

### Q067. How do you calculate consecutive rain days?

**Say:** “The current implementation does not calculate a real consecutive-day sequence. Training uses flood frequency times five. Inference derives an integer from forecast divided by current rainfall. I would replace both with a consistently defined rolling count from timestamped daily rainfall.”

**Cross-question — Why not defend it as feature engineering?** “A proxy is allowed if labelled and validated, but its name should not imply an observation it does not measure.”

### Q068. Why use StandardScaler?

**Say:** “It is included in the pipeline to transform inputs consistently. It standardises each feature using training means and scales. For tree splits it is usually unnecessary, so I would evaluate removing it and keep only preprocessing that has a clear role.”

**Cross-question — Does scaling population fix exposure bias?** “No. Numerical scaling and the model's policy or dataset biases are different issues.”

### Q069. Why put transformations in a pipeline?

**Say:** “A pipeline packages fitted preprocessing and the estimator into one object. At inference the same fitted scaler is applied before prediction, and joblib saves both together. It reduces inconsistent preprocessing, but this implementation still computes imputation before the split, which needs correction.”

**Cross-question — Does a pipeline automatically prevent leakage?** “Only for the learned transformations actually fitted inside it on the training split.”

### Q070. What happens during inference?

**Say:** “The handler looks up district history and selects rainfall inputs. The predictor derives the remaining features and creates a one-row dataframe in the fixed feature order. The saved pipeline predicts severity, clamps it, and attaches risk bands, historical delta, heuristic advisory fields and a recommendation.”

**Cross-question — Does inference retrain the model?** “Normally no. Retraining only occurs through the current load path if no saved model exists.”

### Model settings and evaluation: Q071–Q080

### Q071. Explain your hyperparameters.

**Say:** “There are 200 boosting stages, maximum depth six and learning rate 0.05. Each stage samples 80% of rows and 80% of features under the configured sampling controls. These affect capacity, randomness and how strongly each new tree changes the prediction.”

**Cross-question — Why those exact numbers?** “They are configured starting choices; there is no documented tuning experiment in this script to justify them as optimal.”

### Q072. What is overfitting?

**Say:** “It is fitting patterns specific to training examples so performance does not transfer to independent data. A deep, flexible model on a small, duplicated dataset is vulnerable. I would monitor train-versus-validation behaviour, use appropriate complexity controls and test on independent districts or flood events.”

**Cross-question — Is lower training error always good?** “Only if the model also performs well on a relevant independent evaluation.”

### Q073. What is your train/test split?

**Say:** “The script uses a random 80/20 split with seed 42. On the checked 816-row input that is 652 training and 164 test rows. It splits the raw prepared rows rather than the deduplicated runtime dataset.”

**Cross-question — Why can that be misleading?** “Duplicate or highly related rows may land in both partitions, making the test set less independent.”

### Q074. Is the training fully reproducible?

**Say:** “Not yet. The split and XGBoost use seed 42, but the Gaussian feature noise uses NumPy randomness without an explicit seed. Results can differ between training runs. I would also record input and code versions, dependencies, feature definitions and the fitted artefact identity.”

**Cross-question — Is setting one global seed enough?** “It is a start, but reproducibility also depends on the data, environment and training operations.”

### Q075. What accuracy did you achieve?

**Say:** “For regression I would report metrics such as MAE, RMSE and R² rather than a generic accuracy percentage. The training function prints test R², but I do not have a verified saved evaluation report to quote. I prefer to state that limitation and show the evaluation method.”

**Cross-question — Can you say 95% because confidence is 0.95?** “No. That response field is heuristic and is unrelated to measured predictive accuracy.”

### Q076. What is R²?

**Say:** “R² compares squared prediction error with the error of predicting the test target mean. One is perfect on that set, zero is equivalent to that baseline and negative values are possible when predictions are worse. It is not a percentage of flood events correctly detected.”

**Cross-question — Can high R² still be misleading?** “Yes, especially with leakage, related train/test rows or a target that does not match the deployment task.”

### Q077. Explain MAE and RMSE.

**Say:** “MAE is the average absolute severity-score error, so it is easy to interpret in score units. RMSE takes the square root of mean squared error and penalises large mistakes more strongly. I would report both and inspect performance in high-severity cases.”

**Cross-question — Which matters most?** “It depends on decision costs; missing critical cases deserves explicit analysis beyond one average metric.”

### Q078. What leakage risks do you see?

**Say:** “Medians are learned before the split, duplicates remain during training, and some historical features may overlap with how the severity target was constructed. I would audit source formulas and what information is available at the intended prediction time. Leakage is a risk to investigate, not something fixed merely by using seed 42.”

**Cross-question — How would you prevent duplicate leakage?** “Deduplicate or group related records before partitioning and keep those groups on one side.”

### Q079. How would you evaluate a real flood forecast?

**Say:** “I would build timestamped prediction cases with information available at issuance time and observed future outcomes. I would use held-out time periods or events, assess spatial transfer when needed, and compare baselines. I would report severity error and operational threshold metrics, with uncertainty and breakdowns across regions.”

**Cross-question — Why not only a random split?** “It may mix the same event or closely related districts across training and evaluation.”

### Q080. What is train-serving skew?

**Say:** “It means inputs at serving time differ in definition or processing from the inputs used for training. This project uses different consecutive-rain-day formulas and inconsistent weather time windows. I would centralise feature construction, validate units and test the same feature contract for historical and live cases.”

**Cross-question — Will more trees fix it?** “No. The feature semantics need to be corrected first.”

### Predictions, uncertainty and explanations: Q081–Q090

### Q081. How does severity become a risk category?

**Say:** “The backend uses score thresholds: critical at eight, high at six, medium at four, low at two and minimal below two. These are manually configured rules after regression. They should be reviewed against the intended operational meaning and cost of mistakes.”

**Cross-question — Are all screens consistent?** “No. The map colour utilities and some alert rules use other cutoffs, which is a current limitation.”

### Q082. What is flood_probability in the response?

**Say:** “It is a sigmoid transformation of severity around a midpoint of 4.5, with a slope factor of 0.8. It produces a number between zero and one, but it has not been calibrated against observed flood outcomes. I would present it as a risk indicator or rename it until validation supports probability language.”

**Cross-question — Why does the range not prove probability?** “Any formula can output zero to one; calibration requires agreement with real event frequencies.”

### Q083. How do you compute confidence?

**Say:** “The current field is a fixed function of severity, `min(0.95, 0.6 + severity*0.04)`. It does not measure prediction uncertainty. A high-severity input can still be unfamiliar or uncertain. I would replace or remove that field rather than describe it as statistical confidence.”

**Cross-question — What could estimate uncertainty?** “Depending on the task, validated prediction intervals, ensembles or conformal methods could be investigated.”

### Q084. Are the prediction explanations SHAP explanations?

**Say:** “No. The code creates readable statements from rainfall, historical frequency, flooded-area percentage, severity, gap and forecast thresholds. Those are rule-based descriptions, not measured feature contributions from the fitted model.”

**Cross-question — Why does the detail text say XGBoost?** “That text is misleading because the detail handler uses a heuristic score. I would correct the wording and attach actual scoring-source metadata.”

### Q085. Does a contributing factor establish causation?

**Say:** “No. A model can find predictive associations, and this project's explanation rules describe selected input conditions. Neither proves that a factor caused a specific flood or the model's numerical prediction. I would use careful language such as associated risk indicator.”

**Cross-question — Is population a flood cause?** “It represents exposure in this context, not the physical mechanism causing rainfall or inundation.”

### Q086. Why clamp predictions to zero through ten?

**Say:** “The interface expects a bounded severity scale, so clamping prevents outputs outside that display range. It is an output constraint, not proof that the model is accurate or that the scale is scientifically valid. I would inspect out-of-range raw predictions during evaluation.”

**Cross-question — Can clamping hide a problem?** “Yes. It can mask poor extrapolation, which is why diagnostics should retain raw predictions.”

### Q087. Why do dashboard and prediction endpoint disagree?

**Say:** “They use different scoring methods and may receive different weather inputs. The dashboard adjusts historical severity with simulation; the prediction route runs the fitted model. An independent detail or report request may also regenerate random conditions.”

**Cross-question — How would you make them agree?** “Use one timestamped input snapshot and a shared scoring method, and clearly label any intentionally separate scenario model.”

### Q088. What happens with an unseen district?

**Say:** “The current prediction route requires a district row in the loaded dataset and returns 404 when it cannot find one. It is not an arbitrary-feature inference API. Supporting new districts would require validated historical inputs and a defined feature schema, plus an evaluation of transfer.”

**Cross-question — Can it infer only from coordinates?** “Not in the current implementation.”

### Q089. What if rainfall is missing or negative?

**Say:** “Missing rainfall values trigger simulation for the missing fields. Negative inputs are not explicitly rejected by the current request schema, which is a validation gap. I would reject impossible values and define whether an unavailable observation should yield an unavailable result, a labelled fallback or a scenario.”

**Cross-question — Should missing mean zero?** “No. Zero rainfall and unknown rainfall have different meanings.”

### Q090. How would you retrain and monitor the model?

**Say:** “I would create an offline training workflow using versioned data and feature code, compare against an approved evaluation, then promote a versioned artefact. Monitoring would cover input drift, missing data, latency and eventual prediction error where outcomes arrive. The current repository does not implement that lifecycle.”

**Cross-question — What is drift?** “A change in input distributions or the relationship between inputs and outcomes that can reduce model reliability.”

### Priority and resource allocation: Q091–Q100

### Q091. How do you rank districts?

**Say:** “I combine normalised severity, population, resource gap, rainfall and flood frequency with weights 35%, 25%, 20%, 12% and 8%. I multiply the weighted sum by 100 and sort descending. This is a transparent policy score rather than a second trained model.”

**Cross-question — Are the weights scientifically proven?** “No. They are prototype choices requiring stakeholder review and sensitivity testing.”

### Q092. Why normalise the inputs?

**Say:** “The values have different units and magnitudes. Without normalisation, population could dominate severity simply because its numeric values are larger. The code uses divisors or a state maximum to put the terms on comparable scales before applying policy weights.”

**Cross-question — Is every score comparable across states?** “Not exactly, because population is normalised by each state's maximum, so the reference changes.”

### Q093. What is state emergency level?

**Say:** “It is derived from the counts of critical and high-severity districts. Three or more critical districts yield RED; at least one critical or five high yields ORANGE; at least two high yields YELLOW; otherwise GREEN. It is another rule-based summary.”

**Cross-question — Is this an official government alert classification?** “No. I would describe it as the application's configured planning label.”

### Q094. Explain the resource-allocation algorithm.

**Say:** “It estimates supply and need for five resource types, builds a modelled state reserve, sorts districts by severity and allocates available reserve to each shortfall in that order. Each allocation is limited by both remaining supply and the district gap. It then reports remaining gaps and planning estimates.”

**Cross-question — Is it sorted by the weighted priority score?** “No. The current allocation function sorts by predicted severity.”

### Q095. Why choose greedy allocation?

**Say:** “It is simple, fast and easy to explain for a small prototype. It provides a deterministic allocation given the inputs and reserves. The tradeoff is that a local early choice can prevent a better overall plan, particularly if costs, coverage guarantees or transport constraints matter.”

**Cross-question — Is it globally optimal?** “No. I make no optimality claim.”

### Q096. Did you use PuLP?

**Say:** “PuLP is listed in requirements, but the current allocator does not import it or build an optimisation model. I would describe the implementation as greedy allocation. If I added PuLP, I would define an objective, decision variables and operational constraints explicitly.”

**Cross-question — What variables?** “For example, integer units of each resource dispatched from each centre to each district.”

### Q097. How do you estimate required resources?

**Say:** “The code multiplies impact population by severity divided by ten, then applies divisors for teams, boats, medical units, camps and helicopters, with minimum counts. Those are planning assumptions. They are not measured demand or field-approved capacity ratios.”

**Cross-question — Why can minimum helicopters be questionable?** “The formula requires at least two even at very low demand, so the rule needs operational review.”

### Q098. What does coverage percentage mean?

**Say:** “It is the percentage of districts whose remaining aggregate resource gap is below 50% after allocation. It does not mean all needs are met in those districts and does not measure the percentage of people rescued.”

**Cross-question — What is a better report?** “Separate full, partial and unmet demand, report each resource type and include people served only with a defensible capacity model.”

### Q099. Can your pool double-count resources?

**Say:** “It can overstate capacity because local availability reduces local demand while a pool derived from those same available assets is also used for transfers. I would model local committed stock, genuinely transferable stock and central reserves separately, then enforce conservation of each resource type.”

**Cross-question — What invariant would you check?** “Total dispatched from a source must never exceed that source's deployable stock.”

### Q100. What is the complexity of allocation?

**Say:** “Sorting n districts is O(n log n). Allocation loops across a fixed five resource types, and nearest-centre search costs O(n times c) for c centres. With c small, sorting is a main term. I would still profile actual runtime rather than equate complexity with measured response time.”

**Cross-question — Is a priority queue used?** “The docstring says that, but the implementation uses a sorted list.”

### Weather, alerts and reliability: Q101–Q110

### Q101. How does OpenWeather integration work?

**Say:** “The service reads the API key from environment configuration and verifies it in a background startup task. Current-weather and forecast functions call OpenWeather when active and return simulated values on failure. They include source fields so a caller can distinguish provider data from fallback.”

**Cross-question — Is every displayed value live after verification?** “No. The dashboard directly simulates weather, and bulk weather only attempts live calls for a subset.”

### Q102. Why simulate weather?

**Say:** “Simulation lets the prototype demonstrate its workflow without a configured or available provider. It can also support clearly labelled what-if scenarios. It must not silently replace unavailable observations in an operational decision without an explicit provenance and freshness warning.”

**Cross-question — Does this prove resilience?** “It keeps a demo responsive, but operational resilience also requires trustworthy handling of missing and stale information.”

### Q103. Why only eight live districts in bulk weather?

**Say:** “The implementation caps live attempts to keep the response responsive and limit provider calls. It concurrently requests current conditions and forecast for those districts and simulates the rest. The first eight are based on dataframe order, not a designed sampling strategy.”

**Cross-question — How would you scale it?** “Use shared provider caching, bounded concurrency, rate-aware refresh scheduling and explicit per-district source metadata.”

### Q104. How is the forecast aggregated?

**Say:** “The provider supplies three-hour entries. The code sums two entries for six hours, four for twelve and eight for twenty-four, using up to twenty-four entries for the returned 72-hour series. I would verify issue time, horizon alignment and missing intervals when making a true time-window claim.”

**Cross-question — Does the model predict 72 hours?** “No. It uses the 24-hour rainfall feature; the longer weather series is separate.”

### Q105. How are alerts generated?

**Say:** “The service evaluates five conditions per district involving severity, rain anomaly, shortage and forecast. Every matching rule adds an alert, so one district may have multiple alerts. The result is sorted by level and includes timestamps and advisory actions.”

**Cross-question — Is this an ML classifier?** “No. These are explicitly coded rules using the supplied scores and inputs.”

### Q106. How do alert IDs work?

**Say:** “The code hashes district name, rule ID and current date, then uses a short prefix for display identity. That makes a given rule and district stable within a day. The hash is not used for password security or authentication.”

**Cross-question — What is missing from the key?** “State is omitted, so identically named districts in different states can collide semantically; I would include a stable district ID.”

### Q107. Is alert acknowledgement persisted?

**Say:** “No. `AlertsPage` keeps acknowledged IDs in a local React Set. There is no backend acknowledgement operation or database record, so another user or a refreshed page does not share that acknowledgement.”

**Cross-question — How would you add persistence?** “An authorised acknowledgement endpoint would record alert ID, actor, timestamp and action in durable storage.”

### Q108. Does the app send emergency messages?

**Say:** “It displays advisory messages in the dashboard. I do not see an implemented SMS, email or agency-dispatch integration. The report scheduling cards explicitly describe a future email feature. Displaying a recommendation is different from delivering and tracking a notification.”

**Cross-question — What would a real notification system need?** “A queue, idempotent delivery, recipient rules, retries, delivery status and escalation ownership.”

### Q109. What if an external API fails?

**Say:** “The weather and routing services use timeouts and fallback paths. A useful next step is to return a consistent source, timestamp, quality and failure-reason schema. I would distinguish live, stale-but-valid cached, simulated and unavailable responses.”

**Cross-question — Should you retry everything forever?** “No. Retries need limits and should respect provider status, rate limits and the user's latency budget.”

### Q110. Does a ten-minute refresh make it real-time?

**Say:** “It is periodic polling, not a streaming real-time system. It refreshes dashboard calculations every ten minutes while a state is selected. Provider freshness is separate, and the dashboard's rainfall is simulated regardless of polling frequency.”

**Cross-question — How would you add push updates?** “I would first add a persistent update pipeline, then consider server-sent events or WebSockets according to the required interaction.”

### Maps and routing: Q111–Q120

### Q111. What is GeoJSON?

**Say:** “It is a JSON format for geographic objects. A feature has geometry and properties, and a FeatureCollection groups features. Districts can be polygons or multipolygons. I join their names with the district attributes to colour areas and show information.”

**Cross-question — Is it the same as map tiles?** “No. Tiles form the background map; GeoJSON supplies structured vector features for our overlay.”

### Q112. What is the difference between Leaflet and react-leaflet?

**Say:** “Leaflet is the mapping engine. React-leaflet provides React components and hooks around that engine, such as MapContainer, TileLayer and GeoJSON. I use those to declare map layers while Leaflet handles the geographical drawing and interactions.”

**Cross-question — Does react-leaflet perform prediction?** “No. The severity values come from the application's data or backend computations.”

### Q113. What is a choropleth map?

**Say:** “It is a map where regions are filled with colours representing a value or category. Here district polygons are coloured by the district's severity score. The current map uses the historical score field, so it should not be described as a live model-prediction layer.”

**Cross-question — Why do thresholds matter?** “Different colours can imply different actions; map, legend and API meanings need a consistent documented policy.”

### Q114. Why do you use aliases for district names?

**Say:** “Different sources can use different spellings, renamed districts or abbreviations. Aliases help join a known alternate name to the dataset record. I also show unmatched areas instead of inventing a score for them.”

**Cross-question — What is the safest long-term solution?** “Use versioned administrative codes with reviewed mappings, rather than increasingly permissive string matching.”

### Q115. What coordinate order do you use?

**Say:** “GeoJSON coordinates and OpenRouteService input positions use longitude then latitude. Leaflet coordinate arrays commonly use latitude then longitude. I keep the conversion explicit at each boundary to avoid swapped positions.”

**Cross-question — How would you catch an error?** “Validate ranges and check known points and expected regional bounds, since a swapped pair may still pass basic numeric checks.”

### Q116. How do you simplify boundaries?

**Say:** “The current preprocessing script reduces ring points by keeping every nth point and closes the ring. That reduces payload size but can damage geometry. I would use a validated geometry library and topology-aware simplification when accuracy and shared boundaries matter.”

**Cross-question — Is this Douglas–Peucker?** “No. The current implementation is point skipping, despite a comment comparing it to that method.”

### Q117. Explain the Haversine formula.

**Say:** “It calculates great-circle distance from two latitude/longitude pairs on a spherical Earth approximation. The code uses Earth radius 6,371 kilometres. That gives geographical distance, which the fallback multiplies by a road factor before estimating travel time.”

**Cross-question — Does it know roads or bridges?** “No. It cannot determine connectivity or flood-related closures.”

### Q118. How does OpenRouteService work here?

**Say:** “The backend posts origin and destination coordinates to its directions API using the configured key. The selected provider profile is always `driving-car`. A successful response supplies distance, duration and encoded route geometry; otherwise the service returns an approximate fallback.”

**Cross-question — Does selecting truck change the profile?** “Not in the current service implementation; vehicle_type is accepted but not applied to provider profile selection.”

### Q119. Are your routes safe during floods?

**Say:** “I cannot guarantee that. The code does not integrate verified road-closure or flood-depth data into routing. A road-network route is more realistic than a straight-line estimate, but it still needs closure information and operational verification.”

**Cross-question — How would you add flood avoidance?** “I would obtain timestamped closures or hazard polygons, map them to the routing network or supported restrictions, and validate the resulting paths.”

### Q120. How accurate are the ETA and cost?

**Say:** “The fallback ETA assumes forty kilometres per hour, and cost uses a fixed linear formula for distance, team size and affected population. Allocation transport and route fallback even use slightly different distance multipliers. These are scenario estimates, not validated logistics costs.”

**Cross-question — How would you improve them?** “Use a consistent transport model, real resource costs, vehicle constraints and observed journey data.”

### Reports, security and missing features: Q121–Q130

### Q121. How do you generate CSV reports?

**Say:** “The backend collects district planning values, writes 25 named columns using DictWriter into an in-memory text buffer, encodes it and returns it with a file-download header. The frontend fetches that response, creates a Blob URL and triggers a download.”

**Cross-question — Is it incremental streaming?** “Not really. It uses StreamingResponse, but the entire CSV is constructed in memory first.”

### Q122. Can I trust every CSV column?

**Say:** “There is a known mapping issue: `Allocated_Teams` and `Est_Cost_INR` are currently assigned the priority score rather than real allocated-team and cost values. I would correct those mappings and verify them against the resource-planning output before presenting the CSV as operationally accurate.”

**Cross-question — Is the frontend preview the same export?** “No. The preview uses local district values and the export recomputes its own data.”

### Q123. Do you have authentication?

**Say:** “Not in this version. There are no implemented user registration, login, JWT verification or role checks. Selecting a state controls the UI flow; it does not prove identity or authorisation.”

**Cross-question — What operations would need protection?** “Any real inventory updates, dispatch approval, acknowledgement or restricted operational data would need backend-enforced access rules.”

### Q124. How would you add authentication?

**Say:** “I would choose an identity approach appropriate to the users, establish a verified session or access-token contract, and enforce identity and roles on the backend. I would protect sensitive writes and audit actions. The frontend could guide navigation, but it would not be the security boundary.”

**Cross-question — JWT or sessions?** “Either can work. I would decide based on clients, revocation, deployment and threat model rather than treating JWT as mandatory.”

### Q125. Where are API keys stored?

**Say:** “The backend reads OpenWeather and routing keys from environment variables, with python-dotenv available for local development. I would keep real keys outside committed source, restrict their scope and rotate them if exposed. The frontend should never need a server's provider secret.”

**Cross-question — Does `.env` encrypt a key?** “No. It is a configuration file, so access controls and secret handling still matter.”

### Q126. How would you prevent injection attacks?

**Say:** “The response depends on the sink. I would validate request schemas, use parameterised database queries if adding persistence, avoid constructing shell commands from user input and safely encode values inserted into HTML. The map builds tooltip HTML strings, so dataset-derived text deserves escaping.”

**Cross-question — Does React escape all of that automatically?** “React escapes ordinary text rendering, but Leaflet HTML tooltip strings are a separate HTML sink.”

### Q127. What is CSV formula injection?

**Say:** “A spreadsheet can interpret a cell beginning with certain characters as a formula. If untrusted text is exported, opening it may execute spreadsheet formulas. I would define and test a spreadsheet-safe export policy for text fields rather than assume CSV quoting neutralises formulas.”

**Cross-question — Is it currently exploited here?** “I have not established exploitation; it is a relevant consideration if source text can become untrusted.”

### Q128. Does frontend routing protect data?

**Say:** “No. A route guard can improve navigation, but callers can send direct API requests. Backend authentication and authorisation must enforce permissions independently. The current project has neither a login flow nor protected data routes.”

**Cross-question — Is checking for selectedState a guard?** “It is a UI condition for choosing context, not a security guard.”

### Q129. Is joblib safe for arbitrary uploads?

**Say:** “No. Loading pickle-based artefacts can execute code, so I would load only trusted, controlled model files. If model updates were supported, I would restrict the pipeline, verify provenance and use a secure promotion process rather than accepting arbitrary user uploads.”

**Cross-question — Does a `.joblib` extension guarantee safety?** “No. The extension is not an authenticity or security check.”

### Q130. What sensitive information would you log?

**Say:** “I would log request identifiers, operation names, timing, source quality and sanitised error details. I would avoid provider keys, tokens and unnecessary personal data. The current print statements are basic diagnostics rather than a structured observability system.”

**Cross-question — How do you debug without secrets?** “Use safe identifiers, provider status codes and redacted metadata.”

### Testing, debugging and performance: Q131–Q140

### Q131. How did you test the project?

**Say:** “My actual validation was [your real checks]. The repository has API documentation and a sample CSV, but I do not see a comprehensive automated test suite. I would distinguish manual demonstrations from repeatable tests and avoid calling a report file a test suite.”

**Cross-question — What would you test first?** “Scoring-source consistency, resource conservation, export mappings and request validation.”

### Q132. What would unit tests cover?

**Say:** “Pure calculations are good candidates: severity boundaries, priority weights, distance behaviour, gap calculations and allocation invariants. I would choose checks for meaningful domain behaviour rather than simply repeat the implementation in test code.”

**Cross-question — Give an invariant.** “Allocated units must be nonnegative and cannot exceed the remaining reserve for their resource type.”

### Q133. What would integration tests cover?

**Say:** “I would exercise actual API request parsing, district lookup and response contracts with controlled data. I would also verify frontend-to-backend flows such as state selection, detail failure and report download. Provider clients should be replaced with controlled responses for routine checks.”

**Cross-question — Why not always call live providers?** “Live calls are variable, rate-limited and unsuitable for deterministic failure testing.”

### Q134. How would you debug a blank map?

**Say:** “I would check whether the state data and GeoJSON requests succeed, whether features exist, whether the map container has size, and whether coordinate order and names match. Then I would inspect unmatched-name logs and layer styles. I would separate data absence from rendering or network failures.”

**Cross-question — What if only some districts are grey?** “Investigate unmatched names or missing data for those features rather than the whole map engine.”

### Q135. How would you debug an API failure?

**Say:** “I would inspect the method, URL, status and safe response body in browser tools, then reproduce the request against the backend. I would check router mounting, input schema, data presence and provider status. For intermittent issues I would add request-correlated logging.”

**Cross-question — What is a 422 likely to mean?** “The request did not satisfy the declared schema or parameter requirements.”

### Q136. Describe a difficult bug you solved.

**Say:** “One actual issue was [your real symptom]. I reproduced it with [case], narrowed it to [cause], changed [specific code] and verified [observable result]. I learned [lesson].”

**Cross-question — Can I use name mismatches as my story?** “Only if you personally worked on them. The repository has matching logic, but that does not prove your personal debugging history.”

### Q137. How would you improve backend speed?

**Say:** “I would measure a representative state request, separate I/O from CPU time and identify repeated work. Candidate improvements include shared scoring, batch model inference, precomputed static features and versioned caches. I would compare latency before and after rather than quote a speedup without data.”

**Cross-question — Why batch predictions?** “It avoids repeated one-row dataframe construction and per-call pipeline overhead.”

### Q138. How would you improve frontend speed?

**Say:** “I would profile renders and network payloads, use focused store subscriptions and avoid unnecessarily rebuilding large GeoJSON layers. I would cache or simplify stable geometry appropriately, and only memoise calculations or components where profiling shows value.”

**Cross-question — Would useMemo on everything help?** “No. Memoisation has overhead and can complicate dependencies without solving the actual bottleneck.”

### Q139. How would you handle a million records?

**Say:** “I would not return all records to the browser or scan the full dataframe for every request. I would define query patterns, use indexed persistent storage and server-side filtering, batch or precompute analytical outputs, and serve map tiles or appropriately partitioned geometry.”

**Cross-question — What is the first step?** “Measure the expected access pattern, response size and freshness requirement before choosing the storage and caching architecture.”

### Q140. What does `/health` prove?

**Say:** “It proves the handler can return an OK status from the running process. It does not inspect provider freshness, model quality, dataset completeness or every dependency. I would distinguish a lightweight liveness check from readiness and deeper dependency checks.”

**Cross-question — Should a provider outage always kill the app?** “No. Readiness and degradation policy should match which operations can still produce valid results.”

### Deployment, scale and system design: Q141–Q150

### Q141. How do you run the project locally?

**Say:** “I install backend requirements and start Uvicorn on port 8000 from the backend folder. I install frontend packages and run the Vite dev server on port 5173. The Vite proxy forwards API requests. I configure provider keys only if I want to exercise the live-capable integrations.”

**Cross-question — Must you retrain every time?** “No. A saved model exists; the loader uses it when present.”

### Q142. What does Vite do in production?

**Say:** “Vite builds the frontend into static assets. Those assets need a production host with correct client-route fallback and API forwarding. The development proxy configuration does not automatically configure a production reverse proxy.”

**Cross-question — Is `vite preview` a complete production architecture?** “It is a local preview tool; I would use an appropriate static host or web server for the deployment.”

### Q143. Have you deployed with Docker or Render?

**Say:** “The repository includes Compose and Render configuration, but the referenced Dockerfile is absent in the inspected tree. I can explain the intended deployment, but I would only claim a completed deployment if I can show the working URL, build and runtime evidence.”

**Cross-question — Does `SERVE_FRONTEND=true` solve hosting?** “Not by itself. I do not see corresponding static-frontend serving logic in the inspected FastAPI app.”

### Q144. What would a Dockerfile need?

**Say:** “It would need compatible runtimes and dependencies, application files, required CSV/GeoJSON and model artefacts, a defined startup command and port. A combined deployment could use a frontend build stage and a configured static-serving layer, or host the frontend separately.”

**Cross-question — What about secrets?** “Supply them at runtime through the host environment or secret manager rather than baking them into the image.”

### Q145. What changes with multiple backend workers?

**Say:** “Each worker has separate module globals, so each loads its own dataframe, model, GeoJSON and provider state. Memory usage increases and caches or verification status can differ. Shared operational data and caches would need a suitable external store.”

**Cross-question — Can one worker update a Python dictionary for all others?** “No. Ordinary process memory is not shared that way.”

### Q146. What database would you add?

**Say:** “I would choose based on access patterns. A relational database with geospatial support could fit districts, inventory, dispatch records and audit trails well. MongoDB can also support document and geospatial workloads. The current project does not use either, so this is a design proposal.”

**Cross-question — What tables or collections?** “Districts, weather snapshots, predictions, inventory sources, allocation plans, alerts, acknowledgements and users or identity links.”

### Q147. How would you prevent double allocation?

**Say:** “I would persist inventory and reservations and use transactions or conditional updates so concurrent requests cannot commit the same stock twice. Allocation proposals should be separate from approved reservations and physical dispatch. I would also add idempotency for repeated commit requests.”

**Cross-question — Does the current greedy function do that?** “No. It computes a plan within one request without durable reservations.”

### Q148. What would you cache?

**Say:** “Static boundaries, cleaned reference data and provider responses for a defined freshness interval are candidates. The cache key should include location, observation or forecast time, parameters and relevant version. Prediction caches also need model and feature versions.”

**Cross-question — What is TTL?** “A time-to-live limits how long a cached item is considered valid; it should reflect the data's freshness requirement.”

### Q149. What would a reliable alert pipeline look like?

**Say:** “A scheduled ingestion process would store timestamped inputs, evaluate consistent rules, persist alert transitions and enqueue notifications. Workers would deliver with retries and idempotency, while acknowledgements and escalation are audited. The UI would show the latest stored state rather than regenerate alerts independently.”

**Cross-question — Why a queue?** “It separates delivery work from interactive requests and supports controlled retries and status tracking.”

### Q150. How would you monitor production?

**Say:** “I would monitor request rate, error rate and latency, plus provider failures, snapshot age, model version and data-quality checks. Domain metrics include alert duplication, unmet demand and allocation conservation. I would create alerts for stale inputs or inconsistent outputs, not just a process crash.”

**Cross-question — Does a dashboard being reachable mean its data is healthy?** “No. Availability and data validity need separate signals.”

### Pressure questions and professional judgement: Q151–Q160

### Q151. Is this actually predicting floods?

**Say:** “The repository implements severity regression from district attributes and constructed weather inputs, plus a planning dashboard. It does not yet demonstrate validated future flood-event forecasting. I would describe the prototype accurately and explain what timestamped data and evaluation are needed for that stronger claim.”

**Cross-question — Why did the README say real-time forecasting?** “The title is broader than the verified behaviour. I would align the documentation with the implemented paths.”

### Q152. Why should an interviewer trust you after a resume discrepancy?

**Say:** “I would correct the count directly, show the code evidence and explain the actual work. The implementation is worth discussing without inflated numbers. I want the interviewer to see that I can audit my own system and communicate a limitation precisely.”

**Cross-question — Are the other numbers checked?** “Yes: the data and feature counts can be reproduced, while personal ownership and measured outcomes need their own evidence.”

### Q153. What is the biggest technical weakness?

**Say:** “Consistency is the largest weakness: different paths use different scoring methods, inputs and thresholds, while some text implies a single ML source. I would centralise feature and scoring contracts and attach provenance before building operational confidence.”

**Cross-question — Why is that more important than a UI issue?** “A consistent-looking screen can still convey contradictory or misleading decisions if the underlying meanings differ.”

### Q154. Can you guarantee an optimal emergency plan?

**Say:** “No. The greedy method uses modelled demand, supply and transport assumptions and has no global optimality guarantee. Even a mathematically optimal plan would only be optimal under its specified objective and valid inputs. Human planners would still need to review feasibility.”

**Cross-question — What would you optimise?** “Potential objectives include weighted unmet demand, travel cost or time, subject to explicit supply, capacity and minimum-coverage constraints.”

### Q155. Can the system decide who gets rescued first?

**Say:** “It provides estimated priorities for review; it should not be presented as an autonomous authority for rescue decisions. The weights and data can encode biases, and actual urgency includes information outside this dataset. I would support human review, explanation and override with an audit trail.”

**Cross-question — Could population weighting hurt small districts?** “Yes. I would analyse that tradeoff and consider minimum-service constraints or different vulnerability measures.”

### Q156. Why not use deep learning or an LLM?

**Say:** “The current task uses a small structured dataset. A more complex model is not justified just by popularity. I would improve data quality, baselines and evaluation first. An LLM could assist with language interfaces, but it would not solve missing hydrological observations or validation.”

**Cross-question — Would adding AI explanations make it reliable?** “No. Explanations must reflect the actual calculation and verified input sources.”

### Q157. What did you learn?

**Say:** “I learned that connecting a UI to an API is only one part of the system. Names, units, timestamps and risk definitions must agree across data, model and display. I also learned to separate a useful prototype from a validated operational claim and to identify the evidence needed for the next stage.”

**Cross-question — Give a concrete example.** “Hourly rainfall cannot be interpreted against a daily normal without a deliberate time-window conversion.”

### Q158. If you had one more week, what would you do?

**Say:** “I would choose a focused quality milestone: one shared scoring and weather snapshot contract across dashboard, detail and export. I would unify risk definitions, fix export mappings and add checks for those behaviours. I would document the remaining model-data limitations instead of rushing to add more screens.”

**Cross-question — What would be the acceptance criterion?** “The same district, snapshot and scoring mode produces consistent labelled results across all those views.”

### Q159. Can you implement or explain a piece on the whiteboard?

**Say:** “Yes. I can derive the weighted priority calculation, explain greedy allocation and write the gap/reserve update with invariants. I can also trace state selection through the store and dashboard handler, or explain the model's feature order and inference path.”

**Cross-question — What if you forget exact syntax?** “I would explain the algorithm and constraints clearly, then verify library-specific syntax rather than guess.”

### Q160. What should the interviewer remember about your project?

**Say:** “I built or contributed to [actual ownership] in a coherent full-stack planning prototype, and I can trace its data and decisions through code. I understand the stack, distinguish model inference from heuristics and know what must change before operational use. The strongest part of my explanation is concrete implementation and honest engineering judgement.”

**Cross-question — What can you demonstrate now?** “The state-selection workflow, the separate prediction API, map interaction, resource estimates and CSV download, with their current limitations clearly identified.”

## 11. Twelve realistic cross-question conversations

Read these as short mock interviews. After each answer, pause and explain the reason in your own words.

### Chain 1. “Explain your project” → “What did YOU do?”

**Interviewer:** “Explain your project.”

**You:** “It is a React and FastAPI flood-risk planning dashboard with district maps, alerts, resource estimates and routing. There is also a separate XGBoost severity-prediction API.”

**Interviewer:** “That is the product. What did you personally do?”

**You:** “I owned [actual modules]. For example, I implemented [specific function] that transforms [input] into [output]. I checked it with [actual validation].”

**Interviewer:** “Show one end-to-end flow.”

**You:** “State selection calls the Zustand action, which requests the dashboard route. The backend filters the dataframe and builds planning results. The response updates the store and renders panels; GeoJSON arrives separately for the map.”

**Interviewer:** “Did you build the model too?”

**You:** “[Yes, my work included these exact model steps / No, that module was built by a teammate and my role was integrating its contract].”

### Chain 2. “816 districts?” → “37 states?” → “17 APIs?”

**Interviewer:** “You have 816 districts?”

**You:** “816 is the raw row count. Runtime deduplication leaves 732 district/state entries.”

**Interviewer:** “And 37 states?”

**You:** “37 source labels, including union territories and legacy labels. I would change the wording to source state/UT labels.”

**Interviewer:** “Show all 17 endpoints.”

**You:** “The current code has 16 domain API operations plus service information and health. I would correct the resume count and can show the complete mounted-path inventory.”

**Interviewer:** “Why should I accept the rest?”

**You:** “Each implementation claim should be backed by code or a reproducible check. I can demonstrate the feature list and data pipeline; I will not invent a justification for an incorrect count.”

### Chain 3. “Why XGBoost?” → “What is boosting?” → “Is it best?”

**Interviewer:** “Why XGBoost?”

**You:** “It is a reasonable candidate for structured numerical features and nonlinear interactions.”

**Interviewer:** “Explain boosting.”

**You:** “The model adds trees in stages so each stage improves the current prediction under an objective.”

**Interviewer:** “How do you know it beats linear regression?”

**You:** “I do not have a verified baseline comparison in this repository. I would compare them on the same leakage-safe split and report the metrics.”

**Interviewer:** “Then why did you choose it?”

**You:** “As a prototype modelling choice based on the data type. That is different from a proven superiority claim.”

### Chain 4. “What is your accuracy?” → “R²?” → “Leakage?”

**Interviewer:** “What accuracy did you get?”

**You:** “This is severity regression. The script calculates R², but I do not have a verified saved result to quote.”

**Interviewer:** “What would you report?”

**You:** “MAE, RMSE and R², plus threshold detection metrics for high-risk decisions.”

**Interviewer:** “Is the test independent?”

**You:** “The current random split can separate duplicate rows into train and test, and imputation occurs before splitting. I would fix those and use independent events or times.”

**Interviewer:** “Would a high R² then prove forecasting?”

**You:** “Only if the target, inputs and held-out cases represent the future forecasting task. A reconstructed historical index is not the same task.”

### Chain 5. “Is the dashboard ML-powered?” → “Which function?”

**Interviewer:** “Does every map update run XGBoost?”

**You:** “No. The dashboard handler uses historical severity adjusted by simulated rainfall. The map colours use the district historical severity field.”

**Interviewer:** “Where does XGBoost run?”

**You:** “`POST /api/predict` calls the predictor, builds the 12-feature dataframe and runs the saved pipeline.”

**Interviewer:** “Why does detail text mention XGBoost?”

**You:** “That text does not reflect the current heuristic detail path and should be corrected.”

**Interviewer:** “How would you fix the architecture?”

**You:** “Share a scoring service and input snapshot and return an explicit scoring-source field, so the UI describes the computation actually used.”

### Chain 6. “Is 0.9 probability a 90% chance?”

**Interviewer:** “A flood_probability of 0.9 means a 90% chance?”

**You:** “Not with the present formula. It is a sigmoid of severity, not an event-probability model calibrated against outcomes.”

**Interviewer:** “But it is between zero and one.”

**You:** “That range is necessary for a probability value but does not establish calibration.”

**Interviewer:** “What about the confidence score?”

**You:** “It also follows a hand-defined formula tied to severity. I would not present it as uncertainty.”

**Interviewer:** “What would you display?”

**You:** “A clearly labelled severity or risk indicator until there is appropriate event data and calibration evidence.”

### Chain 7. “Why Zustand?” → “Race conditions?”

**Interviewer:** “Why Zustand?”

**You:** “Several pages share the state selection and district results, so a small store avoids prop drilling.”

**Interviewer:** “What if Bihar responds after I selected Assam?”

**You:** “The current action can commit the stale response. I would use cancellation or a latest-request check for both dashboard and boundaries.”

**Interviewer:** “Would memoisation fix that?”

**You:** “No. It is an asynchronous ordering issue, not a repeated-calculation issue.”

**Interviewer:** “What would you test?”

**You:** “Delay the first state's response, select a second state and verify that only the second result can populate the visible selection.”

### Chain 8. “Optimal allocation?” → “PuLP?” → “Conservation?”

**Interviewer:** “How is the allocation optimal?”

**You:** “It is a greedy plan, not a proven optimum. Districts are sorted by severity and receive reserve units up to their estimated gaps.”

**Interviewer:** “You list PuLP.”

**You:** “It is an unused dependency in the active path. No LP variables or solver are invoked.”

**Interviewer:** “What about scarce helicopters?”

**You:** “I would model helicopter-specific capacity and availability instead of aggregating unrelated units, and verify that allocations cannot exceed deployable stock.”

**Interviewer:** “Is your pool real stock?”

**You:** “No. It is a population-based estimate and may double-count capacity, so it needs replacement with verified inventory.”

### Chain 9. “Live data?” → “Fallback?” → “Freshness?”

**Interviewer:** “Is all weather live?”

**You:** “No. Weather endpoints are live-capable, but the dashboard directly simulates. Bulk weather also mixes live attempts with simulated districts.”

**Interviewer:** “What if the key is active?”

**You:** “That says the provider key was accepted; it does not prove each returned value came from that provider.”

**Interviewer:** “What should the contract include?”

**You:** “Per-result source, observation time, forecast issue time and horizon, retrieval time, and whether the value is simulated or stale.”

**Interviewer:** “Why not always generate fallback?”

**You:** “That is useful in a labelled demo, but an operational system may need to say data unavailable rather than provide a plausible invented observation.”

### Chain 10. “Routing?” → “Truck?” → “Flood safety?”

**Interviewer:** “How do you find the route?”

**You:** “The backend tries OpenRouteService directions, then falls back to adjusted Haversine distance and an interpolated line.”

**Interviewer:** “Does truck selection use a truck profile?”

**You:** “Not in the current implementation; the provider profile is driving-car.”

**Interviewer:** “Does it avoid flooded roads?”

**You:** “No verified closure or flood-depth information is supplied, so I cannot claim that.”

**Interviewer:** “What is the honest demo?”

**You:** “A route estimate with a clear source and limitations, reviewed against current operational road information.”

### Chain 11. “JWT, OAuth, OTP?” → “What is implemented?”

**Interviewer:** “Where is JWT authentication?”

**You:** “It is not part of this flood-dashboard implementation.”

**Interviewer:** “Then explain JWT.”

**You:** “It is a token format for claims. A signed token can prove its issuer and integrity after proper verification; ordinary signed payloads are readable.”

**Interviewer:** “OAuth is the same?”

**You:** “No. OAuth is an authorisation framework; OpenID Connect adds an authentication layer. JWT is a format they may use.”

**Interviewer:** “And OTP?”

**You:** “A one-time verification code. It needs secure generation, short validity, rate limits and single-use enforcement. I would describe that as proposed design here.”

### Chain 12. “Could you deploy this tomorrow?” → “What must change?”

**Interviewer:** “Could this be used by an actual relief team tomorrow?”

**You:** “I can demonstrate the prototype, but I would not present it as operationally validated.”

**Interviewer:** “What specifically blocks that?”

**You:** “Reliable timestamped inputs, consistent scoring, validated model performance, real inventory, verified routing constraints, access control and durable audited actions.”

**Interviewer:** “Is the Docker deployment ready?”

**You:** “The YAML files exist, but their Dockerfile is missing in the inspected source and static hosting is not implemented in the app shown.”

**Interviewer:** “What would your first release promise?”

**You:** “A clearly labelled planning demonstration with reproducible inputs and consistent reports, with operational claims limited to validated capabilities.”

## 12. Current limitations: what to acknowledge and how to answer

This is a preparation audit, not a claim that the following issues were fixed while writing the guide. The application source was not modified for this task.

| Finding | Concrete evidence / effect | Professional interview answer |
|---|---|---|
| Raw versus unique count | 816 CSV rows; runtime 732 unique pairs | “I distinguish source rows from cleaned district entries.” |
| Source geographic vintage | 37 labels include territories and legacy names | “Coverage needs administrative-vintage validation.” |
| Endpoint mismatch | 16 domain operations rather than resume's 17 | “I would correct the count and show the actual inventory.” |
| Training uses raw duplicates | Training bypasses runtime deduplication | “I would deduplicate or group before evaluating.” |
| Medians before split | Test distribution can influence preparation | “I would fit imputation only on training data.” |
| Synthetic weather training | Weather proxies derived from historical fields | “This is not proof of temporal forecast skill.” |
| Different feature semantics | Consecutive-day formulas differ at serving | “I would use one feature-building contract.” |
| Hour/day ambiguity | Hourly field names and daily normal references | “I would make units and accumulation windows explicit.” |
| Unseeded training noise | NumPy noise seed not fixed | “The current pipeline is not fully reproducible.” |
| Target provenance unknown | Severity and DFSI source formulas not established here | “I would audit label construction and leakage.” |
| Separate scoring paths | Dashboard/detail/export use heuristic adjustments | “The ML endpoint exists, but not all scores use it.” |
| Model wording in detail | Explanations say XGBoost despite heuristic path | “I would make text describe the actual computation.” |
| Heuristic uncertainty fields | Probability and confidence are score formulas | “I do not claim calibrated likelihood or certainty.” |
| Inconsistent risk cutoffs | API 8/6/4/2; UI 7/5/3/1; alert high rule 6.5 | “I would centralise or explicitly distinguish policies.” |
| Random recomputation | Detail/report generate separate conditions | “I would use snapshot identifiers across views.” |
| Estimated resources | Population-based supply and need | “I need verified inventory and operational capacity rules.” |
| Potential double counting | Local capacity also underpins modelled state pool | “I would separate source reserves and committed stock.” |
| Greedy rather than LP | No PuLP variables, objective or solver | “There is no global optimality guarantee.” |
| Coverage label | Gap below 50% counts as met | “It measures a thresholded district metric, not full demand satisfaction.” |
| CSV wrong fields | Team allocation and estimated cost use priority score | “I would fix mappings and verify export-domain consistency.” |
| Route parameter ignored | Provider profile remains driving-car | “Vehicle-specific routing is not implemented.” |
| Route safety absent | No closure or flood-depth restrictions | “Road directions are not verified safe rescue paths.” |
| No durable acknowledgements | React Set only | “Acknowledgement does not survive as a server record.” |
| No notifications or schedule | UI-only future report scheduling | “I do not claim automated delivery.” |
| Static water references | Hard-coded entries; default coordinates offset from district | “They are reference/demo features, not verified live infrastructure.” |
| Incomplete coordinate checks | Focus on longitude; manual fixes not independently verified | “I would validate both axes and district containment.” |
| Client stale-response risk | No request cancellation/latest-selection guard | “I would prevent older responses replacing current data.” |
| Weak domain bounds | Request floats not constrained to valid operational ranges | “I would enforce semantic limits at the API boundary.” |
| No authentication/database | No login, token checks or persistent operational storage | “These are extension designs, not implemented features.” |
| Deployment incomplete | YAML references missing Dockerfile; static serving absent | “I would verify a complete build before claiming deployment.” |
| Basemap attribution hidden | Map disables attributionControl | “I would restore required visible attribution and review provider terms.” |

### 12.1 How to discuss a bug without sounding evasive

**Say:** “That is a valid issue in the current prototype. Here is where it happens, why it matters and how I would fix it. I would verify the change by checking [specific behaviour]. I would not describe the fix as completed until the code and checks show it.”

Avoid turning a proposed improvement into a false past-tense achievement. A strong interview answer can show accurate diagnosis, prioritisation and a concrete verification plan even when the feature remains incomplete.

## 13. Node, Express, MongoDB, JWT, bcrypt, OAuth and OTP

These were specifically requested as preparation topics. Apart from Node/npm as frontend tooling, they are not part of the flood application's implemented backend. Use these explanations if asked about alternatives or future design. The separate donation guide concerns another project and must not be treated as evidence that this dashboard has those features.

### 13.1 Node.js: runtime versus framework

**Say:** “Node.js runs JavaScript outside the browser. In this project it runs frontend development and build tools such as Vite. The application's API server is Python/FastAPI. If I built a Node backend, I could use Express as its web framework.”

**Simple explanation:** JavaScript is the language; Node is an environment in which the language runs. A framework adds application structure and HTTP routing. The event loop coordinates asynchronous work; long CPU work can still block the main JavaScript thread. Worker threads and the underlying runtime's I/O mechanisms mean ‘Node is single threaded’ is an incomplete description.

**Cross-question — What is npm?** “It is a package manager and registry ecosystem. `package.json` declares packages and scripts; the lockfile records resolved dependency versions for more reproducible installation.”

**Cross-question — Why not run XGBoost in Express?** “I would need an explicit model-serving integration, such as a Python service or compatible model format/runtime. This project avoids that extra backend boundary by using FastAPI.” [Node introduction](https://nodejs.org/learn/getting-started/introduction-to-nodejs).

### 13.2 Express: middleware and request flow

**Say:** “Express is a web framework for Node. It matches HTTP requests to handlers and uses middleware to process requests along the way. A typical proposed flow is JSON parsing, authentication if required, validation, handler logic and central error handling. This dashboard uses FastAPI instead.”

**Simple explanation:** Middleware is a function in a request-processing chain. It can inspect or modify request/response objects, send a response or pass control onward. Order matters. A handler that sends a response should not accidentally continue and send another one. Express error-handling middleware has its own error argument and registration conventions.

**Cross-question — Router versus controller?** “A router maps method/path to behaviour. A controller is a code-organisation convention for the handler logic; it is not a separate runtime.”

**Cross-question — What is `next`?** “It passes control to the next matching middleware, or forwards an error under the framework's conventions.” [Express middleware guide](https://expressjs.com/en/guide/using-middleware/).

### 13.3 MongoDB: documents, collections, queries and design

**Say:** “MongoDB is a document database. A collection holds documents with fields and nested structures. It could store snapshots or alerts, but this project currently uses files and memory. Flexible document structure does not remove the need for validation, indexes and a deliberate data model.”

**Simple explanation:** A document resembles a structured object; a collection groups similar documents. Queries retrieve documents based on conditions. An index helps relevant queries avoid scanning every document, but uses storage and adds write work. A unique index can enforce identity rules. Mongoose is an optional Node ODM, not the database itself, and it is not used here.

**Cross-question — Embed or reference?** “I would embed bounded data normally read together, and reference independently changing or potentially unbounded entities. For example, avoid embedding an indefinitely growing weather history in one district document.”

**Cross-question — Is MongoDB incapable of relationships or transactions?** “No. I would compare its actual capabilities against the application's consistency and query needs rather than make that blanket claim.” [MongoDB data modelling](https://www.mongodb.com/docs/manual/data-modeling/).

### 13.4 Authentication versus authorisation

**Say:** “Authentication establishes who the caller is. Authorisation decides what that caller may do. A verified user may still lack permission to approve a dispatch. I would enforce both on the backend and audit sensitive actions.”

**Proposed roles, not existing implementation:** Viewer reads permitted planning data; operator acknowledges alerts or proposes plans; authorised administrator manages accounts or inventory rules. Actual permissions should be operation-specific and constrained by jurisdiction where relevant.

**Cross-question — Is hiding an admin button enough?** “No. The API must check permission on every protected operation.”

**Cross-question — Can I trust a role in the request body?** “No. I would derive identity from a verified session/token and resolve allowed actions through server-controlled policy.”

### 13.5 JWT: format, signing, verification and lifecycle

**Say:** “JWT is a format for transmitting claims. A common signed compact token has a header, payload and signature. The signature protects integrity when properly verified; an ordinary signed payload is readable and should not contain secrets. JWT itself does not perform login or choose my authorisation rules.”

**Simple proposed flow:** Authenticate through the chosen identity system; issue a limited-lived credential if appropriate; send it through the chosen secure transport; verify signature and permitted algorithm/key, expiry, issuer and audience as required; then check authorisation for the requested resource. Signing and verification are different from simply decoding the payload.

**Cross-question — Where would you store a browser token?** “I would evaluate a server session or appropriately secured cookie approach. HttpOnly limits JavaScript access to cookies, but cookie-based authentication still needs a CSRF strategy. JavaScript-readable storage has different XSS exposure.”

**Cross-question — Does deleting a token in the browser revoke it?** “No. The server needs a deliberate lifetime or revocation design. Refresh-token rotation and revocation are separate mechanisms if that architecture is chosen.” [JWT specification](https://www.rfc-editor.org/rfc/rfc7519.html).

### 13.6 bcrypt: what it protects and what it does not

**Say:** “bcrypt is a password-hashing function. It combines a salt and a configurable work factor so checking password guesses is deliberately expensive. At login I would verify the entered password with the library's compare function; I would not decrypt a stored password.”

**Simple explanation:** A salt makes equal passwords produce distinct hashes across accounts. The work factor controls cost. A hash is not encryption and should not be reversible. I would use an asynchronous library API in a Node service to avoid blocking request handling, while still managing capacity.

**Cross-question — Should I choose bcrypt for a new system automatically?** “I would check the current platform and password-storage guidance. Argon2id is generally the preferred modern choice where supported; bcrypt remains relevant for existing systems. I would check library limits rather than silently truncate long or multibyte passwords.”

**Cross-question — What is bcrypt's length concern?** “Common implementations have a 72-byte input limit. Bytes and user-perceived characters differ, so handling needs an explicit tested policy.” [OWASP password storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html).

### 13.7 OAuth and OpenID Connect

**Say:** “OAuth is a framework for delegated authorisation: a client obtains limited access to a protected resource. OpenID Connect builds an identity layer on top for sign-in. JWT is a token format, so it is a different concept from OAuth or OIDC. None of these flows is implemented in this dashboard.”

**Simple proposed sign-in flow:** The client redirects to an identity provider; the provider authenticates the user and returns an authorisation code; the client exchanges it using the appropriate secure flow; the application validates the identity result and establishes its session. Authorization Code with PKCE is the usual modern starting point for relevant client types; exact design depends on the application.

**Cross-question — Why PKCE?** “It binds code redemption to the client instance that initiated the flow, reducing intercepted-code abuse.”

**Cross-question — Access token versus ID token?** “An access token is for resource access. An ID token conveys an authentication result to its intended client. They are not interchangeable.”

**Cross-question — What must be checked on redirect?** “Registered redirect URIs and appropriate state/nonce and token validation under the chosen flow and library.” [OAuth security best practice](https://www.rfc-editor.org/rfc/rfc9700.html).

### 13.8 OTP: one-time verification codes

**Say:** “An OTP is a code intended to be valid for one verification event. For proposed email verification I would generate it securely, bind it to an account and purpose, set a short expiry, limit guesses and resends, and consume it atomically on success. Email verification is not the same as strong multifactor authentication.”

**Simple explanation:** Expiry reduces the time window, rate limits reduce guessing and single-use consumption prevents replay. A short numeric code has low entropy, so plain hashing alone does not stop an attacker who obtains the stored values from cheaply guessing every possibility; storage design and a server-held secret may matter. TOTP authenticator codes are generated from a shared secret and time, which is a different design from a server-generated email code.

**Cross-question — Can I use Math.random?** “I would use a cryptographically secure random generator for a security code.”

**Cross-question — What happens on resend?** “I would define whether the prior code is invalidated, apply cooldowns and attempt limits, and avoid revealing whether an account exists.” [OWASP authentication guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html).

### 13.9 A proposed secure authentication architecture

```text
Browser -> established identity/session flow -> Backend
Backend verifies identity -> checks operation permission -> validates input
         -> commits authorised action in durable storage -> records audit event
```

**Say:** “I would add authentication as a complete lifecycle rather than just install JWT or bcrypt. That includes account recovery, revocation, rate limits, authorisation and audited sensitive actions. I would choose established libraries and provider flows instead of inventing cryptography.”

## 14. Whiteboard, code-reading and scenario exercises

### Exercise 1. Draw the architecture in 60 seconds

Draw browser → FastAPI → data/domain modules. Add React/Zustand/Leaflet inside browser; CSV/GeoJSON/joblib below backend; weather and routing providers to the side. Draw **two labelled scoring branches**: dashboard heuristic and prediction endpoint XGBoost. Mark absence of database/authentication rather than drawing features that are not implemented.

**Say while drawing:** “This branch is the interactive planning workflow. This separate branch runs the fitted model. The provider integration is a service dependency, and each result needs its own provenance.”

### Exercise 2. Calculate a priority score

Given normalised severity 0.8, population 0.5, gap 0.7, rain 0.25 and frequency 0.5, calculate:

```text
0.35*0.8 + 0.25*0.5 + 0.20*0.7 + 0.12*0.25 + 0.08*0.5
= 0.28 + 0.125 + 0.14 + 0.03 + 0.04
= 0.615 -> 61.5 out of 100
```

**Follow-up:** If population normalisation uses the state maximum, can the same raw population get a different normalised value in another state? **Answer:** Yes, because the denominator changes. Cross-state comparability needs a consistent reference.

### Exercise 3. Explain greedy allocation with actual numbers

Illustrative resource: boats. District A requires 10 and has 2; B requires 8 and has 3. State deployable reserve is 9. Assume A is processed first.

```text
A gap = 10 - 2 = 8; allocate min(8,9) = 8; reserve becomes 1
B gap = 8 - 3 = 5; allocate min(5,1) = 1; reserve becomes 0
B remaining shortfall = 4
```

**Say:** “The result honours the reserve cap, but the order favours A. A fairness constraint or different objective could produce a different plan.”

### Exercise 4. Write a clean allocation core

This is illustrative Python pseudocode, not a patch to the application.

```python
def allocate_one(required, local_available, reserve):
    gap = max(0, required - local_available)
    dispatched = min(gap, max(0, reserve))
    remaining_reserve = reserve - dispatched
    unmet = gap - dispatched
    return dispatched, remaining_reserve, unmet
```

**Follow-up:** What should you validate first? **Answer:** Counts are finite nonnegative integers, reserve means genuinely transferable supply, and concurrent committed allocations need durable conservation rather than only local variables.

### Exercise 5. Prevent stale React responses

**Explain, not memorise:** Assign a request sequence number or selection token before starting a request. On completion, commit the result only if the token still matches the active request. Alternatively cancel older work using an AbortController supported by the client. Guard both dashboard and geometry calls and handle cancellation separately from user-visible errors.

**Follow-up:** Why does merely checking that the component is mounted fail? **Answer:** The component can remain mounted while its selected state changes, so a mounted flag alone cannot identify which response is current.

### Exercise 6. Fix the ML preparation design on a whiteboard

```text
Versioned raw data -> validated target and units -> group/deduplicate
-> split independent events/time groups
-> fit imputation and any transformations on train only
-> train candidates -> evaluate untouched relevant test cases
-> save pipeline + feature schema + versions + evaluation report
```

**Follow-up:** Where does synthetic augmentation belong? **Answer:** If justified, create it within the training side only and keep related records grouped. It must not make the evaluation set look more independent than it is.

### Exercise 7. Define a trustworthy result contract

Proposed example, not an existing response schema:

```json
{
  "district_id": "stable-source-code",
  "snapshot_id": "versioned-input-snapshot",
  "scoring_method": "heuristic-or-xgboost",
  "model_version": null,
  "weather_source": "simulated",
  "weather_observed_at": null,
  "generated_at": "UTC timestamp",
  "severity_score": 6.5,
  "risk_policy_version": "policy-v1"
}
```

**Say:** “These fields make results traceable and tell the UI what it can honestly claim. The same snapshot and policy can be reused in detail and export.”

### Exercise 8. Design persistent allocation approval

**Proposed flow:** Calculate proposal → reviewer inspects snapshot/version → authorised approval validates current stock → transaction reserves stock → queue dispatch instruction → record acknowledgement and audit trail.

**Cross-question:** What if the user clicks Approve twice? **Answer:** Use an idempotency key and a unique operation record so retrying the same intent cannot reserve inventory twice.

### Exercise 9. Review a CSV row

Open the report source and answer: Which column holds historical severity? Which holds adjusted severity? Do team allocation and cost come from the allocator? Does a probability field mean calibrated probability? Could the displayed preview have a different snapshot?

**Expected answer:** Distinguish historical and adjusted values; point out the two wrong mappings; explain heuristic probability; explain independent recomputation. Do not treat `test_report.csv` as model evaluation evidence.

### Exercise 10. Five boundary cases to discuss

1. Severity just below and at a threshold: verify one documented classification policy.
2. District name shared by two states: require state-aware identity everywhere.
3. Provider succeeds but data is old: source success does not establish freshness.
4. Empty or zero-population data: avoid division by zero and do not imply valid planning.
5. Multiple simultaneous dispatch approvals: use persisted stock/version checks and atomic updates.

## 15. Demonstration plan and preparation schedule

### 15.1 A five-minute demonstration

| Time | Action | What to say |
|---|---|---|
| 0:00–0:30 | Introduce problem and scope | “This is a planning prototype with explicitly separate heuristic and ML paths.” |
| 0:30–1:15 | Select a state and inspect district map | “The backend cleans the source data and serves an aggregate dashboard payload.” |
| 1:15–2:00 | Open an alert | “Rules identify advisory conditions; detail includes estimated needs and reference data.” |
| 2:00–2:45 | Show resources | “Greedy allocation uses modelled demand and supply and has no global optimality guarantee.” |
| 2:45–3:30 | Request a route | “This source label identifies road-provider output or the approximate fallback.” |
| 3:30–4:15 | Show `/docs` and prediction request | “This separate endpoint invokes the 12-feature XGBoost pipeline.” |
| 4:15–5:00 | Show export and next steps | “CSV exists; current field-mapping issues need correction. My next milestone is consistent snapshot-based results.” |

Do not expose `.env` values during screen sharing. Check the demo beforehand with your intended keys/network, but be ready to explain simulated paths truthfully. Do not promise a specific prediction value when simulation is random.

### 15.2 If the interview is tomorrow

1. **45 minutes:** Memorise verified facts and rehearse the 30-second and 90-second introductions. Fill personal ownership details.
2. **45 minutes:** Trace the state-selection path and separate prediction path in code. Draw the architecture without looking.
3. **60 minutes:** Learn the 12 features, regression versus classification, heuristic probability and validation limitations.
4. **45 minutes:** Practise priority arithmetic, greedy allocation, routing fallbacks and alert rules.
5. **45 minutes:** Review React state/hooks and FastAPI request handling. Explain CORS versus authentication.
6. **45 minutes:** Rehearse cross-question chains 2, 4, 5, 6 and 8, then run a short demo.

### 15.3 A seven-day deeper plan

| Day | Focus | Output you should produce yourself |
|---|---|---|
| 1 | Project story and personal ownership | A recorded 90-second explanation and accurate contribution card |
| 2 | Architecture and React | A hand-drawn diagram and click-to-response walkthrough |
| 3 | Backend and data | Endpoint explanations and a cleaning walkthrough |
| 4 | ML and evaluation | Feature list, training/inference explanation, leakage-safe evaluation design |
| 5 | Decisions and geography | Priority worked example, allocation example, route/map limitations |
| 6 | Security and system design | Proposed auth/data architecture clearly labelled as future work |
| 7 | Mock interview | Thirty random questions, five cross-chains and a five-minute demonstration |

### 15.4 How to score your own answer

Give yourself one point each for: correct main point; concrete file/function example; rationale; limitation/tradeoff; concise spoken delivery. A five-point answer usually starts direct, then gives evidence, rather than reciting every technology.

If you only know a definition, ask yourself: Where is it used? What input does it take? What does it return? What could fail? How would I verify that? If you can answer those five questions, you are ready for many follow-ups even when the exact question is unfamiliar.

### 15.5 Last-minute memory card

```text
PROJECT: flood-risk and relief-planning prototype
STACK: React 19 / Vite / Zustand / Leaflet / Recharts / Tailwind
BACKEND: FastAPI / Uvicorn / Python / pandas / NumPy
ML: 12 inputs -> StandardScaler -> XGBRegressor -> Severity_Score
DATA: 816 raw rows -> 732 unique district/state pairs; 37 source labels
API: 16 domain operations + root + health
ML SPLIT: raw 80/20; 652/164; seed 42; duplicate/leakage concerns
MODEL: 200 trees, depth 6, rate .05, row/features .8/.8
DASHBOARD: heuristic severity + simulated weather, not XGBoost
PRIORITY: 35 severity + 25 population + 20 gap + 12 rain + 8 frequency
ALLOCATION: greedy by severity; estimated inventory; no active PuLP
ROUTING: ORS driving-car or Haversine approximation; no flood closures
NOT IMPLEMENTED: DB, login, JWT, bcrypt, OAuth, OTP, real dispatch
DO NOT QUOTE: invented accuracy, calibrated probability, production impact
```

## 16. References, verification scope and rebuilding the document

### 16.1 What was verified for this guide

The guide was prepared by reading the frontend dependency declarations and source, all backend router registrations, startup/configuration, model and decision modules, weather/routing/alert services, data files and deployment configuration. The raw CSV counts and runtime-cleaned counts were checked with pandas and the actual loader. Importing the FastAPI application and inspecting its registered routes established the 16 domain API operations; this inspection did not run external-provider startup verification.

A saved joblib artefact exists. Its presence proves an artefact is available, not which dataset/version trained it or its accuracy. The model was not retrained to manufacture an interview score. Provider availability, actual cloud deployment, personal authorship, dataset licence and original target definitions are outside what this source inspection establishes.

`project_evidence.json` and `verify_project.py` beside this guide record reproducible project counts and checks. The verification script does not read secret `.env` values, run provider requests or retrain the model.

### 16.2 Primary references for further study

Use project files for implementation claims. The linked documentation supports general concepts and may describe newer versions than this repository uses.

- React component and state fundamentals: [React quick start](https://react.dev/learn).
- Python API framework roles: [FastAPI features](https://fastapi.tiangolo.com/features/).
- Boosted-tree concepts: [XGBoost model introduction](https://xgboost.readthedocs.io/en/stable/tutorials/model.html).
- Leakage and preprocessing: [scikit-learn common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html).
- GeoJSON layer handling: [Leaflet GeoJSON guide](https://leafletjs.com/examples/geojson/).
- Runtime concepts: [Node.js introduction](https://nodejs.org/learn/getting-started/introduction-to-nodejs).
- Middleware: [Express guide](https://expressjs.com/en/guide/using-middleware/).
- Document data modelling: [MongoDB documentation](https://www.mongodb.com/docs/manual/data-modeling/).
- Token claims format: [JWT RFC 7519](https://www.rfc-editor.org/rfc/rfc7519.html).
- Password handling: [OWASP password storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html).
- Authentication controls: [OWASP authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html).
- Delegated-authorisation security: [OAuth RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html).

### 16.3 Files and rebuild commands

- `DRMS_Project_Interview_Guide.docx`: editable Word document with navigation and diagrams.
- `DRMS_Project_Interview_Guide.pdf`: printable copy of the complete guide.
- `DRMS_Project_Interview_Guide.html`: searchable browser copy with section navigation.
- `DRMS_Project_Interview_Guide.md`: editable source for the guide.
- `DRMS_Architecture.png` and `DRMS_Request_Flow.png`: standalone diagrams.

From the repository root:

```powershell
python docs/drms-interview/verify_project.py
python docs/drms-interview/build_guide.py --pdf
```

The builder uses python-docx, Pillow and BeautifulSoup4, plus installed Chrome or Edge for PDF printing. All generated deliverables stay in this guide's directory. The existing donation guide remains a separate document.
