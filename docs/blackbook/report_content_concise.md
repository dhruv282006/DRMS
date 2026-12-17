# CHAPTER 1: INTRODUCTION

## 1.1 Introduction

Flood-response planning connects hazard, population exposure, relief capacity and practical dispatch arrangements. Information held in separate tables and maps makes these relationships difficult to inspect. The Disaster Relief Management System (DRMS) provides a district-oriented workflow: select a state, inspect risk indicators, review priorities and alerts, examine estimated resource gaps, estimate a route and export a report.

Two project artefacts inform this report. The supplied research manuscript describes 33 Assam districts using XGBoost classification, K-Means clustering, SHAP explanations and a Streamlit interface [1]. The reviewed repository implements React/FastAPI, numerical XGBoost regression and additional planning modules [2]. Their methods and results are distinguished throughout. Research images retain source attribution.

The repository contains 816 raw records and 40 columns; serving-time cleaning retains 732 district/state pairs across 37 source geographic labels. Those labels include historical administrative names. Tabular coverage establishes browsing capability, while predictive validity and operational effectiveness require separate evaluation.

## 1.2 Motivation

Relief coordinators need to understand which districts require attention, why they were ranked and how limited resources affect the plan. DRMS places these outputs within a common geographic context. Its modular interface also supports academic investigation of data preparation, prediction, explanation and allocation. Clear source labels are essential because historical observations, simulated rainfall and estimated inventories represent different kinds of evidence.

## 1.3 Problem Definition

The project aims to organize district-level flood information and translate it into inspectable risk indicators, priorities, estimated resource gaps and transport information. The system must accept geographic selections, expose prediction and reporting interfaces, and demonstrate its workflow when optional providers are unavailable. Intended users include analysts, relief coordinators and academic reviewers.

The reviewed implementation does not provide verified warehouse stock control, autonomous emergency dispatch or inundation simulation. It uses local files without an operational database or authentication subsystem. Recommendations therefore require human review against actual demand, inventory and access conditions.

## 1.4 Existing Systems

Historical inventories support record inspection; hazard maps communicate spatial risk; predictive models estimate defined targets; and constrained logistics models allocate limited resources. Assam hazard-zoning research [3], XGBoost [4], SHAP [5], K-Means [6] and disaster-allocation research [7] inform different parts of this pipeline. Their tasks and metrics are not interchangeable. DRMS contributes an integrated demonstration connecting these analytical ideas to a district-based interface.

## 1.5 Lacunae in Existing Systems

Hazard assessment, explanation and resource planning often depend on different datasets and objectives. A useful hazard map does not establish resource demand, and an allocation algorithm requires reliable stock. The supplied study has sparse inventory and very few HIGH-severity observations. The current application broadens browsing coverage but retains modeled resources, simulated dashboard weather and inconsistent scoring paths. These gaps motivate traceable data contracts and independent validation.

## 1.6 Relevance of the Project

DRMS demonstrates how district identifiers can link historical indicators, maps, predictions, planning rules and downloadable records. It is relevant to disaster informatics and software engineering education. The evaluation establishes local functionality; reductions in losses, response time, expenditure or emissions have not been measured.

## 1.7 Alignment with the United Nations SDGs

The following alignment expresses intended contributions to preparedness and education, using the official UN targets [8], [9]. Field outcomes remain unmeasured.

@table Table 1.1: SDG alignment and evidence
| SDG targets | DRMS contribution | Available evidence |
| 11.5 and 11.b: disaster resilience and integrated planning | District maps, alerts and planning summaries | Implemented screens and API outputs; disaster-loss reduction unmeasured |
| 13.1 and 13.3: resilience and climate awareness | Scenario exploration and rainfall-related explanations | Demonstration workflow; institutional capacity impact unmeasured |

# CHAPTER 2: LITERATURE SURVEY AND ANALYSIS

## 2.1 Brief Overview of the Literature Survey

The focused survey covers flood hazard assessment, structured-data prediction, model interpretation, district grouping and constrained resource allocation. The supplied DRMS manuscript is the project-specific foundation. Primary method papers and publisher records inform the comparison below. This engineering review is not an exhaustive systematic review.

## 2.2 Related Works and Research Papers Referred

The supplied study uses 33 Assam districts and 47 attributes, an XGBoost classifier with 200 trees of depth 3, four K-Means clusters and SHAP interpretation [1]. It reports approximately 79% classification accuracy and a silhouette score of 0.336. Its confusion matrix and printed class metrics conflict; Section 7.2 examines that discrepancy. These reported study results do not validate the current national regressor.

@table Table 2.1: Literature review and project inference
| Reference | Contribution | Application and boundary |
| DRMS manuscript [1] | Classification, clustering, SHAP and relief baseline | Research foundation; small sample and inconsistent class metrics |
| Singha et al. [3] | Assam flood hazard zoning using 22 conditioning factors and ML | Geographic context; hazard mapping differs from dispatch allocation |
| Chen and Guestrin [4] | Scalable gradient tree boosting | Structured-data prediction; local accuracy still needs evaluation |
| Lundberg and Lee [5] | Additive feature attribution | Explains predictions; rule-generated text is a different mechanism |
| MacQueen [6] | Partitioning multivariate observations | District grouping; cluster numbers need domain interpretation |
| Kapukaya and Satoglu [7] | Multi-objective stochastic disaster allocation | Motivates explicit demand, inventory and allocation constraints |
| James et al. [10] | Statistical learning and model assessment | Supports independent testing and leakage-aware validation |

