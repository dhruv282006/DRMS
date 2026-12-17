# CHAPTER 1: INTRODUCTION

## 1.1 Introduction

Flood response requires more than a map of vulnerable locations. A planning officer must relate hazard information to population exposure, local capacity, competing district needs and practical dispatch arrangements. When these inputs are maintained in separate files or applications, an operator must repeatedly reconcile names, units and reporting periods before making a decision. The Disaster Relief Management System (DRMS) brings these activities into a district-oriented decision-support workflow.

The project combines a React web interface, a FastAPI service, district-level tabular records, geographic boundaries, a machine-learning prediction endpoint and rule-based planning modules. An operator selects a source state or union-territory label, inspects district indicators, reviews alerts and rankings, examines estimated resource gaps, evaluates a dispatch route and downloads a CSV report. The system supports academic investigation and planning demonstrations; its recommendations require human interpretation and verification.

Two complementary project artefacts inform this report. The supplied research manuscript, “A Data-Driven Intelligent Framework for Disaster Risk Assessment and Resource Allocation Optimization,” describes an Assam study with 33 districts, XGBoost classification, K-Means clustering, SHAP explanations and a Streamlit presentation [1]. The repository reviewed for this blackbook implements a React/FastAPI application with a numerical XGBoost regressor and additional planning features [2]. Their data, algorithms and evaluation results are identified separately throughout this report. Figures reproduced from the manuscript retain explicit source attribution.

The repository snapshot contains 816 raw district-level records and 40 columns. Startup cleaning reduces these records to 732 unique district/state pairs across 37 source geographic labels. These labels include union territories and legacy administrative names; the count does not represent the number of current Indian states. The map service contains 501 geographic features, so tabular coverage and polygon coverage are different quantities.

## 1.2 Motivation

The practical motivation is to make the relationship between risk information and preliminary response planning easier to inspect. A severity score becomes more useful when the interface also explains district exposure, lists available response categories and shows the consequences of limited capacity. A ranked view helps an operator compare districts without manually sorting several spreadsheets.

The technical motivation is to integrate data preparation, prediction, geographic visualization and service APIs within one application. The research manuscript adds an analytical perspective by combining supervised prediction with unsupervised grouping and model interpretation. The current application adds a navigable dashboard, alert details, transport estimates and report export. Together, these artefacts provide a useful basis for studying how analytical outputs should be communicated to non-specialist users.

The project also motivates careful treatment of uncertainty. A simulated rainfall value, an inventory estimate and a recorded flood observation have different meanings. Presenting them in the same dashboard creates an obligation to disclose their sources, assumptions and limitations. This report therefore treats interpretability, consistency and traceability as engineering requirements.

## 1.3 Problem Definition

The problem is to design and implement a district-level planning prototype that organizes heterogeneous flood-related information and translates it into understandable risk indicators, district priorities, estimated resource gaps and route information. The intended users are disaster-management analysts, relief coordinators, project evaluators and administrators exploring planning scenarios.

The system must accept a geographic selection and return a coherent view of district data. It must expose a prediction interface, make rule-based decisions inspectable, provide geographic context and support the export of planning information. It must continue to demonstrate its workflow when optional weather or routing providers are unavailable.

The scope excludes autonomous emergency dispatch, flood-inundation simulation, direct measurement of river levels, verified warehouse stock control and operational command-and-control functions. The repository does not contain a persistent operational database or a user-authentication subsystem. National source-record coverage is an application capability and is not evidence of nationwide model validation.

## 1.4 Existing Systems

Relevant approaches include historical disaster inventories, rainfall reporting services, geographic hazard maps, predictive models and mathematical logistics models. The Assam hazard-zoning study by Singha et al. evaluates multiple machine-learning methods using flood-conditioning factors and produces spatial hazard information [3]. Such work establishes a strong analytical basis for mapping but does not by itself implement the complete resource-planning workflow required here.

XGBoost provides a scalable tree-boosting framework suited to structured predictor tables [4]. SHAP provides a framework for explaining individual model outputs through feature contributions [5]. K-Means groups observations by feature similarity and provides a separate exploratory view of district profiles [6]. These methods address different analytical questions and their outputs should not be treated as interchangeable risk measurements.

Disaster logistics research also uses constrained models to allocate human and material resources. Kapukaya and Satoglu develop a multi-objective, two-stage stochastic model for search-and-rescue and first-aid planning [7]. This illustrates the additional operational assumptions required before a recommendation engine can make an optimization claim.

## 1.5 Lacunae in Existing Systems

The literature reviewed indicates a recurring integration challenge: hazard assessment, model explanation and allocation planning are often evaluated through different datasets and objectives. A strong map does not automatically provide a valid inventory allocation, and a logistics solver requires demand and stock information that may be unavailable in a risk dataset. DRMS addresses this integration problem at the prototype level by placing these outputs in a common district-oriented interface.

The supplied manuscript identifies sparse resource records and a very small high-severity class as important limitations [1]. The current repository introduces broader tabular coverage but retains estimated resources, simulated dashboard weather and inconsistent scoring paths. These limitations do not disappear because the interface is integrated. A useful contribution is to expose them and define a reproducible route towards stronger validation.

## 1.6 Relevance of the Project

DRMS is relevant to academic disaster informatics, exploratory emergency planning and software engineering education. It demonstrates how a district identifier can connect historical indicators, a map, a prediction result, a planning rule and a downloadable record. The modular design also makes it possible to replace a simulated provider or heuristic calculation without rewriting every interface component.

The expected beneficiaries are analysts who need a consolidated view and students who need a practical application of machine learning, APIs and geospatial visualization. No reduction in deaths, response time, transport emissions or relief expenditure has been established by the present evaluation. Such outcomes require operational deployment and a suitable comparison study.

## 1.7 Alignment with the United Nations SDGs

The project has a direct design connection to disaster resilience and preparedness. Table 1.1 connects selected targets with project features and distinguishes an intended contribution from a demonstrated social outcome. The official target descriptions are available from the United Nations [8], [9].

@table Table 1.1: SDG alignment, indicators and evidence boundaries
| SDG and target | Project component | Intended contribution | Evidence and limitation |
| 11: Sustainable Cities and Communities; targets 11.5 and 11.b | District risk maps, alerts and planning summaries | Support the inspection of disaster risk and integrated response plans | Maps, API outputs and screenshots demonstrate functionality; changes in disaster loss are unmeasured |
| 13: Climate Action; targets 13.1 and 13.3 | Scenario exploration and explanations of rainfall-related risk | Support preparedness and learning about climate-related hazards | Reported workflows and explanation panels support an educational use; no institutional capacity study was conducted |

# CHAPTER 2: LITERATURE SURVEY AND ANALYSIS

## 2.1 Brief Overview of the Literature Survey

The survey focuses on four connected areas: flood hazard assessment, prediction and interpretation of tabular data, grouping of district risk profiles, and resource allocation under constraints. The supplied DRMS manuscript is the main project-specific research source. Foundational method papers and a disaster logistics paper were checked through their primary publication pages. A patent-publication search was also used to identify related technical disclosures.

Selection emphasized a clear relationship to an implemented module or a proposed extension. Search expressions included “Assam flood hazard machine learning,” “XGBoost tree boosting,” “SHAP model interpretation,” “K-Means classification multivariate observations,” and “disaster response resource allocation.” This is a focused engineering literature review rather than an exhaustive systematic review.

## 2.2 Related Works and Research Papers Referred

### 2.2.1 The supplied DRMS research manuscript

The manuscript by Solanke, Kukreja, Lakshawani and Bajaj presents a district-level framework that links preprocessing, severity classification, risk clustering, explanations and baseline relief recommendations [1]. Its experimental dataset contains 33 Assam districts and 47 attributes. The study describes an XGBoost classifier with 200 trees of maximum depth 3, a four-cluster K-Means solution and SHAP analysis. Food, water, medical kits and shelter are the study's resource categories.

The manuscript reports approximately 79% cross-validation accuracy and a silhouette score of 0.336 for four clusters. These are reported study results, not results of the current national regressor. The manuscript's confusion-matrix image shows no correct HIGH predictions, while its numerical classification table reports conflicting HIGH metrics. The single HIGH observation further limits stratified validation. Chapter 7 discusses this discrepancy explicitly and avoids presenting the inconsistent table as a verified benchmark.

The main inference is that integrating data, explanations and preliminary resource estimates is useful, but convincing evaluation requires consistent metrics, representative classes, reliable resource inventories and saved experiment artefacts. Publication or acceptance evidence was not included with the supplied PDF; it is referenced as a supplied manuscript.

### 2.2.2 Flood hazard zoning in Assam

Singha et al. examine flood hazard zoning in Assam using 22 flood-conditioning factors and several machine-learning methods [3]. The work connects environmental and human factors to spatial hazard assessment. Its relevance to DRMS is the need to consider geographic and vulnerability information together. Its hazard-zoning task differs from resource dispatch planning, so numerical performance values would not be directly comparable to the present district severity model.

### 2.2.3 XGBoost

