# DRMS / INDMS — 4-Minute Video Demonstration Script & Presenter Guide

**Project:** India National Disaster Management System (INDMS) / DRMS Flood Dashboard  
**Format:** Video Walkthrough & Feature Demonstration  
**Target Duration:** Exactly 4:00 (240 seconds)  
**Speaking Pace:** ~135 words per minute (Comfortable, authoritative delivery)  
**Recommended Demo State:** **Assam** (Offers rich district polygons, active high-severity alerts, weather feeds, and routing nodes)

---

## 🛠️ Pre-Recording Checklist

Before starting your screen capture:
1. **Backend Server:** Running on `http://localhost:8000` (`uvicorn app:app --reload --port 8000`).
2. **Frontend Dev Server:** Running on `http://localhost:5173` (`npm run dev`).
3. **Display Settings:** Set browser resolution to 1080p (`1920x1080`) at **90%** or **100% zoom** so all KPI cards and map layers fit smoothly without clipping.
4. **Initial State:** If already logged into a state, click **"Change State"** at the top of the sidebar so you start clean on the **State Selector Screen**.
5. **Audio:** Ensure your microphone is level-checked and test audio for 5 seconds before recording.

---

## 🎬 Master Scene-by-Scene Script

```
================================================================================
SCENE 1: Introduction & State Selection Portal
================================================================================
Timestamp:    0:00 – 0:25 (25 Seconds)
Screen/Route: State Selector Landing Screen (http://localhost:5173/)
Visual Cues:
  • Start on the full state grid showing cards with HIGH, MEDIUM, LOW badges.
  • Smoothly move cursor to the search box at the top.
  • Type "Assam" in the search box to demonstrate dynamic filtering.
  • Hover over the Assam card showing "35 districts" and "HIGH" risk.
  • Click the Assam card to transition into the state dashboard.

VOICEOVER / SCRIPT:
"Welcome to the demonstration of the India National Disaster Management System —
an end-to-end AI-powered flood forecasting, severity mapping, and emergency
relief optimization platform.

Managing catastrophic flood events requires real-time coordination across
hundreds of administrative units. The system monitors 36 states and Union
territories, categorizing baseline regional vulnerability.

Let's begin by filtering and selecting Assam, one of India’s most flood-critical
zones, to access live operational telemetry."
================================================================================
```

```
================================================================================
SCENE 2: Executive Dashboard & Real-Time KPI Telemetry
================================================================================
Timestamp:    0:25 – 0:55 (30 Seconds)
Screen/Route: Dashboard Overview (http://localhost:5173/)
Visual Cues:
  • Glide the mouse pointer smoothly across the top 6 KPI cards from left to right:
      1. Total Population
      2. Potentially Affected (Modeled)
      3. Critical Districts (Red count)
      4. Avg Resource Gap (%)
      5. Estimated Relief Cost (in Crores ₹)
      6. Active Alerts count
  • Point to the top Active Alert Strip with "VIEW →" tags.
  • Highlight the right sidebar widgets: "Priority Ranking" (showing RED/ORANGE
    emergency level) and "Resource Status" progress bars.

VOICEOVER / SCRIPT:
"Once inside the state command center, operational leadership receives an
immediate situational briefing.

At the top, our high-impact KPI strip aggregates total population at risk,
modeled affected citizens, critical districts, and the real-time estimated
relief budget — currently calculated in Crores.

On the right panel, our priority ranking engine classifies state emergency
levels from Green to Red, while the resource status bars track pool depletion
across NDRF rescue teams, inflatable boats, and mobile clinics."
================================================================================
```

```
================================================================================
SCENE 3: Interactive GIS Choropleth Map & ML Prediction
================================================================================
Timestamp:    0:55 – 1:35 (40 Seconds)
Screen/Route: Dashboard Map Area (http://localhost:5173/)
Visual Cues:
  • Hover over 2-3 different colored districts on the Leaflet map.
  • Show how the sticky tooltip reveals: District Name, Severity Score, Population.
  • Click on a high-severity red district (e.g., Kamrup or Dhemaji).
  • Show that clicking highlights the district boundary with a thick blue stroke
    and updates the active district context across the dashboard.
  • Point cursor to the bottom-right legend (Critical 7+, High 5–7, Medium 3–5, Low 0–3).

VOICEOVER / SCRIPT:
"At the core of the dashboard is an interactive Leaflet GIS choropleth map powered
by over 490 boundary polygons.

Districts are dynamically color-coded by our machine learning prediction pipeline.
Under the hood, an XGBoost model evaluates multi-dimensional vectors — including
monsoon anomalies, elevation gradient, and historical flood frequency — to generate
a granular severity score from 0 to 10.

Hovering over any district provides instantaneous severity and census diagnostics,
while clicking focuses the emergency view directly onto that administrative unit."
================================================================================
```