XGBoost supports both classification and regression. The study and repository use different tasks, so classification accuracy cannot be assigned to the regressor. Similarly, clustering describes feature similarity rather than a calibrated risk probability. SHAP can explain a model's associations but does not establish causal effects or repair biased data.

## 2.3 Patent Search

The original technical review on 19 November 2026 identified “Predicting and managing impacts from catastrophic events,” US20130332474A1, as related prior disclosure [11]. It connects catastrophic-impact modelling with response allocation. This does not establish a patent held by the DRMS team.

@table Table 2.2: Related patent-publication search record
| Item | Record |
| Search terms | Disaster response resource allocation; catastrophic event impacts |
| Publication | D. Glaubman et al.; US20130332474A1; 12 December 2013 |
| Related grant | US10445303B2; published 15 October 2019 |
| Record consulted | https://patents.google.com/patent/US20130332474A1/en |
| Search boundary | Espacenet retrieval unsuccessful; legal status, claim scope and freedom to operate not assessed |

## 2.4 Inference Drawn

A defensible pipeline gives data preparation, prediction, interpretation and allocation separate contracts. Risk indicators can guide attention, but allocation additionally requires demand and availability. DRMS consequently uses inspectable intermediate outputs and identifies where empirical data are replaced by assumptions. Consistent scoring and independent evaluation take priority over additional algorithm complexity.

## 2.5 Comparison with Existing Systems

@table Table 2.3: Functional comparison of approaches
| Approach | Strength | DRMS connection |
| Spreadsheet or historical inventory | Simple inspection and interchange | Shared district identifiers, filtering and CSV export |
| Hazard map | Spatial context | Linked map, alerts and district indicators |
| Prediction model | Defined analytical estimate | Dedicated prediction API and presentation layer |
| Constrained logistics model | Explicit stock and objective trade-offs | Future extension; current allocation is greedy |
| Supplied research prototype | Focused Assam experiment | Research context alongside broader application browsing |

These are functional comparisons rather than a benchmark establishing superiority over operational systems. Comparable performance requires the same dataset, target and resource constraints.

## 2.6 Feasibility Analysis

### 2.6.1 Technical feasibility

The dataset fits in memory on a development computer. FastAPI, React and a saved joblib model support local operation, confirmed by the existing API checks and successful frontend build. Optional weather and routing providers require configuration; disclosed simulation and distance fallbacks support demonstrations. Production use would additionally require monitoring, persistence and controlled access.

### 2.6.2 Economic and financial feasibility

Existing computers and available development libraries support academic implementation. The following is an internal planning allowance, without procurement invoices or provider quotations.

@table Table 2.4: Illustrative academic budget
| Item | Allowance, INR | Basis |
| Existing hardware and local tools | 0 additional | Reuse equipment; review redistribution licences |
| Optional hosting and API services | 2,000 | Planning reserve |
| Printing and binding | 1,500 | Submission reserve |
| Contingency | 500 | Documentation and demonstration |
| Total | 4,000 | Estimate; actual expenditure not recorded |

### 2.6.3 Cost-effectiveness analysis

The common interface may reduce manual reconciliation. A future comparison should measure task completion time and interpretation errors against a spreadsheet workflow. Monetary savings and return on investment cannot be calculated without baseline effort and deployment costs.

### 2.6.4 Operational feasibility and risk mitigation

State selection and seven application views provide a practical browser workflow. Principal risks are missing or duplicate records, estimated inventories, provider failure and inconsistent scoring. Current mitigations include name normalization, deduplication and fallback responses. Priority improvements are provenance records, verified stock, a common scoring contract and clear simulation labels. Public deployment also requires authentication and access controls.

### 2.6.5 Environmental and sustainability feasibility

Startup caches, saved-model inference and reuse of existing hardware avoid unnecessary repeated work for this dataset. Energy and emissions were not measured. Section 7.7 provides a bounded assessment and improvement targets rather than claiming environmental savings.

### 2.6.6 Legal, ethical and privacy feasibility

The reviewed workflow uses district aggregates rather than beneficiary records. Source licences, boundary permissions and provider conditions still require documentation. Population-weighted priorities should be checked for unfair effects on smaller or poorly recorded districts. The supplied conference certificate establishes presentation participation; final proceedings publication is not confirmed by that certificate.

## 2.7 Expected Outcomes and Deliverables

Deliverables comprise the district dashboard, prediction API, geographic service, alerts, estimated allocation and route outputs, CSV reporting, and this documented research comparison. Demonstrated software execution is distinguished from independent predictive validity and operational effectiveness.

# CHAPTER 3: REQUIREMENT GATHERING FOR THE PROPOSED SYSTEM

## 3.1 Introduction to Requirement Gathering

Requirements were reconstructed from the manuscript, repository documentation, code and observed behaviour. No formal stakeholder interviews were supplied. Analysts need consolidated indicators; coordinators need transparent resource and route assumptions; reviewers need traceable methods and evidence.

## 3.2 Functional Requirements

@table Table 3.1: Functional requirements and acceptance evidence
| ID | Required function | Acceptance evidence |
| FR-01 | Search and select source state/UT labels | Catalogue and selector |
| FR-02 | Retrieve districts and state summary | Identifiers, count and aggregates |
| FR-03 | Present an integrated dashboard | Summary, map, ranking, resources and alerts |
| FR-04 | Display weather and source status | Current/forecast objects and fallback labels |
| FR-05 | Predict district severity | Bounded numerical output and category |
| FR-06 | Rank districts | Weighted scores and action windows |
| FR-07 | Estimate demand and allocate resources | Five categories, gaps and pool conservation |
| FR-08 | Estimate a dispatch route | Distance, duration, cost and source |
| FR-09 | Generate alerts | Ordered alerts and district details |
| FR-10 | Serve geographic boundaries | GeoJSON FeatureCollection |
| FR-11 | Export a state report | CSV with 25 named columns |
| FR-12 | Explain a district alert | Context, factors and resource requirements |