Chen and Guestrin describe an efficient tree-boosting system with techniques for sparse data and scalable training [4]. The method is appropriate for structured district indicators and can support either classification or regression. DRMS uses a regressor in the current repository, whereas the supplied study describes a classifier. This distinction determines which evaluation measures are valid.

### 2.2.4 SHAP and model explanation

Lundberg and Lee introduce an additive feature-attribution framework for explaining model predictions [5]. The supplied Assam study uses SHAP to discuss influential predictors. In the current repository, explanatory text is assembled from rules and input conditions. Those explanations should be described as rule-based contextual factors rather than calculated SHAP values.

### 2.2.5 K-Means and district profiles

MacQueen's work provides a foundation for partitioning multivariate observations into groups [6]. The method is relevant when districts share combinations of hazard, exposure and capacity characteristics. Cluster numbers do not have an intrinsic order of danger; interpreting clusters as risk tiers requires inspection of their profiles. K-Means results from the manuscript are included as research context, not as an active module in the React/FastAPI backend.

### 2.2.6 Constrained disaster resource allocation

Kapukaya and Satoglu formulate disaster response as a multi-objective stochastic allocation problem involving human and material resources [7]. Their objectives include unmet demand and transfers, and the model is evaluated through a case study. This provides a useful contrast with DRMS's greedy allocation. It motivates explicit inventory constraints, demand definitions and comparison baselines before claiming optimality.

### 2.2.7 Statistical learning reference

An Introduction to Statistical Learning provides background for supervised learning, model assessment and tree-based methods [10]. Its relevance is methodological: test performance must be separated from training fit, and model complexity should be justified against the available observations. These principles inform the recommended evaluation protocol in this report.

@table Table 2.1: Literature comparison and project inference
| Work | Main contribution | Relevance to DRMS | Boundary |
| Supplied DRMS manuscript [1] | Assam classification, clustering, explanations and resource baseline | Project research foundation and source figures | Small dataset; conflicting classification metrics; notebooks not supplied here |
| Singha et al. [3] | ML-based spatial flood hazard zoning | Geographic hazard assessment | Hazard-map evaluation differs from relief allocation |
| Chen and Guestrin [4] | Scalable tree boosting | Structured-data prediction | Algorithm capability does not establish local model accuracy |
| Lundberg and Lee [5] | Additive feature attribution | Explanation of predictive outputs | SHAP is distinct from rule-generated explanatory text |
| MacQueen [6] | Multivariate clustering | Complementary district profiles | Cluster interpretation requires domain judgement |
| Kapukaya and Satoglu [7] | Constrained multi-objective disaster allocation | Future optimization design | Requires operational demand, availability and scenario assumptions |

## 2.3 Patent Search

A technical search was performed on 19 November 2026 for catastrophic-event prediction, emergency resource allocation and disaster response planning. The related US publication US20130332474A1, “Predicting and managing impacts from catastrophic events,” describes computer-supported catastrophic-impact and response-allocation modelling [11]. Its associated grant is US10445303B2, published on 15 October 2019. This is related prior technical disclosure, not evidence that the present project is patented.

The available publication record links to USPTO and European Patent Office Espacenet lookup services. The Espacenet page could not be retrieved during preparation; no independent EPO search result or European grant is asserted. Current enforceability and claim scope were not assessed. Table 2.2 records the search evidence without making a legal conclusion.

@table Table 2.2: Patent search record
| Item | Record |
| Search expressions | Disaster response resource allocation; predicting catastrophic event impacts |
| Relevant publication | US20130332474A1; D. Glaubman et al.; published 12 December 2013 |
| Related grant publication | US10445303B2; published 15 October 2019 |
| US lookup | https://patents.google.com/patent/US20130332474A1/en ; USPTO Patent Center: https://patentcenter.uspto.gov/ |
| European lookup | https://worldwide.espacenet.com/ ; publication identifier US20130332474A1; linked page retrieval unsuccessful |
| Relevance | Earlier disclosure connects catastrophe-impact modelling and response-resource allocation |
| Search boundary | Technical relevance checked on 19 November 2026; official legal status and freedom to operate not established |

## 2.4 Inference Drawn

The literature supports a modular pipeline in which data quality, prediction, explanation and allocation each have an explicit purpose. Risk estimates can guide priorities, but they do not replace verified demand and availability. Interpretability can help an analyst question a result; it cannot compensate for a biased or incomplete dataset.

The resulting design decision is to present DRMS as an integrated planning prototype with transparent intermediate outputs. The immediate research priorities are consistent scoring, traceable data provenance, defensible validation and a fair comparison between allocation strategies. Distributed processing and additional model families are secondary to these foundations.

## 2.5 Comparison with Existing Systems

Table 2.3 compares functional approaches rather than claiming superiority over operational disaster-management systems. The current project's practical contribution is an inspectable workflow connecting multiple planning functions.

@table Table 2.3: Functional comparison of approaches
| Approach | Strength | Typical boundary | DRMS response |
| Historical table or spreadsheet | Simple inspection and interchange | Manual integration and limited interactive context | State filtering, shared district identifiers and CSV export |
| Hazard mapping | Communicates spatial patterns | A map alone does not allocate limited inventory | Map linked to priorities, alerts and resource tables |
| Predictive model alone | Estimates an analytical target | Requires a user interface and a decision context | Prediction API plus district-oriented dashboard |
| Constrained logistics model | Makes stock and objective trade-offs explicit | Depends on reliable demand and operational inputs | Future extension; current allocation is a disclosed heuristic |
| Supplied Assam research prototype | Classification, clustering and SHAP in one study | Limited geographic experiment | Research figures retained alongside the broader web implementation |

## 2.6 Feasibility Analysis

### 2.6.1 Technical feasibility

The repository uses established Python and JavaScript components. CSV and GeoJSON data can be loaded on a development computer, while a saved joblib pipeline avoids retraining on each request. The current dataset is small enough for in-process Pandas operations. The successful local API checks and production build demonstrate that the reviewed application can execute in the test environment.

Optional provider keys are required for live weather and road-network routes. Simulation and distance-estimation paths make demonstrations possible without these services. This improves development feasibility but does not validate real-world weather or routing accuracy. A production system would need persistent storage, service monitoring, controlled access and validated provider contracts.

### 2.6.2 Economic and financial feasibility

Development can use existing computers and the libraries declared in the repository. No procurement invoice, paid-service quotation or project expenditure ledger was supplied. The budget in Table 2.4 is therefore an academic planning allowance with explicit assumptions, not a market quotation or a claim of expenditure.

@table Table 2.4: Illustrative academic budget in INR
| Item | Planning allowance | Assumption |
| Existing laptop and local development | 0 additional | Existing hardware is reused |
| Development libraries and local tools | 0 licence allowance | Review each component's licence before redistribution |
| Optional hosting and API provision | 2,000 reserve | Internal allowance only; provider quotations not obtained |
| Printing and binding | 1,500 reserve | Internal submission allowance; obtain a local quotation |
| Contingency | 500 reserve | Covers small documentation or demonstration needs |
| Total illustrative provision | 4,000 | Estimate only; actual spending is not recorded |

### 2.6.3 Cost-effectiveness analysis

The integrated interface may reduce the number of manual context switches needed to inspect a district. This is an expected benefit. It should be measured through a timed planning exercise comparing DRMS with the previous spreadsheet workflow. Suitable measures include median task time, interpretation errors and completion rate. No monetary return on investment is calculated because baseline effort and deployment cost have not been measured.

### 2.6.4 Operational feasibility and risk mitigation

The state selector and seven application pages provide a familiar browser workflow. Simulated examples support demonstrations when external providers fail. However, estimated values, differing risk thresholds and unavailable boundary matches may mislead a user if the interface is interpreted as an authoritative operational feed.

@table Table 2.5: Principal project risks and mitigation priorities
| Risk | Effect | Present handling or next action |
| Missing or duplicated records | Distorted counts and rankings | Name normalization and deduplication; add provenance records |
| Sparse inventory | Unreliable capacity estimates | Label resources as modeled; replace with verified stock data |
| Provider failure | Unavailable weather or routes | Use disclosed fallback outputs and source indicators |
| Different scoring paths | Conflicting map, alert and report values | Consolidate a shared scoring contract before operational use |
| Class imbalance and data leakage | Overstated model performance | Independent grouped or temporal validation; audit target construction |
| No authentication | Uncontrolled access after public hosting | Add identity, roles and deployment security controls |

### 2.6.5 Environmental and sustainability feasibility

Reusing existing hardware, loading data once and separating large geographic responses are reasonable resource-conscious choices. The project does not require a dedicated sensor deployment or a distributed cluster for the current dataset. Energy consumption and carbon emissions were not measured, so the report does not claim environmental savings.

### 2.6.6 Legal, ethical and privacy feasibility

The application primarily processes district-level aggregates rather than personal beneficiary records. Nevertheless, source licences, boundary-data permissions and external API conditions must be documented before redistribution. Population-based priorities may disadvantage small or poorly recorded districts; a future allocation study should evaluate minimum coverage and fairness. The report includes source attribution, retains unsigned approval spaces and does not treat a supplied manuscript as proof of publication.