```
================================================================================
SCENE 4: Real-Time Weather Intelligence Monitor
================================================================================
Timestamp:    1:35 – 2:05 (30 Seconds)
Screen/Route: Weather Monitor (http://localhost:5173/weather)
Visual Cues:
  • Click "Weather" in the left navigation sidebar.
  • Highlight the status badge: "🟢 Live data from OpenWeather API".
  • Move cursor across the top 5 weather summary KPIs:
      - Average Rainfall (mm)
      - Max Rainfall (highlighting top district)
      - Heavy Rain count (>50mm)
      - Average Humidity
      - Average Temperature
  • Slowly scroll down through the district meteorological cards.

VOICEOVER / SCRIPT:
"Moving to the Weather Monitor tab, the system integrates live meteorological
telemetry using OpenWeather API integration with intelligent fallback logic.

Decision-makers can immediately spot rain anomalies across the state. The summary
panel highlights average precipitation, heavy rainfall danger zones exceeding
50 millimeters, and maximum rainfall spikes.

Each district card presents real-time temperature, humidity, and precipitation
intensity, giving early warning hours before river basins overflow."
================================================================================
```

```
================================================================================
SCENE 5: Deep-Dive Analytics & Vulnerability Analysis
================================================================================
Timestamp:    2:05 – 2:40 (35 Seconds)
Screen/Route: Analytics (http://localhost:5173/analytics)
Visual Cues:
  • Click "Analytics" in the left sidebar.
  • Point to the 3 Recharts visualizers:
      1. Severity Distribution (histogram)
      2. Rainfall Trend against monsoon thresholds
      3. Resource Gap Analysis chart
  • Scroll down to the District Data Table.
  • Click on the "Severity" column header to toggle ascending/descending sort.
  • Type a district letter or name in the table search bar.

VOICEOVER / SCRIPT:
"The Analytics suite translates complex disaster telemetry into actionable visual
models.

Three dedicated charts break down the state profile: the severity distribution
histogram, rainfall trends against monsoon thresholds, and the district resource
gap index.

Below the visualizers is an interactive analytical matrix. Incident commanders
can filter, search, and sort every district by population density, flood recurrence
frequency, or infrastructure deficit, ensuring evidence-based tactical decisions."
================================================================================
```

```
================================================================================
SCENE 6: Algorithmic Resource Allocation & Optimization (PuLP)
================================================================================
Timestamp:    2:40 – 3:15 (35 Seconds)
Screen/Route: Resource Allocation (http://localhost:5173/resources)
Visual Cues:
  • Click "Resources" in the left sidebar.
  • Point to the 5 top resource pool meters:
      - 🚑 Rescue Teams
      - 🚤 Inflatable Boats
      - 🏥 Medical Units
      - 🚁 Helicopters
      - ⛺ Relief Camps
  • Highlight how each card shows Deployed vs Total Pool with a colored capacity bar.
  • Scroll through the "District Allocation Plan" table showing Required vs Allocated.

VOICEOVER / SCRIPT:
"During a crisis, resource hoarding or shortages cost lives. The Resources tab
eliminates guesswork using linear programming optimization powered by PuLP.

Instead of arbitrary manual distribution, our optimization algorithm calculates
exact demand constraints against available state reserves.

As seen in the allocation matrix, rescue teams, power boats, mobile clinics, and
airlift helicopters are prioritized to districts facing the steepest vulnerability
curves, maximizing citizen safety within strict operational budgets."
================================================================================
```

```
================================================================================
SCENE 7: Smart Emergency Dispatch Routing (ORS)
================================================================================
Timestamp:    3:15 – 3:45 (30 Seconds)
Screen/Route: Dispatch Routing (http://localhost:5173/routing)
Visual Cues:
  • Click "Routing" in the left sidebar.
  • In the "From" dropdown, select the State Dispatch Hub (e.g. Guwahati NDRF Base).
  • In the "To" dropdown, select a flood-hit district (e.g. Kamrup or Barpeta).
  • Select Vehicle Type: "Truck" or "Helicopter".
  • Click the "Calculate Route" button.
  • Point to the rendered blue routing polyline on the map.
  • Show the computed statistics card: Road Distance (km), Travel Time (hrs/mins),
    and Estimated Logistics Cost (₹).

VOICEOVER / SCRIPT:
"Once assets are allocated, logistics deployment is governed by the Dispatch
Routing engine, integrated with OpenRouteService GIS APIs.

Here, response managers select a dispatch center, target district, crew size,
and transport mode — whether heavy relief truck or air ambulance.

With one click, the system computes the optimal navigable trajectory, projecting
precise road distance, transit duration, en-route weather safety, and logistics
fuel cost."
================================================================================
```