## 3.3 Non-Functional Requirements

@table Table 3.2: Non-functional requirements and status
| Requirement | Evidence or remaining work |
| Responsiveness | Dashboard: one offline TestClient request at 30.30 ms; repeated HTTP/load benchmark pending |
| Resilience | Weather and route fallbacks exercised with credentials disabled |
| Structured errors | Unknown entities and malformed inputs returned tested 404/422 responses |
| Allocation integrity | Five-category pool conservation passed |
| Usability and accessibility | Eight screens captured; formal user and accessibility studies pending |
| Consistency and reproducibility | Shared scoring, source versions and experiment lineage remain incomplete |
| Security | Typed inputs and configured CORS; authentication and role permissions pending |

The proposed two-second local dashboard target needs a repeatable benchmark. A single in-process observation does not establish performance for remote or concurrent users.

## 3.4 Hardware, Software and Tools Utilized

A development computer, modern browser and Python/Node.js runtimes are required. A multicore processor and approximately 8 GB RAM are suggested planning provisions, not measured minimum specifications.

@table Table 3.3: Repository technologies
| Layer | Technology | Role |
| Browser interface | React ^19.2.5; React Router; Zustand | Components, navigation and shared state |
| Build and styling | Vite ^8.0.10; Tailwind CSS ^4.2.4 | Bundling and presentation |
| Maps, charts and HTTP | Leaflet; Recharts; Axios | Geographic display, analytics and requests |
| API service | FastAPI 0.115.0; Uvicorn 0.30.6 in requirements | Typed endpoints and ASGI server |
| Data and ML | Pandas, NumPy, scikit-learn, XGBoost, joblib | Preparation, regression and model loading |
| Optional providers | OpenWeather; OpenRouteService | Weather and road-network routes |
| Local storage | CSV, GeoJSON and joblib | Data, boundaries and saved pipeline |
| Verification | TestClient and browser capture | API checks and UI evidence |

Versions follow repository declarations. PuLP is listed but unused by allocation. Operational data are stored in files.

## 3.5 Constraints

Constraints include incomplete provenance, geographic mismatches, modeled inventory, limited study data and inconsistent scoring/feature preparation. Provider accuracy, public deployment, recovery and field acceptance remain unverified.

# CHAPTER 4: PROPOSED DESIGN

## 4.1 Block Diagram of the System

React manages views and shared state; FastAPI coordinates district operations; CSV, GeoJSON and joblib files supply data and model artefacts. Figure 4.1 separates ML inference from the dashboard's heuristic scoring path. The research block diagram provides the conceptual foundation [1]. Its scaling labels do not establish distributed processing in the local application.

![Figure 4.1: Implemented React/FastAPI architecture](architecture.png)

![Figure 4.2: Research block architecture; DRMS paper, Fig. 1, p. 5 [1]](paper_block_architecture.png)

## 4.2 Modular Design of the System

@table Table 4.1: Modules and interfaces
| Module | Input | Responsibility/output |
| Data and geography | CSV, GeoJSON and state label | Cleaned records, catalogue and boundaries |
| Dashboard | State and cached data | Integrated planning payload |
| ML prediction | District and rainfall inputs | Regressed score, category and factors |
| Priority | Severity, population, gap, rain, frequency | Weighted ranking and action windows |
| Resources | District attributes and severity | Demand, modeled pool, allocation and gap |
| Weather and routing | Coordinates and provider configuration | Live-capable responses or disclosed fallback |
| Alerts and reports | District planning outputs | Alert detail and downloadable CSV |
| React presentation | API payloads and user selection | Maps, charts, tables and navigation |

Local Pandas operations implement the current data processing. HDFS, Spark, Hive and Kafka described in the manuscript are proposed scaling directions rather than active dependencies of the reviewed workflow.

## 4.3 Detailed Design

### 4.3.1 Operator interaction and request flow

The user selects a state and navigates Dashboard, Weather, Analytics, Resources, Routing, Alerts and Reports. Zustand retains the selected context. The frontend requests a unified dashboard and retrieves geographic boundaries separately, allowing reuse of the larger geographic payload.

![Figure 4.3: Operator workflow from state selection to CSV export](operator_workflow.png)

### 4.3.2 API contracts

The application exposes 16 domain operations plus service-information and health routes. Related endpoints are grouped below without changing the individual route patterns.

@table Table 4.2: API design and response contracts
| Method | Route pattern | Response |
| GET | /api/states | Source label catalogue |
| GET | /api/states/{state}/districts; /api/states/{state}/summary | District records or historical summary |
| GET | /api/dashboard/{state} | Integrated planning payload |
| GET | /api/weather/status; /api/weather/bulk?state= | Provider status or district weather list |
| GET | /api/weather/district/{district}?lat=&lon= | Current weather and forecast |
| POST | /api/predict | District severity inference |
| GET | /api/priority/{state}; /api/resources/{state} | Rankings or modeled allocation |
| POST | /api/route | Route estimate and source |
| GET | /api/alerts?state=; /api/alert-detail/{state}/{district} | Alerts or district context |
| GET | /api/geojson; /api/geojson/{state} | All or state-filtered boundaries |
| GET | /api/reports/csv?state= | Streaming 25-column CSV |

### 4.3.3 Logical data model