## 2.7 Expected Outcomes and Deliverables

The delivered technical outcome is a working planning interface backed by district APIs, a saved prediction model and geographic data. The documentation outcome is a reproducible account of architecture, workflows, algorithms, testing and limitations. The research outcome is a structured comparison between the supplied Assam study and the current implementation. Operational effectiveness, independent predictive validity and optimal resource allocation remain subjects for further evaluation.

# CHAPTER 3: REQUIREMENT GATHERING FOR THE PROPOSED SYSTEM

## 3.1 Introduction to Requirement Gathering

Requirements were reconstructed from the supplied manuscript, project READMEs, available source code and observed application behaviour. No stakeholder interview transcript or formal field survey was supplied. The resulting requirements describe the implemented academic workflow and the acceptance checks that can be reproduced locally.

An analyst needs to inspect district risk and compare alternatives. A relief coordinator needs to understand estimated demand, availability and transport assumptions. A reviewer needs traceable claims, readable diagrams and evidence of execution. These stakeholder needs determine the functional and non-functional requirements below.

## 3.2 Functional Requirements

@table Table 3.1: Functional requirements and acceptance evidence
| ID | Requirement | Acceptance evidence |
| FR-01 | Retrieve and search source state/UT labels | Catalogue response and state-selection screen |
| FR-02 | Retrieve district records and a state summary | Valid district count, identifiers and aggregate fields |
| FR-03 | Present a unified dashboard | Summary, districts, priorities, resources and alerts returned together |
| FR-04 | Display weather and provider status | Current/forecast objects and explicit source/status fields |
| FR-05 | Predict district severity from rainfall inputs | Numerical severity in the interval 0–10 and a risk label |
| FR-06 | Rank districts for planning attention | Ordered weighted scores and action windows |
| FR-07 | Estimate resource demand and allocate a pool | Five resource categories, remaining-capacity constraints and gaps |
| FR-08 | Estimate a dispatch route | Distance, duration, cost and route source |
| FR-09 | Generate district alerts | Ordered severity and weather-related alert records |
| FR-10 | Serve geographic boundaries | National or state-filtered GeoJSON FeatureCollection |
| FR-11 | Export a state report | Downloadable CSV containing 25 named columns |
| FR-12 | Explain a selected district alert | Alert-detail response with context and resource requirements |

## 3.3 Non-Functional Requirements

Non-functional expectations are separated into observed behaviour and proposed acceptance targets. A local smoke check does not establish capacity under concurrent users, real provider latency or disaster-time outages.

@table Table 3.2: Non-functional requirements and validation status
| ID | Requirement or proposed target | Status in this report |
| NFR-01 | Core offline state dashboard should respond within 2 seconds on the reference development setup | One TestClient request observed at 30.30 ms; a repeated HTTP benchmark is still required |
| NFR-02 | Optional providers must have an inspectable fallback mode | Weather and routing fallbacks exercised with credentials disabled |
| NFR-03 | Invalid entities and malformed requests must produce structured errors | 404 and 422 paths exercised |
| NFR-04 | The interface should support an analyst's state-to-export workflow | Actual screens captured; formal user acceptance not conducted |
| NFR-05 | Resource allocations must not exceed their modeled pool | Five-category conservation check passed |
| NFR-06 | Sensitive operational functions should require authenticated roles before deployment | Not implemented; future requirement |
| NFR-07 | Scoring units and risk thresholds should be consistent across all views | Not fully satisfied; discrepancies documented |
| NFR-08 | Keyboard use, contrast and non-colour risk labels should be assessed | Textual labels exist; formal accessibility audit pending |
| NFR-09 | Data and model versions should be reproducible | Local artefacts exist; complete experiment lineage is pending |

## 3.4 Hardware, Software and Tools Utilized

The reference architecture requires a development computer, a modern browser and Python/Node.js runtimes. A practical development allocation is a multicore processor, approximately 8 GB of RAM and sufficient disk space for dependencies. This is a suggested planning specification, not a measured minimum hardware requirement.

@table Table 3.3: Technologies used in the repository
| Layer | Technology or declared version | Purpose |
| Frontend | React ^19.2.5; React DOM ^19.2.5 | Component-based browser interface |
| Build and styling | Vite ^8.0.10; Tailwind CSS ^4.2.4 | Development/build tooling and styles |
| Navigation and state | React Router ^7.14.2; Zustand ^5.0.12 | Seven views and shared application state |
| HTTP and presentation | Axios ^1.15.2; Leaflet ^1.9.4; Recharts ^3.8.1 | API calls, maps and charts |
| API service | FastAPI 0.115.0; Uvicorn 0.30.6 in requirements | Typed endpoints and ASGI serving |
| Data and prediction | Pandas, NumPy, scikit-learn, XGBoost, joblib | Tables, feature pipeline, regression and saved model |
| Optional providers | OpenWeather; OpenRouteService | Live-capable weather and road-route information |
| Persistence | CSV, GeoJSON and joblib files | Local project artefacts; no operational database |
| Verification | FastAPI TestClient and browser capture | Offline endpoint checks and actual UI evidence |

The backend requirements also list PuLP, but the allocation function does not invoke a PuLP solver. Declared package versions describe repository configuration; the complete installed environment was not reconciled against those pins during this documentation task.

## 3.5 Constraints

The principal constraints are incomplete source provenance, small research-study sample size, estimated resource inventory and a lack of independent event-level validation. Some administrative names and geographic boundaries reflect different vintages. The availability of 37 tabular source labels does not guarantee matching polygons for each label.

Training and serving currently prepare data through different paths. Weather simulations introduce variation across repeated requests. The dashboard, alert detail, export and ML routes do not all use the same scoring function. The project has configuration for deployment, but a public deployment and end-to-end recovery process were not verified. These constraints guide both interpretation of results and the future work in Chapter 8.

# CHAPTER 4: PROPOSED DESIGN

## 4.1 Block Diagram of the System

Figure 4.1 shows the architecture implemented in the repository. The browser manages navigation and shared state; FastAPI exposes domain operations; local files supply district records, boundaries and the saved model. Planning calculations and ML inference are shown as distinct paths because the dashboard does not call the regressor for its adjusted severity values.

![Figure 4.1: Implemented DRMS application architecture, derived from the repository](architecture.png)

Figure 4.2 is reproduced from the supplied research manuscript [1, Fig. 1, p. 5]. It communicates the research idea of combining disaster-related data and planning outputs. Its conceptual “big data” labels should not be interpreted as evidence that distributed processing is active in the present application.

![Figure 4.2: Research manuscript block architecture; source: supplied DRMS paper, Fig. 1, p. 5 [1]](paper_block_architecture.png)

## 4.2 Modular Design of the System

The module interfaces connect district identifiers with specialized calculations. A module can be replaced independently if its output contract is preserved. Table 4.1 summarizes the responsibilities and dependencies.

@table Table 4.1: Module responsibilities and interfaces
| Module | Inputs | Outputs and responsibility |
| Data loading | Unified district CSV | Cleaned in-memory table and source-label catalogue |
| Geographic service | Simplified GeoJSON; state name | Filtered district FeatureCollection |
| Dashboard orchestration | State name and cached table | Summary, simulated adjustments, rankings, resources and alerts |
| ML prediction | District record and rainfall inputs | Regressed severity, category and contextual factors |
| Priority engine | Severity, population, gap, rain and frequency | Weighted district scores and action windows |
| Resource engine | District attributes and severity mapping | Demand, capacity, greedy pool allocation and gap estimates |
| Weather service | Coordinates and optional provider credentials | Current/forecast data with simulated fallback |
| Routing service | Dispatch and destination coordinates | Route or Haversine estimate, duration and cost |
| Alert service | Districts, scores, rain and forecast | Severity-ordered planning alerts |
| Report service | State data and analytical outputs | CSV response with a generated filename |
| React presentation | API payloads and UI selections | Maps, tables, charts, detail panels and downloads |

Figure 4.3 reproduces the modular research architecture [1, Fig. 2, p. 5]. HDFS, Spark, Hive and Kafka in this image are proposed scaling directions in the manuscript. Local files and Pandas are the processing mechanism evidenced by the reviewed repository.

![Figure 4.3: Research modular architecture with proposed scaling components; source: DRMS paper, Fig. 2, p. 5 [1]](paper_modular_architecture.png)

## 4.3 Detailed Design

### 4.3.1 Operator interaction design

The operator begins with a geographic selection. The application then exposes Dashboard, Weather, Analytics, Resources, Routing, Alerts and Reports views. The common state selection allows these views to reuse the same geographic context. Figure 4.4 gives the intended navigation sequence.

![Figure 4.4: Operator workflow from state selection to report export](operator_workflow.png)

### 4.3.2 Request and response design

The frontend's selectState action requests the unified dashboard and stores the returned summary, districts, priorities, resources and alerts in Zustand. It requests geographic boundaries separately because that payload is larger and has a different reuse pattern. Figure 4.5 traces this exchange.

![Figure 4.5: State-selection request sequence across the frontend and backend](request_sequence.png)