```
================================================================================
SCENE 8: Alert Desk, AI Drill-Down Modal & Reports
================================================================================
Timestamp:    3:45 – 4:25 (40 Seconds)
Screen/Route: Alerts (http://localhost:5173/alerts) & Reports (http://localhost:5173/reports)
Visual Cues:
  • Click "Alerts" in the sidebar. Click the "CRITICAL" filter button.
  • Click "VIEW DETAILS" on a Critical Alert: the rich AlertDetailModal opens!
  • Inside modal:
      - Point to the District Mini-Map showing highlighted polygon.
      - Point to the XGBoost Prediction Explanation (Severity Score, Probability %).
      - Point to Water Infrastructure (dams, rivers) and Recommended Action Plan.
  • Click the modal close button (X).
  • Click "Reports" in the sidebar.
  • Click the "Download CSV Report" button to trigger file download.

VOICEOVER / SCRIPT:
"In the Alert Management desk, triage teams filter active alerts by criticality.

Opening any alert unlocks our AI Explainability Modal. It details the XGBoost
feature weightings, river basin vulnerabilities, dam water levels, and actionable
contingency protocols. From here, teams can instantly launch dispatch routes or
download localized incident briefs.

Finally, in Reports & Export, administrators can download comprehensive, 25-column
state assessment reports with a single click for inter-agency disaster debriefing."
================================================================================
```

```
================================================================================
SCENE 9: Conclusion & Architectural Summary
================================================================================
Timestamp:    4:25 – 4:40 (15 Seconds)
Screen/Route: Return to Dashboard (http://localhost:5173/)
Visual Cues:
  • Click "Dashboard" to return to the interactive map.
  • Leave the camera steady on the full-screen choropleth map.
  • Fade out smoothly.

VOICEOVER / SCRIPT:
"By fusing FastAPI, XGBoost machine learning, linear programming optimization,
and responsive GIS mapping, this platform delivers rapid, life-saving intelligence
before, during, and after flood crises.

Thank you for watching."
================================================================================
```

---

## ⏱️ Quick Timing & Page Navigation Matrix

| Time | Duration | Route / Page | Key Features Shown | Target Word Count |
| :--- | :--- | :--- | :--- | :--- |
| **0:00 – 0:25** | 25s | State Selector (`/`) | 36 States Grid, Search Filter, Risk Tagging | 55 words |
| **0:25 – 0:55** | 30s | Dashboard (`/`) | 6 KPI Cards, Priority & Resource Sidebars | 65 words |
| **0:55 – 1:35** | 40s | Dashboard Map | Leaflet Choropleth, Tooltips, XGBoost ML Score | 85 words |
| **1:35 – 2:05** | 30s | Weather (`/weather`) | OpenWeather Telemetry, Precipitation, Extremes | 65 words |
| **2:05 – 2:40** | 35s | Analytics (`/analytics`)| Severity & Trend Charts, Sorted Data Table | 75 words |
| **2:40 – 3:15** | 35s | Resources (`/resources`)| PuLP Optimization, Asset Pools, Allocation | 75 words |
| **3:15 – 3:45** | 30s | Routing (`/routing`) | OpenRouteService, Turn-by-Turn ETA & Cost | 65 words |
| **3:45 – 4:25** | 40s | Alerts & Reports | AI Explainability Modal, Infra, CSV Export | 85 words |
| **4:25 – 4:40** | 15s | Dashboard (`/`) | Tech Stack Summary & Closing | 35 words |
| **Total** | **4:00** | **All 8 Pages** | **Full System Demonstration** | **~560 words** |

---

## 💡 Evaluator & Viva Q&A Cheat Sheet

If presenting this to professors, evaluators, or project reviewers, keep these technical answers ready:

1. **How is the ML severity score computed?**
   - *Answer:* We trained an **XGBoost Regressor** on historical national flood datasets (`national_unified_dataset.csv`). Features include annual rainfall anomaly, monsoon precipitation, historical flood frequency, population density, and local drainage infrastructure.
2. **How does resource allocation avoid bias or bottlenecks?**
   - *Answer:* We formulate resource distribution as a **Linear Programming (LP) optimization problem** using Python's `PuLP` library. The objective function maximizes district coverage weighted by severity and population vulnerability, subject to fixed state resource limits.
3. **How are routing coordinates and obstacles handled?**
   - *Answer:* District centroids and state emergency dispatch centers are mapped to GIS coordinates. We query the **OpenRouteService (ORS) API** for real road distance and travel times, with an automated geometric fallback calculation if network connectivity fails.
4. **How are map boundaries rendered without lag?**
   - *Answer:* The frontend loads optimized GeoJSON polygon features with dynamic memoization in React-Leaflet, ensuring 60 FPS panning, hover inspection, and zero re-render overhead.