The district/state pair anchors population, historical flood indicators, rainfall normals, vulnerability, gap scores and coordinates. Derived entities include WeatherObservation, SeverityResult, PriorityEntry, ResourcePlan, AlertRecord and RouteEstimate. Most are recomputed per request. Operational stock movements, dispatch acknowledgements and durable decision histories are not stored. A future database needs stable identifiers, timestamps, source versions and audit relationships.

### 4.3.4 Scoring and accountability

Backend thresholds are 2, 4, 6 and 8; the map legend uses different boundaries, including 3, 5 and 7. Historical summary scores and adjusted alert scores also represent different quantities. Priority ranking combines five factors, whereas resource allocation sorts by severity alone. A common contract should state score method, units, source, timestamp and threshold version. Typed requests, private provider configuration and CORS do not replace authenticated roles or audit logging.

## 4.4 Project Scheduling and Tracking

Figure 4.4 gives an indicative 15-week sequence. It is a planning aid rather than a reconstructed effort log. Actual review evidence supplied in the revised PDF is preserved in Appendix I.

![Figure 4.4: Indicative project schedule using relative weeks](gantt.png)

## 4.5 Sustainability by Design Decisions

Startup caches avoid repeated file loading. A unified dashboard coordinates related outputs, state refresh occurs at ten-minute intervals, and saved-model inference avoids repeated training. District aggregates limit personal-data collection. Geographic payload size, the frontend bundle and inconsistent simulated snapshots remain improvement areas; their energy impact has not been measured.

# CHAPTER 5: IMPLEMENTATION OF THE PROPOSED SYSTEM

## 5.1 Methodology Employed for Development

The implemented workflow connects data inspection, district normalization, analytical functions, typed APIs and shared frontend state. Backend startup loads the table, model and geographic index; React retrieves the catalogue and selected-state payload. Local evidence was collected with provider credentials disabled in isolated test/preview processes. Application configuration and the saved model were not changed for report verification.

## 5.2 Algorithms and Flowcharts for Modules Developed

### 5.2.1 District data preparation

The loader trims state labels, removes stray district-name characters, applies configured coordinate repairs and groups by district/state. It retains the highest-population row per pair and fills numeric missing values using medians. Twelve duplicate groups account for 84 extra rows, leaving 732 pairs. Coordinate checks need broader latitude, location and boundary validation.

![Figure 5.1: Runtime data preparation and district-serving workflow](data_workflow.png)

The Assam research workflow instead starts with a 33-district anchor table and merges several inputs. Figure 5.2 reproduces that separate study pipeline [1].

![Figure 5.2: Assam data-engineering flow; DRMS paper, Fig. 3, p. 6 [1]](paper_dataflow.png)

### 5.2.2 XGBoost regression training

The training function reads 816 raw rows, imputes numeric values and constructs 12 predictors. Weather proxies derive from historical rainfall and flood frequency; three receive multiplicative Gaussian noise with mean 1.0 and standard deviation 0.2. Infinite values are replaced and magnitudes clipped.

An 80/20 split with random_state 42 yields 652 training and 164 test rows. StandardScaler and XGBRegressor form the saved pipeline: 200 trees, depth 6, learning rate 0.05, subsample 0.8 and column subsample 0.8. Severity_Score is the target. The code prints test R-squared, but a verified saved evaluation report was not supplied. Unseeded augmentation and raw-row duplicates limit reproducibility and split independence.

![Figure 5.3: Current regression training and inference workflow](ml_workflow.png)

### 5.2.3 Inference and risk interpretation

The prediction route resolves a district and assembles features in the declared order. Missing rainfall inputs use simulation. The declared use_live_weather field does not trigger a provider call in this route. Predicted severity is clamped to 0–10 and converted to a risk category.

The returned flood_probability is the heuristic p = 1 / (1 + exp(−0.8(s − 4.5))). Confidence is also formula-based; neither is an empirical uncertainty estimate. Contributing-factor text uses rules rather than computed SHAP attributions.

### 5.2.4 Dashboard severity adjustment

The dashboard uses historical severity h, simulated rainfall r and stored annual daily average b. It calculates a = r / max(b, 0.01), then s = min(10, h × (0.7 + 0.3 × min(a, 3))). This path does not call XGBoost. Simulation labels a one-hour quantity while using a daily rainfall basis, creating an accumulation-window inconsistency. Affected population is bounded by district population and historical impact, using severity-dependent ratios of 0.12, 0.25, 0.45 or 0.65.

### 5.2.5 Weighted priority ranking

The normalized factors are severity S = s/10, relative state population V, stored gap G, rainfall R capped at 200 mm and frequency F capped at three events/year. The implemented score is P = 100 × (0.35S + 0.25V + 0.20G + 0.12R + 0.08F). Districts are ranked by descending P.

An illustrative fixture with s = 8, population 200,000, state maximum 400,000, gap 0.5, rainfall 100 and frequency 1.5 yields P = 60.50. Action windows are two hours for CRITICAL, six for HIGH, twelve for MEDIUM and twenty-four otherwise. These are policy rules rather than response guarantees.

### 5.2.6 Resource estimation and greedy allocation

Capacity is estimated from population × 0.001, multiplied by 1.5 when the urban-rural ratio exceeds 0.5, then adjusted with category divisors and minimum capacities. Demand uses affected population A = historical impact population × severity/10, divided by 1,000, 5,000, 2,000, 10,000 and 50,000 for rescue teams, boats, medical units, camps and helicopters respectively.

The state pool equals 1.5 times summed modeled district capacities. Districts are processed by descending severity. For each category, allocation is min(unfilled local gap, remaining pool), followed by a pool update. PuLP is not called. This is a greedy heuristic, without an optimality result.