The application has 16 domain operations plus the service-information and health routes. Table 4.2 records the actual route patterns rather than relying on the older walkthrough's endpoint count.

@table Table 4.2: API design and main response contracts
| Method | Route | Contract |
| GET | /api/states | Source state/UT list |
| GET | /api/states/{state}/districts | District count and district records |
| GET | /api/states/{state}/summary | Aggregate historical indicators |
| GET | /api/dashboard/{state} | Unified planning payload |
| GET | /api/weather/status | Provider status and availability |
| GET | /api/weather/bulk?state= | District weather list |
| GET | /api/weather/district/{district}?lat=&lon= | Current weather and forecast |
| POST | /api/predict | District severity prediction |
| GET | /api/priority/{state} | Weighted rankings and emergency level |
| GET | /api/resources/{state} | Resource pool and allocation plan |
| POST | /api/route | Route details and estimate source |
| GET | /api/alerts?state= | Alert list and counts |
| GET | /api/alert-detail/{state}/{district} | Detailed district report |
| GET | /api/geojson/{state} | State geographic boundaries |
| GET | /api/geojson | All loaded geographic boundaries |
| GET | /api/reports/csv?state= | Streaming 25-column CSV |

### 4.3.3 Logical data model

The logical anchor is a district/state pair. It relates population, historical flood indicators, rainfall normals, vulnerability fields, resource-gap scores and coordinates. The runtime table is an in-memory view of a CSV, not a relational database. Geographic features are matched by normalized geographic properties, while prediction input vectors are assembled from the district record and rainfall values.

The principal conceptual entities are StateLabel, DistrictRecord, WeatherObservation, SeverityResult, PriorityEntry, ResourcePlan, AlertRecord and RouteEstimate. Most derived entities are recomputed per request. There is no durable transaction history of dispatch decisions, warehouse movements or acknowledgements. An operational database would need identifiers, timestamps, source versions and audit relationships beyond these current contracts.

### 4.3.4 Scoring design

The backend configuration defines numerical severity thresholds at 2, 4, 6 and 8. The current map legend uses another set of boundaries, including 3, 5 and 7. Consequently, a colour on the map may not correspond to a backend risk label. The summary also groups historical scores, while alerts can use adjusted scores. A common score schema should include value, method, units, timestamp, input source and threshold version.

Priority and allocation order are also distinct. The weighted priority score combines five factors, but the allocation engine sorts by adjusted severity alone. This report preserves those actual behaviours instead of treating both rankings as the same decision.

### 4.3.5 Security and accountability design

Current controls include server-side provider configuration, typed request models and a configured CORS-origin list. These controls do not provide authentication, authorization or a complete validation policy. The proposed operational design adds user roles, inventory-update permissions, rate limits, source metadata and a record of who reviewed each recommendation.

## 4.4 Project Scheduling and Tracking

Figure 4.6 provides a proposed 15-week sequence for scope, data work, model and API development, interface integration, testing and documentation. The team did not supply a dated effort log, so the chart is explicitly an indicative plan rather than a reconstructed claim of actual completion dates.

![Figure 4.6: Indicative project Gantt chart using relative weeks](gantt.png)

Data definitions should precede model evaluation; API contracts should precede final interface integration; and a stable implementation should precede final screenshot and report preparation. Planned-versus-actual milestone dates belong in the department's signed progress-review sheets once the team supplies them. The report-generation and local-verification date for this edition is 19 November 2026.

## 4.5 Sustainability by Design Decisions

The backend loads tabular and geographic data at startup rather than reading them for every widget request. A unified dashboard payload reduces independent request coordination, and the frontend refreshes the selected state at a ten-minute interval. A saved model supports inference without repeated training. These are implementation observations, not measured energy savings.

Using district-level aggregates reduces the need to collect personal beneficiary information during this prototype stage. Reusing existing hardware avoids a dedicated device purchase for the demonstration. Trade-offs remain: the generated frontend bundle is relatively large, geographic responses can be substantial, and repeated simulations may produce inconsistent snapshots. Chapter 7 sets out measurable improvement targets.

# CHAPTER 5: IMPLEMENTATION OF THE PROPOSED SYSTEM

## 5.1 Methodology Employed for Development

The implementation follows a modular workflow: inspect data, establish district identifiers, implement analytical functions, expose typed API routes, integrate shared frontend state and verify the complete planning path. This sequence is reconstructed from the software structure; it is not a claim that a formal development process or a particular effort history was recorded.

Backend startup loads and cleans the district table, loads the saved model and indexes geographic features by state. Weather-provider verification runs as an optional background activity. React loads the state catalogue, then the selected-state dashboard. Navigation changes the view while Zustand retains the shared planning context.

For report verification, external provider keys were disabled only within isolated test and preview processes. Existing configuration files and the saved model were left unchanged. The report's test script and evidence files are included in the blackbook folder so the observations can be reproduced.

## 5.2 Algorithms and Flowcharts for Modules Developed

### 5.2.1 District data preparation

The data loader trims and uppercases state labels and removes stray asterisks and surrounding whitespace from district names. The coordinate repair routine checks for missing or out-of-range longitude values and applies configured district corrections when needed. The deduplication routine groups by district/state and retains the row with the highest population. Numeric missing values are then filled with column medians.

Figure 5.1 describes the current serving pipeline. In this snapshot, 12 duplicated district/state groups account for 84 extra records. Deduplication leaves 732 unique pairs. The coordinate logic is limited and should be extended to validate latitude ranges, physically plausible locations and boundary consistency.

![Figure 5.1: Runtime data cleaning and district-serving flowchart](data_workflow.png)

The manuscript's Assam data-engineering flow is reproduced in Figure 5.2 [1, Fig. 3, p. 6]. It uses a 33-district anchor table and multiple merges. That research workflow should not be confused with the current application's loading of an already unified national CSV.

![Figure 5.2: Assam study district-level data flow; source: DRMS paper, Fig. 3, p. 6 [1]](paper_dataflow.png)

### 5.2.2 XGBoost regression training

The current training function reads the raw CSV, fills numeric missing values and constructs 12 predictors. Four weather-related variables are derived from historical rainfall and flood-frequency fields. Gaussian multiplicative noise with mean 1.0 and standard deviation 0.2 augments three of those weather features. Infinite values are replaced and feature magnitudes are clipped before fitting.

The code applies an 80/20 random split with random_state 42. For 816 rows, this produces 652 training and 164 test observations. A pipeline combines StandardScaler with XGBRegressor. The configured regressor uses 200 estimators, maximum depth 6, learning rate 0.05, subsample 0.8 and column subsample 0.8. The target is Severity_Score. The training function prints a test R-squared value and saves the model, but a verified saved evaluation report was not supplied.

Figure 5.3 separates fitting from inference. Scaling is part of the existing pipeline even though tree models do not generally require feature standardization. Since the noise-generation step is not explicitly seeded in the training function, identical split seeds alone do not make retraining fully reproducible. The raw-data training path also allows duplicated district records to be split across train and test sets.

![Figure 5.3: Current XGBoost training and inference workflow](ml_workflow.png)

### 5.2.3 District inference and risk interpretation

The prediction endpoint resolves the requested district and assembles the 12 features in the declared order. User-supplied rainfall values are used when present; missing rainfall inputs are generated through the simulation helper. The use_live_weather request field is declared, but it does not trigger a live-provider request in this route.

The regressor output is clamped to 0–10. Thresholds convert the number to MINIMAL, LOW, MEDIUM, HIGH or CRITICAL. The returned flood_probability is calculated as a sigmoid of severity: p = 1 / (1 + exp(−0.8(s − 4.5))). It is a heuristic transformation, not a calibrated event probability. The returned confidence_score is also formula-based and is not an empirical confidence interval.

Contributing-factor text summarizes rainfall anomaly, forecast intensity, historical vulnerability and population exposure. These factors are useful context but do not constitute SHAP explanations. A future explanation service should record the model version, background data, feature order and attribution method used for each result.

### 5.2.4 Dashboard severity adjustment

The dashboard uses a separate rule. Let h be historical severity, r the simulated current rainfall and b the stored annual average daily rainfall. It computes a = r / max(b, 0.01), then adjusted severity s = min(10, h × (0.7 + 0.3 × min(a, 3))). This provides a responsive demonstration scenario; it is not a call to the trained XGBoost model.

The current simulation labels rainfall as a one-hour value while deriving it from a monsoon daily-average basis. Comparing that value with an annual daily average introduces a unit-consistency concern. Aligning rainfall accumulation windows is a necessary next step before interpreting the anomaly as a meteorological quantity.

Modeled affected population is bounded by district population and the historical impact-population field. The dashboard applies severity-dependent exposure ratios of 0.12, 0.25, 0.45 or 0.65. These are modelling assumptions and should not be presented as confirmed event counts.

### 5.2.5 Weighted priority ranking

The priority engine uses five normalized factors: severity s/10, population relative to the maximum population in the selected state, the stored resource-gap score, rainfall capped at 200 mm, and flood frequency capped at three events per year. The implemented score is P = 100 × (0.35S + 0.25V + 0.20G + 0.12R + 0.08F). Districts are sorted in descending score order.