![Figure 5.4: Greedy allocation and residual-gap calculation](allocation_workflow.png)

@table Table 5.1: Illustrative one-district allocation fixture
| Category | Required | Local | Pool allocation | Remaining gap |
| Rescue teams | 40 | 6 | 9 | 25 |
| Boats | 8 | 1 | 1 | 6 |
| Medical units | 20 | 3 | 4 | 13 |
| Relief camps | 4 | 1 | 1 | 2 |
| Helicopters | 2 | 1 | 1 | 0 |

The fixture has 46 unmet units out of 74 required, producing 62.2% combined gap. Adding unlike category units is an implementation diagnostic, not a welfare measure. Coverage counts districts below 50% combined gap; it does not mean full demand satisfaction. The modeled pool is not audited stock.

### 5.2.7 Weather, routes and transport estimates

OpenWeather integration supports current/forecast retrieval and 6-, 12- and 24-hour rain buckets. Bulk live calls cover an initial subset before fallback; dashboard rainfall remains simulated. Routing attempts OpenRouteService, otherwise using 1.35 × Haversine distance and 40 km/h. Resource transport separately uses a 1.30 distance factor.

Estimated cost combines distance × 10, team size × 500 and affected population × 2; these coefficients are illustrative. The accepted vehicle_type does not change the driving-car provider profile. Encoded provider polylines need decoding for the route view. Flooded roads, bridge safety and vehicle clearance are not checked.

### 5.2.8 Alerts and reporting

Severity and rainfall rules generate urgency-ordered alerts; one district may generate several. Alert details add factors, resource requirements and static infrastructure references, without live river-level measurement. The 25-column CSV contains district identifiers, scores, risk, population, resources, priorities, rainfall and recommendations. Independently simulated requests can produce different dashboard/export values; a versioned planning snapshot would improve reconciliation.

## 5.3 Dataset Sources and Utilization

@table Table 5.2: Research datasets reported by the Assam manuscript [1]
| Source | Reported rows | Purpose |
| India Flood Inventory | 908 | Assam events, 1967–2023 |
| IFI/DFSI merged table | 33 | District severity and damage indicators |
| IMD rainfall; normals; 1901–2015 series | 12,276; 324; 1,380 | Rainfall, normals and historical context |
| Census 2011 | 27 | Demographic inputs |
| IDRN/NIDM | 225 | Resource records |
| Assam GeoJSON | 33 | District polygons |

The study's final table has 33 districts and 47 attributes; it reports registered resources in only two districts. Underlying source files and acquisition/licence records were not supplied for independent reconstruction.

@table Table 5.3: Current repository data artefacts
| Artefact | Size/use | Boundary |
| backend/data/national_unified_dataset.csv | 816 rows, 40 columns; 732 cleaned pairs | Original acquisition register incomplete |
| backend/data/india_districts_simplified.geojson | 501 features; 31 source labels | Coverage differs from CSV |
| models/flood_model.joblib | Saved regression pipeline | Loaded without retraining for this report |
| test_report.csv | Earlier export sample | Not an independent ML evaluation dataset |

# CHAPTER 6: TESTING OF THE PROPOSED SYSTEM

## 6.1 Introduction to Testing

Existing verification used FastAPI TestClient with application lifespan enabled, the checked-in dataset/model, a fixed test-process seed and provider credentials disabled. Results are recorded in evidence.json and sources/runtime_snapshots.json. The frontend production build and eight browser captures provide complementary evidence. These observations were collected on 19 November 2026 and are reused in this condensed edition.

## 6.2 Types of Tests Considered

Integration checks cover all 16 domain route patterns and health. Negative cases cover unknown entities and malformed/incomplete inputs. Invariants check pool conservation and population bounds. Compilation and browser capture verify build/render behaviour. Independent prediction accuracy, load, live-provider accuracy, accessibility, security and field acceptance remain separate evaluations.

## 6.3 Test Case Scenarios and Results

All 23 recorded checks passed for their stated inputs. The compact table retains individual case IDs and observed results; full requests and timing data remain in evidence.json.

@runtime_tests

The Assam export contained 33 rows and 25 columns. Routing returned haversine_fallback with credentials disabled. Allocations respected the modeled pool in all five categories, and affected-population estimates stayed between zero and district population. PASS therefore confirms these contracts, without establishing operational effectiveness.

## 6.4 Inference Drawn from the Test Cases

The evidence supports local execution of the connected prototype. The production build completed with an 862.89 kB minified JavaScript bundle and 260.52 kB gzip estimate, plus a size warning. Browser capture recorded no page-level JavaScript exceptions. Remaining concerns include scoring inconsistency, simulated weather units, incomplete provenance, unaudited inventory and absent authentication. Broader tests should address additional states, numeric boundaries, provider failures, concurrent users and cross-view consistency.

# CHAPTER 7: RESULTS AND DISCUSSION

## 7.1 User Interface Screenshots for the Respective Modules

Figures 7.1–7.4 show representative screens from the actual React/FastAPI application captured on 19 November 2026. Provider credentials were disabled in the preview process; displayed weather and adjusted planning outputs are demonstration values. All eight original screen captures remain in the assets folder.

### 7.1.1 Dashboard and geographic context

After state selection, the dashboard brings together district polygons, historical indicators, priorities and modeled resources. Assam has 33 district records in the runtime view. Preconfigured selector metadata should not override these verified counts. Weather and Analytics provide additional forecast presentation and indicator charts.

![Figure 7.1: Actual Assam dashboard and district map](ui_02_dashboard.png)

### 7.1.2 Resource planning and dispatch

The Resources view presents estimated availability, demand and gaps. Routing displays a coordinate-based fallback estimate when the provider is unavailable. The line is not proof of a traversable road, and resource quantities require actual inventory verification.

![Figure 7.2: Actual resource allocation and gap-analysis screen](ui_05_resources.png)

![Figure 7.3: Actual dispatch-routing screen with fallback estimate](ui_06_routing.png)

### 7.1.3 Alerts and reporting

Alerts summarize urgency and district context. Reports provides downloadable state CSV and a data preview. Source fields and timestamps are needed to interpret each output; an interface heading alone does not establish a live observation.

![Figure 7.4: Actual reporting screen with CSV download](ui_08_reports.png)

## 7.2 Performance Evaluation Measures

### 7.2.1 Local service observations

The following are single in-process TestClient observations after startup with external credentials disabled. They exclude remote networking, browser work and concurrent load. Repeated cold/warm runs and percentile latency are needed for a service benchmark.

@timing_table

### 7.2.2 Machine-learning evaluation

The current regression task should be evaluated with MAE, RMSE and R-squared on independent observations, with macro F1 and class recall if categories are derived. Inference execution was verified; a new predictive accuracy is not claimed.

The manuscript reports approximately 79% accuracy. Its matrix rows [8, 3, 0], [3, 18, 0] and [0, 1, 0] give 26/33 = 78.79% correct, but HIGH recall is 0/1. Printed HIGH metrics elsewhere conflict with that matrix. Figure 7.5 redraws the supplied counts for readability; it is not a rerun. The single HIGH example also prevents five validation folds from each containing a HIGH case. Saved labels, folds and predictions are needed to reconcile the study.

![Figure 7.5: Redrawn study confusion matrix; counts from DRMS paper, Fig. 4 [1]](paper_confusion_redrawn.png)

### 7.2.3 Resource-planning evaluation

Future comparisons should measure category-wise unmet demand, vulnerable-district fulfillment, cost and minimum coverage under identical stock limits. Compare severity order with equal, proportional-demand and weighted-priority baselines before adding a solver. Current coverage means districts below 50% combined residual gap; it is not complete demand coverage or demonstrated cost savings.

## 7.3 Input Parameters and Features Considered

@table Table 7.2: Twelve current regression inputs
| Feature | Meaning/construction |
| Monsoon_Normal_Rain_mm | Stored monsoon normal |
| Annual_Normal_Rain_mm | Stored annual normal |
| Flood_Freq_Per_Year | Historical event frequency |
| Pct_Flooded_Area | Historical flooded percentage |
| Avg_Duration_Days | Stored event duration |
| DFSI_Score | Supplied indicator requiring provenance |
| Population | Stored district population |
| Urban_Rural_Ratio | Demographic ratio |
| current_rainfall_mm | Historical proxy in training; request/simulation at inference |
| forecast_24hr_rain_mm | Historical proxy in training; request/simulation at inference |
| rainfall_anomaly_ratio | Rainfall relative to annual daily average |
| consecutive_rain_days | Frequency proxy in training; rainfall-ratio proxy at inference |

Severity_Score is the target, not an input. The differing consecutive-rain-day constructions require a common feature-preparation function with explicit units. Study SHAP rankings describe another analytical table and should not be assigned to this regressor.

## 7.4 Graphical and Statistical Output

### 7.4.1 Repository data profile

The cleaned table contains 60 MINIMAL, 438 LOW, 229 MEDIUM, five HIGH and zero CRITICAL historical scores under backend thresholds. These are stored-data categories rather than current emergencies. The 37 source labels and 501 polygons describe coverage, without proving completeness or validation quality.

![Figure 7.6: Verified record counts and stored severity distribution](data_profile.png)

### 7.4.2 Research interpretation and clustering

Figure 7.7 reproduces the study's feature-importance and SHAP plots [1]. Historical impact indicators are influential in that study, making target-construction and leakage checks particularly relevant. Attribution reflects model association, not causal explanation.

![Figure 7.7: Study importance and SHAP plots; DRMS paper, Fig. 4, p. 8 [1]](paper_feature_importance.png)

The manuscript selects four clusters and reports silhouette 0.336. Figure 7.8 illustrates the resulting profiles. This indicates partial separation within the chosen representation, not a universally validated flood-risk taxonomy. Agreement with supervised categories is exploratory because the methods may share inputs.

![Figure 7.8: Assam clustering analysis; DRMS paper, Fig. 6, p. 9 [1]](paper_clusters.png)

### 7.4.3 Research map and resource recommendations

The supplied severity map provides the geographic context for the Assam experiment. Its results differ from the broader web application's adjusted dashboard scores.

![Figure 7.9: Assam research severity map; DRMS paper, Fig. 7, p. 10 [1]](paper_severity_map.png)

@table Table 7.3: Example baseline recommendations from the study [1, Table 3]
| District/class | Study population | Food units | Water, litres | Medical/shelter units |
| Lakhimpur, HIGH | 1,042,137 | 1,042,137 | 4,168,548 | 208,427 / 416,854 |
| Karimganj, MEDIUM | 1,228,686 | 573,796 | 2,295,185 | 114,759 / 229,518 |

These are reported formula outputs rather than confirmed requests. The paper's dashboard also displays a conflicting 97% accuracy card; that value is not adopted as a verified metric here.

## 7.5 Comparison of Results with Existing Systems