The action window depends on severity: CRITICAL requires immediate attention with a two-hour planning window; HIGH uses six hours; MEDIUM uses twelve hours; lower severity uses twenty-four hours. These are application policy rules, not measured response guarantees. State emergency colour depends on counts of high and critical districts in the ranking.

For the worked example, severity 8, population 200,000, state maximum population 400,000, gap 0.5, rainfall 100 and frequency 1.5 produce P = 60.50. The example is an artificial fixture included to explain the calculation; it is not an observation about a real district.

### 5.2.6 Resource estimation and greedy allocation

Available resources are estimated from population and an urban-rural factor. The base is population × 0.001; an urban-rural ratio above 0.5 multiplies this base by 1.5. Category-specific divisors estimate rescue teams, boats, medical units, camps and helicopters. Each category has a minimum assumed capacity.

Required resources use affected population A = historical impact population × severity/10. Divisors of 1,000, 5,000, 2,000, 10,000 and 50,000 estimate the five category needs. The state pool is 1.5 times the sum of modeled district capacities. Districts are processed in descending severity, and each resource is allocated using min(unfilled local gap, remaining pool). Figure 5.4 gives this algorithm.

![Figure 5.4: Greedy resource allocation and residual-gap workflow](allocation_workflow.png)

The resource_gap_pct output is the sum of remaining unmet units divided by the sum of required units across five categories. This treats heterogeneous units as additive, which is a useful implementation diagnostic but not a welfare or adequacy measure. Coverage counts districts with a gap below 50%; it does not mean every covered district has its needs fully met. The pool is also a modeled reserve derived from local capacity, rather than an independently measured stock ledger.

@table Table 5.1: Worked allocation fixture for an example district
| Category | Required | Estimated local | Pool allocation | Remaining gap |
| Rescue teams | 40 | 6 | 9 | 25 |
| Boats | 8 | 1 | 1 | 6 |
| Medical units | 20 | 3 | 4 | 13 |
| Relief camps | 4 | 1 | 1 | 2 |
| Helicopters | 2 | 1 | 1 | 0 |

For this isolated one-district fixture, remaining unmet units total 46 against 74 required units, producing a gap of 62.2% and status INSUFFICIENT. This transparent example demonstrates the mechanics without asserting that the ratios are valid operational staffing standards.

### 5.2.7 Weather, routes and transport estimates

The weather service supports current observations and forecast retrieval through OpenWeather. It aggregates forecast rainfall into 6-, 12- and 24-hour buckets. Bulk retrieval limits live calls to an initial subset of districts and falls back to simulation as needed. The dashboard itself always uses the district simulation helper.

The routing service first attempts OpenRouteService when configured. Otherwise it estimates road distance as 1.35 times Haversine distance and duration at 40 km/h. The resource engine independently uses a 1.30 distance factor. Estimated cost combines distance × 10, team size × 500 and affected population × 2. These coefficients are illustrative planning assumptions, not quotations or verified agency cost schedules.

The vehicle_type field is accepted, but the provider profile remains driving-car. Live encoded polylines and fallback coordinate arrays also have different representations. The current route page directly displays array geometry; provider-polyline decoding is an integration improvement. No route calculation checks road inundation, bridge safety or vehicle-specific clearance.

### 5.2.8 Alerts and reporting

Alert generation uses severity and rainfall-related rules and orders alerts by urgency. A district may produce more than one alert, so alert_count need not equal the number of districts. The detailed alert route adds district context, resource requirements, explanation text and static water-infrastructure references. Static references must not be interpreted as live reservoir or river-level measurements.

The CSV report contains 25 columns for identifiers, historical and adjusted scores, risk labels, population, resources, priority, rainfall, recommendations and a timestamp. The CSV and dashboard can compute fresh simulated values independently. A single versioned planning snapshot would make exported values easier to reconcile with the screen.

## 5.3 Dataset Sources and Utilization

### 5.3.1 Research manuscript data sources

The manuscript identifies India Flood Inventory, IMD rainfall and normals, Census 2011, IDRN/NIDM resource records and Assam geographic boundaries [1]. Table 5.2 reproduces the reported source sizes as study context. These underlying source files, acquisition dates and licence records were not supplied in this repository, so their provenance was not independently reconstructed.

@table Table 5.2: Dataset inventory reported by the supplied Assam manuscript
| Source named in manuscript | Reported rows | Research use |
| India Flood Inventory | 908 | Assam historical flood events, 1967–2023 |
| IFI/DFSI merged table | 33 | District damage and severity indicators |
| IMD rainfall | 12,276 | Rainfall and anomaly information |
| IMD normals | 324 | Monthly normal rainfall |
| IMD 1901–2015 | 1,380 | Long-term monthly rainfall context |
| Census 2011 | 27 | Population and demographic input |
| IDRN/NIDM | 225 | Resource and equipment records |
| Assam GeoJSON | 33 | District polygons |

The manuscript describes seven tabular inputs plus geographic boundaries. Its final analytical table contains 33 districts and 47 attributes. It also states that only two districts have registered inventory resources, which makes the resource-gap assumptions especially important.

### 5.3.2 Current repository data

@table Table 5.3: Verified repository data artefacts and their use
| Artefact | Observed size or role | Preparation and boundary |
| backend/data/national_unified_dataset.csv | 816 rows; 40 columns | Serving cleaning leaves 732 district/state pairs |
| Root national_unified_dataset.csv | Additional project copy | Original acquisition metadata not supplied |
| backend/data/india_districts_simplified.geojson | 501 features; 31 geographic source labels | Indexed at startup; coverage differs from the CSV |
| models/flood_model.joblib | Saved regression pipeline | Loaded for inference; not retrained for this report |
| test_report.csv | Earlier state-export sample | Output sample, not an independent ML evaluation dataset |

The report's repository inspection date is 19 November 2026. This is not the date on which the original data were collected. A complete data register should record each source URL, geographic vintage, acquisition date, permission, original schema, transformation and quality checks. The expansion of the DFSI acronym and the exact construction of the national target are not defined in the supplied source documentation and are not guessed here.

### 5.3.3 Validation and leakage considerations

The random split operates on raw rows, while the serving path deduplicates district/state pairs. Repeated records could therefore cross the split. Feature imputation also occurs before splitting in the current training function. Future evaluation should fit preprocessing on training data only and group or separate records by district and event period as appropriate.

The severity target may be related to historical damage fields. Its construction must be documented before selecting predictors to avoid target leakage. The supplied study's classification results cannot validate a different regression target or a broader geographic setting. Neither simulated rainfall nor static historical labels establish short-term flood forecasting ability.

# CHAPTER 6: TESTING OF THE PROPOSED SYSTEM

## 6.1 Introduction to Testing

Testing for this edition checks whether the existing application can execute its core planning contracts and whether reported data counts match runtime behaviour. The local verification used FastAPI TestClient with the application lifespan enabled, the checked-in dataset and saved model, a fixed test-process random seed and provider credentials disabled. The saved model and application source were not modified.

The evidence is recorded in evidence.json and sources/runtime_snapshots.json beside this report's build scripts. The frontend was also built with npm.cmd run build. Actual browser screenshots were captured from the local React application using the isolated backend preview process.

## 6.2 Types of Tests Considered

Integration smoke checks cover all 16 domain route patterns and the health route. Negative checks cover unknown entities, incomplete prediction requests and missing coordinate parameters. Data invariants check modeled pool conservation and population bounds. These checks provide useful execution evidence but are not an exhaustive unit, security, usability or load-test suite.

The frontend production build checks compilation and bundling. Browser capture confirms that the application views render with the selected state and no captured page-level JavaScript exceptions. Formal accessibility, multi-user concurrency, live provider accuracy, disaster-field acceptance and independent predictive validation were not performed.

## 6.3 Test Case Scenarios and Results

All 23 checks passed in the offline run. Table 6.1 records the route checks and expected response codes. A PASS means that the stated contract was satisfied for the test input; it does not establish clinical, safety or emergency-response effectiveness.

@runtime_tests

The CSV check returned 33 Assam data rows and 25 named columns. The route check returned haversine_fallback with the credentials disabled. The resource invariant verified that the sum of allocations did not exceed the modeled state pool for any of the five categories. The exposure invariant verified that modeled affected population remained between zero and district population for every dashboard district.

@table Table 6.2: Verification coverage and remaining evaluation
| Test area | Evidence obtained | What remains |
| Data and route integration | 23 local checks passed | More states, boundary values and malformed numerical inputs |
| Frontend compilation | Production build completed | Code splitting and bundle-size reduction |
| Browser rendering | Eight actual application screens; no captured page errors | Keyboard, screen-reader and user-task evaluation |
| Weather and routing fallback | Offline response sources verified | Live-provider failure and accuracy tests |
| ML execution | Saved regressor returned a bounded score | Independent data split, metrics, calibration and model lineage |
| Resource correctness | Modeled pool conservation verified | Demand validity, real stock, fairness and objective-quality comparison |
| Deployment and security | Configuration and typed routes inspected | Authentication, penetration checks, monitoring and recovery tests |

## 6.4 Inference Drawn from the Test Cases

The checks support the conclusion that the reviewed prototype is executable in the local test environment and that its principal API contracts are connected. The data counts were verified at runtime rather than copied from older README claims. The frontend build produced an approximately 862.89 kB minified JavaScript bundle, with an approximately 260.52 kB gzip estimate, and emitted a size warning. This is a packaging observation rather than a browser performance benchmark.

Several concerns were identified through inspection rather than a failing smoke test: different severity thresholds, multiple scoring paths, synthetic weather units, missing provenance, uncalibrated probability labels, no durable inventory and absent authentication. They are recorded as limitations and future work. This documentation task did not change application behaviour to conceal these issues.

# CHAPTER 7: RESULTS AND DISCUSSION

## 7.1 User Interface Screenshots for the Respective Modules

The following figures are screenshots of the current React/FastAPI application, captured on 19 November 2026 with provider credentials disabled in the preview process. Displayed rainfall, adjusted scores, alerts and resource estimates are demonstration outputs. Repeated requests may vary because simulation is used. Basemap availability depends on the browser's external network access; district polygons are provided by the repository.

### 7.1.1 State selection and dashboard

Figure 7.1 shows the searchable source-label selector. Card metadata includes preconfigured display estimates and should not override the runtime district counts described in the text. Figure 7.2 shows the selected Assam dashboard with its map, summary, ranking and alerts.

![Figure 7.1: Actual application state-selection screen](ui_01_state_selection.png)

![Figure 7.2: Actual Assam dashboard with district map, priorities and modeled resource status](ui_02_dashboard.png)

### 7.1.2 Weather and analytics

Figure 7.3 shows current and forecast weather presentation with offline or simulated provider status. Figure 7.4 shows the analytical view of the selected state's indicators. These screens demonstrate data presentation; the charts are not an independent validation of a forecasting model.

![Figure 7.3: Actual weather page in the local offline demonstration](ui_03_weather.png)

![Figure 7.4: Actual analytics page for the selected state](ui_04_analytics.png)

### 7.1.3 Resources and dispatch routes

Figure 7.5 shows the resource-planning interface. Its availability, required quantities and coverage depend on the modelled ratios described in Chapter 5. Figure 7.6 shows a dispatch estimate using the route page. The fallback line represents an estimate between coordinates and is not a verified traversable road.

![Figure 7.5: Actual resource allocation and gap-analysis page](ui_05_resources.png)

![Figure 7.6: Actual dispatch-routing page with an estimated fallback route](ui_06_routing.png)

### 7.1.4 Alerts and reports

Figure 7.7 shows the alert list and associated operational context. Figure 7.8 shows report metadata, download control and a preview of district records. The displayed source heading in the UI does not establish that each value came from a live provider; response-level source fields must be consulted.

![Figure 7.7: Actual alert page for the selected state](ui_07_alerts.png)

![Figure 7.8: Actual reports page with state CSV download and preview](ui_08_reports.png)

## 7.2 Performance Evaluation Measures

### 7.2.1 Local service observations

TestClient elapsed times measure one in-process request per listed case, after startup, with external credentials disabled. They exclude network transmission to a remote server, a real browser's rendering work and sustained concurrent load. Table 7.1 presents selected observations so they cannot be confused with production latency guarantees.

@timing_table

The largest observed selected payload was the national geographic response. A proper service benchmark should report repeated runs, warm and cold conditions, payload bytes, median and upper-percentile latency, concurrency and hardware. No p95 claim is made from these single observations.

### 7.2.2 Machine-learning evaluation measures

The repository model predicts a numerical severity target. Appropriate measures include mean absolute error, root mean squared error and R-squared on independent test observations. Threshold-derived categories can additionally be assessed with macro F1, class recall and confusion matrices. The present report verifies inference execution but does not invent a numerical accuracy for this regressor.

For the supplied Assam classifier, the manuscript reports approximately 79% accuracy. Its confusion-matrix image contains rows [8, 3, 0], [3, 18, 0] and [0, 1, 0]. The diagonal therefore contains 26 correct predictions out of 33 observations, or 78.79%. This arithmetic agrees with the rounded accuracy claim. However, the matrix shows zero correct HIGH predictions, contradicting the HIGH precision/recall values printed elsewhere in the manuscript. The matrix-derived HIGH recall is 0/1.

Figure 7.9 reproduces the manuscript image and Figure 7.10 redraws its counts for readability. Both represent the supplied study, not a rerun. The single HIGH observation makes class-specific estimates highly unstable and prevents five folds from each having a HIGH validation example. The raw labels, fold assignments and out-of-fold predictions are needed to reconcile the evaluation.

![Figure 7.9: Supplied Assam-study confusion matrix; source: DRMS paper, part of Fig. 4, p. 8 [1]](paper_confusion.png)