@table Table 7.4: Supplied research study and current implementation
| Aspect | Assam study [1] | Reviewed repository [2] |
| Data | 33 districts, 47 attributes | 816 raw rows, 40 columns; 732 cleaned pairs |
| Prediction | Three-class XGBoost classifier | Numerical regressor through dedicated API |
| Dashboard | Study outputs in Streamlit | React/FastAPI; historical adjustment with simulation |
| Interpretation | SHAP and K-Means | Rule-based factors; no active SHAP/clustering service |
| Resources | Food, water, medical kits, shelter | Teams, boats, medical units, camps, helicopters |
| Allocation | Formula baseline | Severity-ordered greedy pool allocation |
| Evaluation | Reported 79%; class-metric conflict | 23 offline checks and successful build; no new predictive score |

Hazard mapping [3] and constrained logistics [7] solve different tasks. Their numerical scores cannot be ranked against DRMS without a shared benchmark. The current application broadens software workflow; the manuscript supplies a focused research experiment.

## 7.6 Inference Drawn

District data, geographic interaction and planning modules can be integrated within one inspectable workflow. The available evidence supports functionality and traceability. The next gains depend on geographic reconciliation, documented target construction, consistent rainfall units, common feature preparation and versioned snapshots. Independent prediction and allocation studies should follow those changes.

## 7.7 Sustainability Impact Assessment and Rubric Justification

The assessment covers local development, data preparation, inference, API responses and browser demonstration, using the 19 November 2026 evidence snapshot. It excludes field travel, procurement and relief operations. Energy, emissions and agency outcomes were not measured. SDG targets 11.5, 11.b, 13.1 and 13.3 remain design connections [8], [9].

@table Table 7.5: Material topics, baselines and improvement targets
| Topic | Available baseline | Next measurement/action |
| Compute and network | Startup caches; 862.89 kB main JS, 260.52 kB gzip estimate | Compare route splitting and cached geographic transfer |
| Hardware and environment | Existing equipment reused; no energy baseline | Record hardware and measure resource use before claiming savings |
| Inclusion and safety | Text risk labels and actual screens; no user study | Keyboard/contrast audit and task-completion study |
| Governance and privacy | Aggregate data; incomplete provenance and access control | Licence register, roles and versioned score/source contracts |
| Allocation fairness | Severity-ordered modeled allocation | Compare category fulfillment and minimum district coverage |

The template uses six criteria rated 0–3 [12]. The following formative self-assessment calculates points as rating/3 × weight. It is subject to mentor/examiner review and is not an institutional grade.

@table Table 7.6: Formative sustainability rubric
| Criterion | Weight | Rating | Points | Justification |
| A. Scope, materiality and baseline | 15 | 3 | 15.00 | Boundary, snapshot and unmeasured topics stated |
| B. Environmental/resource impacts | 20 | 1 | 6.67 | Relevant issues identified; no energy/emissions measurement |
| C. Social value, inclusion and safety | 20 | 2 | 13.33 | Stakeholders and limitations documented; user study pending |
| D. Governance, privacy, security, ethics | 20 | 2 | 13.33 | Aggregate data reviewed; roles and licence register pending |
| E. SDG linkage and targets | 10 | 2 | 6.67 | Target-level connections and future indicators defined |
| F. Measurement and improvement | 15 | 2 | 10.00 | Reproducible checks; research experiments not rerun |
| Formative total | 100 | — | 65.00 | Suggested satisfactory band; review required |

The assessment is strongest in disclosure and reproducible local evidence. Environmental savings, inclusive user outcomes and actual relief benefits require new baseline measurements and field evaluation.

# CHAPTER 8: CONCLUSION

DRMS integrates district data, maps, prediction and planning within a React/FastAPI prototype. Runtime inspection verified 732 cleaned district/state pairs, and 23 recorded checks passed. The Assam study supplies complementary classification, clustering and explanation research; its results remain distinct from the current regressor. Appendix I preserves the supplied conference certificate and review sheets.

## 8.1 Limitations

Data provenance, geographic vintages and target construction are incomplete. Raw-row duplication, preprocessing before splitting and synthetic feature construction limit evaluation. The dashboard uses simulated weather and heuristic scoring; other routes can compute different values. Rainfall windows, feature construction and risk thresholds require reconciliation. Probability and confidence fields are uncalibrated formulas.

Resources are ratio-based estimates rather than audited stock, allocation follows severity rather than weighted priority, and combined gap adds unlike resource units. Routes do not verify flood accessibility. Authentication, durable operational storage and field acceptance are absent. The research study has one HIGH observation and inconsistent class metrics; raw predictions and notebooks were not supplied. No field, usability, energy or economic-impact result is asserted.

## 8.2 Future Scope

Establish shared data/scoring contracts and a versioned planning snapshot. Use common feature preparation, deduplicate before splitting, prevent leakage and validate by district/event. Save experiment artefacts, reconcile the Assam metrics and collect more HIGH observations.

Replace modeled availability with audited inventory and category-specific demand. Compare allocation baselines under identical constraints. A future solver could minimize sum_i,r p_i × max(0, d_ir − x_ir), subject to sum_i x_ir ≤ a_r and 0 ≤ x_ir ≤ d_ir. This formulation is proposed rather than implemented.

Further work includes fairness floors, vehicle constraints, polyline decoding, roles, audit logs and monitoring. Evaluate SHAP/clustering before integration, and measure scale before adopting distributed processing.

# REFERENCES

[1] P. Solanke, A. Kukreja, A. Lakshawani, and D. Bajaj, “A Data-Driven Intelligent Framework for Disaster Risk Assessment and Resource Allocation Optimization,” supplied 14-page DRMS manuscript. Conference presentation at ICETMOMTM 2026 is supported by the supplied certificate; final proceedings publication is not established. Local source: docs/DRMS – Disater Relief Management System (1).pdf.