![Figure 7.10: Redrawn counts from the paper's confusion matrix; source counts: DRMS paper, Fig. 4 [1]](paper_confusion_redrawn.png)

### 7.2.3 Resource-planning measures

For a future allocation comparison, measure category-wise unmet demand, demand coverage, fulfillment for vulnerable districts, estimated transport cost and the number of districts below a minimum coverage floor. Compare the implemented severity-ordered strategy with equal allocation, proportional demand allocation and weighted-priority allocation under the same resource pool. A constrained solver can then be compared against those baselines.

The current coverage_pct is the fraction of districts with less than 50% residual combined gap. It should be reported with that definition. The heuristic cost formula and modeled demand are insufficient to establish savings or operational efficiency.

## 7.3 Input Parameters and Features Considered

Table 7.2 lists the 12 predictors declared in the current regression pipeline. Historical severity is the target and is not one of these predictors. The manuscript uses a different analytical table, so its SHAP rankings should not be copied as feature importance for this model.

@table Table 7.2: Current model input features
| Feature | Meaning or construction |
| Monsoon_Normal_Rain_mm | Stored monsoon normal rainfall |
| Annual_Normal_Rain_mm | Stored annual normal rainfall |
| Flood_Freq_Per_Year | Historical flood frequency |
| Pct_Flooded_Area | Historical flooded-area percentage |
| Avg_Duration_Days | Stored average event duration |
| DFSI_Score | Dataset-supplied indicator; original definition requires provenance |
| Population | Stored district population |
| Urban_Rural_Ratio | Stored demographic ratio |
| current_rainfall_mm | Derived historical value during training; request or simulated value during inference |
| forecast_24hr_rain_mm | Historical-derived forecast proxy during training; request or simulation during inference |
| rainfall_anomaly_ratio | Rainfall divided by stored annual daily average with a small denominator floor |
| consecutive_rain_days | Frequency-derived training proxy; rainfall-ratio inference proxy |

Training and inference do not currently construct consecutive_rain_days in the same way. This is a feature-consistency limitation. A shared feature-preparation component with explicit units and observation windows should precede further evaluation.

## 7.4 Graphical and Statistical Output

### 7.4.1 Repository data profile

Figure 7.11 contrasts raw and cleaned record counts and groups historical numerical severity by backend thresholds. The cleaned table contains 60 MINIMAL, 438 LOW, 229 MEDIUM, five HIGH and zero CRITICAL observations under that numerical rule. These counts describe the stored historical target and are not counts of current emergencies.

![Figure 7.11: Verified record counts and historical severity distribution in the cleaned repository data](data_profile.png)

Figure 7.12 shows the ten largest source-label groups by district-record count. Record count indicates available tabular coverage, not data completeness, geographical area or validation quality. The 37 source labels include historical administrative naming.

![Figure 7.12: Cleaned district-record coverage for the ten largest source geographic groups](state_coverage.png)

### 7.4.2 Study feature interpretation and clustering

Figure 7.13 reproduces the feature-importance and SHAP charts from the manuscript [1, Fig. 4, p. 8]. These charts emphasize historical impact-related predictors in the Assam study. Their interpretation depends on how the study's severity target was constructed. If target indicators also enter the predictors, leakage must be investigated before the explanations are treated as evidence of predictive causation.

![Figure 7.13: Study feature importance and SHAP plots; source: DRMS paper, part of Fig. 4, p. 8 [1]](paper_feature_importance.png)

Figure 7.14 reproduces the elbow and silhouette plots. The manuscript selects four clusters and reports a silhouette score of 0.336. This indicates some separation under the study's feature representation; it does not establish that four clusters are a universally correct flood-risk taxonomy.

![Figure 7.14: K selection using elbow and silhouette plots; source: DRMS paper, Fig. 5, p. 8 [1]](paper_elbow_silhouette.png)

Figures 7.15 and 7.16 reproduce the study's cluster analysis and agreement view. Agreement between cluster labels and supervised categories can reveal different district profiles. It is not a substitute for an external ground-truth outcome because the methods can use overlapping input information.

![Figure 7.15: Assam-study clustering analysis; source: DRMS paper, part of Fig. 6, p. 9 [1]](paper_clusters.png)

![Figure 7.16: Cluster/class agreement analysis; source: DRMS paper, part of Fig. 6, p. 9 [1]](paper_agreement.png)

### 7.4.3 Research maps and resource recommendations

Figures 7.17 and 7.18 reproduce the manuscript's Assam severity and risk-tier maps. Figure 7.19 reproduces its decision-support dashboard. These are images of the research study and differ from the current React screens in Section 7.1.

The reproduced research-dashboard image includes a “97% model accuracy” card. That displayed value conflicts with the manuscript's approximately 79% cross-validation result and is not accepted as a verified metric in this report. The image is retained as supplied to document the research interface; the numerical evaluation discussion in Section 7.2 takes precedence.

![Figure 7.17: Assam research severity map; source: DRMS paper, Fig. 7, p. 10 [1]](paper_severity_map.png)

![Figure 7.18: Assam research K-Means risk-tier map; source: DRMS paper, map on p. 10 [1]](paper_risk_map.png)

![Figure 7.19: Research decision-support dashboard; source: DRMS paper, Fig. 8, p. 11 [1]](paper_dashboard.png)

The manuscript's baseline assigns Lakhimpur a HIGH class and reports food, water, medical and shelter recommendations based on the study's formulas. Table 7.3 reproduces two examples for context. They are estimated planning outputs from [1, Table 3], not confirmed stock requests or independently verified demand.

@table Table 7.3: Sample baseline recommendations reported in the Assam manuscript
| District | Study class | Study population | Food units | Water, litres | Medical / shelter units |
| Lakhimpur | HIGH | 1,042,137 | 1,042,137 | 4,168,548 | 208,427 / 416,854 |
| Karimganj | MEDIUM | 1,228,686 | 573,796 | 2,295,185 | 114,759 / 229,518 |

## 7.5 Comparison of Results with Existing Systems

Direct numerical comparison requires the same target, data split and decision constraints. The Assam classifier, the national severity regressor, a spatial hazard model and a logistics solver solve different tasks. Their headline scores cannot be ranked as if they were measured on one benchmark.

Table 7.4 summarizes what can be defensibly compared. The current implementation broadens the software workflow and provides national source-record browsing, while the manuscript supplies a focused research experiment and interpretability material.

@table Table 7.4: Research study versus current implementation
| Aspect | Supplied Assam study | Current repository |
| Geographic experiment | 33 Assam districts | 816 raw rows; 732 cleaned pairs; Assam view has 33 districts |
| Analytical table | 47 study attributes | 40 CSV columns; 12 regressor inputs |
| Prediction task | Three-class XGBoost classification | Numerical XGBoost regression through a dedicated API |
| Dashboard scoring | Study outputs | Historical-severity adjustment with simulated rainfall |
| Clustering and SHAP | Reported and illustrated | Not active backend modules |
| Resource categories | Food, water, medical kits and shelter | Rescue teams, boats, medical units, camps and helicopters |
| Allocation method | Formula-based baseline | Severity-ordered greedy pool allocation |
| Interface | Streamlit research dashboard | React/FastAPI application with seven views |
| Evaluation | Reported 79% accuracy; metric discrepancies noted | 23 offline checks and successful frontend build; no new predictive score |

## 7.6 Inference Drawn

DRMS demonstrates that district data, map interaction and planning modules can be integrated within one usable software workflow. The supplied manuscript adds a complementary investigation of classification, clustering and interpretation. The report's evidence supports software functionality and analytical traceability, while leaving operational effectiveness and independent predictive validity open.

The most consequential improvements are data and contract improvements: reconcile geographic names, document severity construction, align rainfall units, use a common feature-preparation function and create a versioned planning snapshot. These changes would make later model comparisons and allocation experiments more meaningful than adding complexity alone.

## 7.7 Sustainability Impact Assessment and Rubric Justification

### 7.7.1 Assessment boundary and reporting basis

The boundary covers local software development and demonstration, data preparation, inference, API responses and browser use. It excludes real field travel, procurement, relief distribution and infrastructure operation. The reporting snapshot is 19 November 2026. Measured evidence consists of record counts, local checks, build output and screenshots. Energy, emissions, user benefit and agency outcomes were not measured.

### 7.7.2 Material sustainability topics

@table Table 7.5: Material sustainability topics and available evidence
| Dimension | Project relevance | Indicator and evidence | Limitation |
| Compute and network use | Data loading, bundle size and geographic payloads | Startup caches; 862.89 kB minified JS bundle; separate GeoJSON request | No energy meter or repeated resource profile |
| Hardware and material use | Development on existing equipment | Design supports ordinary development computers | No hardware inventory or life-cycle assessment |
| Inclusion and usability | Non-specialists interpret colour and numerical risk | Textual risk labels, tables and actual screens | No representative user study or formal accessibility audit |
| Safety and accountability | Recommendations may influence planning | Explicit heuristic definitions and source boundaries in this report | No field validation or deployment approval |
| Privacy and governance | District aggregates and provider configuration | No beneficiary-level data in the reviewed workflow | Provenance, access control and audit logging remain incomplete |

### 7.7.3 Targets and progress

The following targets define a next evaluation cycle rather than claiming achieved reductions. They should be reviewed with the mentor before a deployment study.

@table Table 7.6: Sustainability-related improvement targets
| Topic | Current baseline | Proposed next target | Evidence needed |
| Initial frontend transfer | 862.89 kB minified main JS; 260.52 kB gzip estimate | Evaluate route-based splitting and compare equivalent builds | Saved build reports and browser transfer measurements |
| Geographic transfer | National payload available; state filtering implemented | Reuse cached boundaries and measure repeat-transfer reduction | Network traces with cold/warm conditions |
| Explanation consistency | Several score paths and threshold schemes | One versioned score/source contract across screens and CSV | Cross-view comparison checks |
| Inclusive operation | Browser screens captured; no user baseline | Evaluate keyboard navigation and task completion with a defined sample | Accessibility checklist and consented feedback |
| Allocation fairness | Severity-ordered heuristic | Compare minimum district fulfillment across baseline strategies | Category-wise demand and allocation results |

### 7.7.4 SDG alignment and evidence

The connection to SDG targets 11.5, 11.b, 13.1 and 13.3 is a design intent supported by the implemented planning functions and educational explanation [8], [9]. The local outputs are tested software artefacts. They do not establish reductions in disaster losses, national resilience indicators or greenhouse-gas emissions. A field evaluation with appropriate baseline data is required for those claims.

### 7.7.5 Sustainability assessment rubric

The template defines six weighted criteria rated from zero to three [12]. Table 7.7 applies a transparent formative self-assessment to the evidence in this report. It is not an institutional grade or examiner approval. Weighted points are calculated as rating/3 × weight.

@table Table 7.7: Formative sustainability rubric and justification
| Criterion | Weight | Rating | Points | Evidence-based justification |
| A. Scope, materiality and baseline | 15 | 3 | 15.00 | Local boundary, reporting snapshot and unmeasured topics stated explicitly |
| B. Environmental/resource impacts | 20 | 1 | 6.67 | Relevant resource issues identified; no direct energy or emissions measurement |
| C. Social value, inclusion and safety | 20 | 2 | 13.33 | Stakeholders, interface and safety limitations documented; user study pending |
| D. Governance, privacy, security and ethics | 20 | 2 | 13.33 | Aggregate data and source risks reviewed; authentication and licence register pending |
| E. SDG linkage and measurable targets | 10 | 2 | 6.67 | Target-level connection and evaluation indicators defined; broad impact unmeasured |
| F. Measurement, transparency and improvement | 15 | 2 | 10.00 | Reproducible local checks and sources; research experiments not independently rerun |
| Formative total | 100 | — | 65.00 | Suggested template band: satisfactory; subject to mentor/examiner review |

### 7.7.6 Evidence and limitations statement

The sustainability discussion is strongest in disclosure, software reuse and a reproducible documentation boundary. It remains preliminary for energy, environmental savings and user outcomes. Proposed targets are labelled as future measurements, and simulated planning quantities are not presented as achieved relief benefits. The absence of an energy or field baseline is itself a finding that should guide the next project stage.

# CHAPTER 8: CONCLUSION

DRMS connects district records, geographic views, prediction and response-planning calculations in one academic prototype. The current React/FastAPI application provides state selection, seven functional views, a dedicated XGBoost regression endpoint, weighted priorities, greedy resource estimates, route information and CSV export. Runtime inspection verified 732 unique district/state pairs after cleaning 816 source records, and all 23 local checks passed.

The supplied Assam manuscript contributes the research framing, a 33-district classification and clustering study, explanation material and resource-baseline examples. Its images and reported findings have been incorporated with clear attribution. Its classification accuracy is not assigned to the current regressor, and inconsistent study metrics are disclosed rather than repeated as established fact.

The main conclusion is that an integrated interface can make district planning information inspectable, but sound operational decisions require stronger data provenance, consistent calculations and independent validation. The project is therefore a foundation for further research and engineering work rather than a validated autonomous disaster-response service.

## 8.1 Limitations

The source datasets do not include a complete acquisition and permission register. Geographic vintages and polygon coverage differ. The national target and DFSI definition need original documentation. Duplicate raw records, pre-split imputation and synthetic feature construction limit the defensibility of the current training procedure.

The dashboard uses simulated weather and a heuristic score; the ML route uses a regressor; alert details and exports can compute their own scenarios. Rainfall units and consecutive-rain-day construction are not fully consistent. Probability and confidence fields are formula-based. The map legend and backend severity thresholds differ.

Resource quantities are modeled from ratios, and the available pool is not an audited warehouse inventory. Allocation order follows severity rather than the weighted score, while aggregate gap and coverage measures simplify unlike resource units. Route estimates do not establish road safety or flood accessibility. User authentication, persistent operational storage and a verified deployment are absent.

The research manuscript has only one HIGH-class observation and inconsistent numerical classification metrics. Its notebooks, raw predictions and complete analytical datasets were not provided. No field trial, calibrated forecast, formal usability evaluation, energy measurement or economic impact study is asserted.

## 8.2 Future Scope

The first priority is a shared data and scoring contract. Each result should carry an observation window, source, method, timestamp and version. Training and inference should use the same cleaning and feature functions. Historical severity, forecast severity, alert category and map colour should have explicit and consistent meanings.

The second priority is independent evaluation. Deduplicate before splitting, avoid preprocessing leakage and evaluate by district or event period where possible. Save the experiment environment, seeds, fold assignments, predictions and metrics. Reconcile the Assam classifier's reported table with its confusion matrix and collect enough high-severity observations for meaningful evaluation.

The third priority is operational resource modelling. Replace population-based availability estimates with an audited inventory and define category-specific demand. Compare baseline allocation strategies under the same stock limits. A proposed constrained formulation is to minimize weighted unmet demand, sum over districts and resources of p_i × max(0, d_ir − x_ir), subject to sum_i x_ir ≤ a_r and 0 ≤ x_ir ≤ d_ir. This formulation is a future extension, not an implemented solver result.

Further improvements include explicit fairness floors, time and vehicle-capacity constraints, provider-polyline decoding, live data provenance, secure user roles, persistent planning snapshots and monitoring. SHAP and clustering can be integrated as separate versioned services after their analytical value is independently established. Streaming platforms or distributed processing should be adopted only when workload measurements justify their additional complexity.

# REFERENCES

[1] P. Solanke, A. Kukreja, A. Lakshawani, and D. Bajaj, “A Data-Driven Intelligent Framework for Disaster Risk Assessment and Resource Allocation Optimization,” supplied DRMS research manuscript, 14 pp., publication status not established, reviewed Nov. 19, 2026. Local source: docs/DRMS – Disater Relief Management System (1).pdf.

[2] DRMS project team, “Disaster Relief Management System: React/FastAPI repository, dataset and model artefacts,” local project source snapshot, reviewed Nov. 19, 2026. Primary paths: flood-dashboard/backend and flood-dashboard/frontend.

[3] C. Singha et al., “Spatial Analysis of Flood Hazard Zoning Map Using Novel Hybrid Machine Learning Technique in Assam, India,” Remote Sensing, vol. 14, no. 24, art. 6229, 2022, doi: 10.3390/rs14246229. https://www.mdpi.com/2072-4292/14/24/6229 . Note: the supplied manuscript attributes this title differently; this reference follows the publisher record.

[4] T. Chen and C. Guestrin, “XGBoost: A scalable tree boosting system,” in Proc. 22nd ACM SIGKDD Int. Conf. Knowledge Discovery and Data Mining, 2016, pp. 785–794, doi: 10.1145/2939672.2939785. https://arxiv.org/abs/1603.02754 .

[5] S. M. Lundberg and S.-I. Lee, “A unified approach to interpreting model predictions,” in Advances in Neural Information Processing Systems 30, 2017. https://arxiv.org/abs/1705.07874 .

[6] J. MacQueen, “Some methods for classification and analysis of multivariate observations,” in Proc. Fifth Berkeley Symp. Mathematical Statistics and Probability, vol. 1, 1967, pp. 281–297. https://digicoll.lib.berkeley.edu/record/113015 .

[7] E. N. Kapukaya and S. I. Satoglu, “A multi-objective dynamic resource allocation model for search and rescue and first aid tasks in disaster response by employing volunteers,” Logistics, vol. 9, no. 1, art. 41, 2025, doi: 10.3390/logistics9010041. https://www.mdpi.com/2305-6290/9/1/41 .

[8] United Nations Department of Economic and Social Affairs, “Goal 11: Sustainable cities and communities,” targets 11.5 and 11.b, accessed Nov. 19, 2026. https://sdgs.un.org/goals/goal11 .

[9] United Nations Department of Economic and Social Affairs, “Goal 13: Climate action,” targets 13.1 and 13.3, accessed Nov. 19, 2026. https://sdgs.un.org/goals/goal13 .

[10] G. James, D. Witten, T. Hastie, and R. Tibshirani, An Introduction to Statistical Learning: With Applications in R, 2nd ed. Springer, 2021. Author-maintained book resources: https://www.statlearning.com/ .

[11] D. Glaubman et al., “Predicting and managing impacts from catastrophic events,” U.S. Patent Application Publication US20130332474A1, Dec. 12, 2013; related grant publication US10445303B2, Oct. 15, 2019. Publication record: https://patents.google.com/patent/US20130332474A1/en . Legal status not independently determined.

[12] VESIT, Department of Computer Engineering, “Capstone Project–II Blackbook Template, Semester VII, Academic Year 2026–27,” supplied departmental template, 31 pp. Local source: docs/template Capstone_Project_II_26CMCP71_Blackbook_Template_SEM_VII_2026-27.docx.pdf.

# APPENDIX I: PROJECT EVIDENCE AND SUPPORTING DOCUMENTS

## A. IPR and Research Publication Evidence

The research manuscript supplied for this project is identified in Reference [1]. Its first page is reproduced in Figure A.1 to make the document identity and authorship traceable. The complete source PDF remains in the parent docs folder. A supplied manuscript is not a publication, presentation or acceptance certificate.

![Figure A.1: First page of the supplied DRMS manuscript, included as source-identity evidence [1]](paper_title_page.png)

@table Table A.1: Supporting-document register
| Document | Evidence available | Submission action |
| Research manuscript | Supplied 14-page DRMS PDF | Confirm final citation and publication status |
| Publication or presentation certificate | Not supplied | Attach only if issued |
| Patent/IPR filing evidence | Not supplied | Record “not applicable” unless an actual filing exists |
| Plagiarism report | Not supplied | Obtain the department-required report |
| AI-content detection report | Not supplied | Obtain the report if required by the department |
| Competition or award certificate | Not supplied | Attach if applicable; otherwise mark not applicable |
| Progress Review Sheet 1 | Not supplied | Attach the prescribed completed sheet |
| Progress Review Sheet 2 | Not supplied | Attach the prescribed completed sheet |
| Industry certificate | No industrial collaboration evidence supplied | Include only if applicable and issued |
| Video presentation link | Not supplied | Add the department-approved accessible folder link |

## B. Project Competition and Award Certificates

No competition or award certificate was supplied for this edition. This space is reserved for an issued certificate, if applicable. No award is claimed.

## C. Progress Review Sheets

Progress Review Sheets 1 and 2 must be attached in the department's prescribed format. Actual milestone dates, mentor remarks and signatures should be entered by the responsible team members and authorized reviewers. They have not been fabricated in this report.

## D. Additional Supporting Material

### D.1 Reproducible evidence files

@table Table A.2: Report-generation and evidence files
| File in docs/blackbook | Purpose |
| report_content.md | Editable chapter text and source attributions |
| build_report.py | Rebuilds the formatted Word report |
| collect_evidence.py | Runs offline application checks and records observed data facts |
| evidence.json | Data counts, 23 test results, selected timings and worked fixture |
| sources/runtime_snapshots.json | Local API outputs used to support this edition |
| make_assets.py | Extracts paper images and draws implementation diagrams/charts |
| capture_ui.py | Captures actual local application screens |
| sources/figure_manifest.json | Maps extracted images to source-PDF pages |
| sources/ui_capture.json | Records browser capture context and page errors |

### D.2 User guide

Start the backend from flood-dashboard/backend using the declared Python requirements and uvicorn app:app --reload --port 8000. Start the frontend from flood-dashboard/frontend using npm install followed by npm run dev. The ordinary development interface uses port 5173 and proxies /api requests to port 8000. Provider keys should be configured privately through the environment when live integration is required.

Select a state, inspect the dashboard and open the Weather, Analytics, Resources, Routing, Alerts and Reports pages. Use the source/status labels and this report's algorithm descriptions to interpret simulated and modeled outputs. Review any proposed allocation or route against real inventory, demand and access conditions before operational action.

### D.3 Submission preparation

The cover and signature pages use the supplied student details and mentor designation. Signature lines, approval dates and institutional grades remain blank for authorized completion. After any edits, update the Table of Contents, List of Figures and List of Tables in Word. Review the source-status register and attach the required certificates and review sheets before submission.

## E. Video Presentation

Department-approved video presentation folder: __________________________________________

Access verified by: __________________________    Date: __________________________