[2] DRMS project team, “Disaster Relief Management System: React/FastAPI repository, dataset and model artefacts,” local source snapshot reviewed Nov. 19, 2026. Primary paths: flood-dashboard/backend and flood-dashboard/frontend.

[3] C. Singha et al., “Spatial Analysis of Flood Hazard Zoning Map Using Novel Hybrid Machine Learning Technique in Assam, India,” Remote Sensing, vol. 14, no. 24, art. 6229, 2022, doi: 10.3390/rs14246229. https://www.mdpi.com/2072-4292/14/24/6229 . Author attribution follows the publisher record.

[4] T. Chen and C. Guestrin, “XGBoost: A scalable tree boosting system,” Proc. ACM SIGKDD, 2016, pp. 785–794, doi: 10.1145/2939672.2939785. https://arxiv.org/abs/1603.02754 .

[5] S. M. Lundberg and S.-I. Lee, “A unified approach to interpreting model predictions,” Advances in Neural Information Processing Systems 30, 2017. https://arxiv.org/abs/1705.07874 .

[6] J. MacQueen, “Some methods for classification and analysis of multivariate observations,” Proc. Fifth Berkeley Symposium, vol. 1, 1967, pp. 281–297. https://digicoll.lib.berkeley.edu/record/113015 .

[7] E. N. Kapukaya and S. I. Satoglu, “A multi-objective dynamic resource allocation model for search and rescue and first aid tasks in disaster response by employing volunteers,” Logistics, vol. 9, no. 1, art. 41, 2025, doi: 10.3390/logistics9010041. https://www.mdpi.com/2305-6290/9/1/41 .

[8] United Nations DESA, “Goal 11: Sustainable cities and communities,” targets 11.5 and 11.b, accessed Nov. 19, 2026. https://sdgs.un.org/goals/goal11 .

[9] United Nations DESA, “Goal 13: Climate action,” targets 13.1 and 13.3, accessed Nov. 19, 2026. https://sdgs.un.org/goals/goal13 .

[10] G. James, D. Witten, T. Hastie, and R. Tibshirani, An Introduction to Statistical Learning: With Applications in R, 2nd ed., Springer, 2021. https://www.statlearning.com/ .

[11] D. Glaubman et al., “Predicting and managing impacts from catastrophic events,” US20130332474A1, Dec. 12, 2013; related grant US10445303B2, Oct. 15, 2019. https://patents.google.com/patent/US20130332474A1/en . Legal status not independently determined.

[12] VESIT, Department of Computer Engineering, “Capstone Project–II Blackbook Template, Semester VII, Academic Year 2026–27,” supplied 31-page template. Local source: docs/template Capstone_Project_II_26CMCP71_Blackbook_Template_SEM_VII_2026-27.docx.pdf.

# APPENDIX I: PROJECT EVIDENCE AND SUPPORTING DOCUMENTS

## A. IPR and Research Publication Evidence

The supplied research manuscript is identified in Reference [1]. The revised source report also includes a conference presentation certificate and signed review/evaluation sheets. Those original embedded images are reproduced below. No separate patent/IPR filing, formal acceptance letter, paper ID or final proceedings confirmation appears in the supplied appendix.

## B. Paper Status and Conference Presentation

Paper: “A Data-Driven Intelligent Framework for Disaster Risk Assessment and Resource Allocation Optimization.” Authors: Ms. Prerna Solanke, Ankita Kukreja, Ajay Lakshawani and Dhruv Bajaj, Department of Computer Engineering, VESIT, Mumbai.

The supplied record identifies presentation at the 1st International Conference on Emerging Trends in Modelling and Optimization for Mathematical Sciences, Technology and Management (ICETMOMTM 2026), held on 27–28 October 2026 at Amity University Uttar Pradesh, Noida. The organizing institution was Amity Institute of Applied Sciences, in association with SREQOM, India. The certificate supports research-paper presentation participation. The supplied status note records preparation of the final paper and slides for the committee; proceedings publication remains unconfirmed.

## C. Conference Presentation Certificate

![Figure A.1: Conference research-paper presentation certificate from the supplied report](appendix_conference_certificate.png)

This certificate is retained as conference participation/presentation evidence. The supplied appendix does not separately identify a project competition prize or award.

## D. Progress Review and Evaluation Sheets

The following supplied sheets retain the original handwritten entries and signatures. They are documentary evidence rather than newly generated assessment entries.

![Figure A.2: Supplied project evaluation and progress review sheet](appendix_review_sheet_1.png)

![Figure A.3: Supplied Semester VII evaluation sheet and SDG mapping](appendix_review_sheet_2.jpeg)

![Figure A.4: Supplied reviewer comments and signatures](appendix_review_comments.jpeg)

## E. Additional Supporting Material

@table Table A.1: Editable report and supporting evidence files
| File in docs/blackbook | Purpose |
| report_content_concise.md; build_concise_report.py | Revised text and Word generation |
| render_word.ps1 | Updates the index/lists and exports matching PDF |
| collect_evidence.py; evidence.json | Recorded 23 checks, counts, timings and fixture |
| sources/runtime_snapshots.json | API outputs supporting the original observations |
| assets/; sources/figure_manifest.json | Screenshots, workflows, paper figures and source mapping |
| sources/ui_capture.json | Browser capture context |

For local demonstration, run uvicorn app:app --reload --port 8000 from flood-dashboard/backend and npm run dev from flood-dashboard/frontend after installing the declared dependencies. Configure provider credentials privately when needed. Select a state and review source/status labels before interpreting the outputs.

After Word edits, update all contents lists and export a fresh PDF. Complete authorized approvals and attach required submission reports/video link when available.
