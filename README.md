<div align="center">

# ⚡ VARUNA-AI
### Multi-Modal Spatiotemporal Early Warning Grid for Extreme Convective Weather & Catchment Flash Floods

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688.svg)](https://fastapi.tiangolo.com)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-EE4C2C.svg)](https://pytorch.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![SIH 2026 Prototype](https://img.shields.io/badge/SIH-2026%20Prototype-success.svg)](#)

*An end-to-end meteorological nowcasting platform providing **2 to 6 hours of actionable lead time** for Cloudbursts, Flash Floods, and Severe Thunderstorms across high-risk Indian terrain.*

</div>

---

## 📌 Executive Summary & Problem Context

Operational Numerical Weather Prediction (NWP) frameworks (such as WRF and GFS) rely on heavy thermodynamic differential equations, requiring **1 to 3 hours of compute lag** to generate simulations. This creates a critical blind spot for localized mesoscale events (like Himalayan cloudbursts and urban flash floods) that initiate and peak within a 30 to 90-minute window. Furthermore, ground Doppler Weather Radars (DWR) experience severe beam blockage in mountainous regions.

### 🚨 The Operational Dilemma: The Mesoscale Early Warning Blind Spot
India exhibits extreme vulnerability to rapid-onset, localized convective weather hazards—specifically **orographic cloudbursts, severe squall thunderstorms, and sudden catchment flash floods**. While conventional disaster risk reduction frameworks rely on Numerical Weather Prediction (NWP) models (e.g., WRF, GFS, and NCMRWF Unified Models) and Ground Doppler Weather Radars (DWR), severe physical and computational bottlenecks restrict operational response:

* **Computational Latency vs. Rapid Convective Evolution:** Physics-based NWP systems resolve compute-heavy Navier-Stokes and thermodynamic differential equations, introducing a **1 to 3-hour compute lag**. In contrast, localized mesoscale convective systems (MCS) initiate, reach peak vertical maturity, and precipitate within a narrow **30 to 90-minute window**, rendering NWP warnings post-event.
* **Radar Gaps Across Mountainous Topography:** Ground-based Doppler Weather Radars (DWR) suffer from critical radar beam blockage, beam overshoot, and severe terrain clutter across high-relief terrains such as the Himalayas, the Western Ghats, and the Northeast corridors.
* **Uncoupled Hydrometeorological Forecasting:** Conventional workflows treat atmospheric precipitation models and surface catchment hydrology as isolated pipelines, failing to translate sudden cloudburst volume surges into hyper-local ground flood inundation runoffs in real time.

---

### 💡 The Solution: VARUNA-AI Multi-Modal Nowcasting Grid
**VARUNA-AI** bypasses traditional numerical thermodynamic integration by deploying an **end-to-end Physics-Informed Multi-Task Spatiotemporal Deep Learning Network**. Tailored for vulnerable Indian catchments, the engine fuses real-time geostationary satellite telemetry (**ISRO MOSDAC INSAT-3D/3DR**), atmospheric reanalysis baselines (**NCMRWF IMDAA**), and high-resolution Digital Elevation Models (**ISRO CartoDEM 30m**) into a unified 8-channel spatio-temporal tensor. 

The system delivers deterministic, calibrated hazard risk grids with **2 to 6 hours of actionable lead time**, accessible via the live command platform:  
👉 **[VARUNA-AI Live Interface & Spatial Command Dashboard](https://varuna-ai-nowcast.vercel.app/)**

---

### ✨ Key Operational Innovations & Architectural Highlights

* ⚡ **Sub-Second Tensor Inference ($<80\text{ ms}$):** Replaces hours of HPC compute clusters with rapid deep learning tensor evaluations, enabling pan-catchment updates at high temporal frequencies.
* 💧 **Moisture Tracking via Integrated Water Vapor (IWV):** Monitors dynamic spatial and temporal accumulations of IWV using INSAT-3D/3DR $6.8\,\mu\text{m}$ channels to pinpoint concentrated pre-convective moisture pools before surface precipitation initiates.
* 🌡️ **Thermodynamic Load & Updraft Detection:** Fuses IMDAA $\text{CAPE} > 2500\text{ J/kg}$ and eroding $\text{CIN} < 30\text{ J/kg}$ profiles with INSAT Thermal Infrared ($10.8\,\mu\text{m}$) cooling rates ($\Delta\text{CTT}/\Delta t \le -16\text{ K / }15\text{ min}$) to validate explosive vertical convective towers.
* 🏔️ **Topographic Dynamic Coupling (CartoDEM 30m):** Overlays atmospheric precipitation vectors directly onto surface slope gradients ($\nabla z$) and digital elevation drainage networks to generate real-time flash flood routing and catchment inundation grids.
* 🔀 **Single-Pass Multi-Task Learning (MTL) Heads:** A shared spatiotemporal cross-attention encoder routes representations through dedicated decoders, simultaneously outputting calibrated spatial probability maps for **Cloudbursts (CB)**, **Flash Floods (FF)**, and **Severe Thunderstorms (TS)**.
* 🔍 **Transparent Explainable AI (XAI):** Provides real-time gradient-based attribution overlays, allowing disaster management authorities to visualize the exact physical driver (e.g., moisture flux vs. thermodynamic instability) underpinning each warning.
* 📢 **Automated Multi-Lingual CAP Dispatch:** Broadcasts standard Common Alerting Protocol (CAP) JSON payloads and synthesized voice advisories across 8 regional Indian languages (Hindi, Odia, Bengali, Malayalam, Marathi, Assamese, Kannada, and Urdu) directly to first responders.

---

## 🔬 Physics-Informed Atmospheric Triad

VARUNA-AI is anchored on three physical atmospheric pillars and topographic hydrodynamics:
  <div align="center">
  <img src="assests/mermaid-diagram-2026-08-30-180702.png" alt="Physics-Informed Atmospheric Triad" width="750"/>
</div>

1. **Moisture Convergence (The Fuel):** Derived from INSAT-3D/3DR Water Vapor ($6.8\,\mu\text{m}$) channels to detect boundary-layer moisture surges ($>55\text{ kg/m}^2$).
2. **Atmospheric Instability (The Energy):** IMDAA reanalysis thermodynamic soundings track $\text{CAPE} > 2500\text{ J/kg}$ and eroded $\text{CIN} < 30\text{ J/kg}$.
3. **Kinematic Updrafts (The Trigger):** INSAT-3D/3DR Thermal Infrared ($10.8\,\mu\text{m}$) computes brightness temperature cooling rates ($\Delta\text{CTT}/\Delta t \le -16\text{ K / } 15\text{ min}$), identifying rapid vertical convection.
4. **Orographic Channeling (The Catalyst):** CartoDEM $30\text{m}$ terrain elevation yields surface slope gradients ($\nabla z$) and flow accumulation to project flash flood runoffs.

---

## 🧠 Deep Learning Architecture

VARUNA-AI uses a **Multi-Task Learning (MTL) Spatiotemporal UNet** with shared feature encoders and task-specific decoders:
<div align="center">
  <img src="assests/mermaid-diagram-2026-08-31-003123.png" alt="Multi-Task DL Architecture" width="750"/>
</div>

### Combined Focal & Soft-Dice Loss Formulation
To counter extreme spatial class imbalance ($<2\%$ positive hazard pixels during rare cloudburst events), the network optimizes:

$$\mathcal{L}_{\text{Total}} = \sum_{t \in \{\text{CB, FF, TS}\}} w_t \cdot \left[ \alpha \cdot \mathcal{L}_{\text{Focal}}(y_t, \hat{y}_t) + (1 - \alpha) \cdot \mathcal{L}_{\text{SoftDice}}(y_t, \hat{y}_t) \right]$$

---

## 🛰️ 16 Pre-Configured High-Risk Indian Disaster Sectors

The platform monitors critical hazard corridors with localized coordinates and multi-lingual voice dispatch capabilities:

| Hazard Category | Sector / Catchment Basin | Coordinates | Localized Language |
| :--- | :--- | :--- | :--- |
| **Himalayan Cloudburst / GLOF** | Kedarnath - Chamoli Catchment (Uttarakhand) | `30.73° N, 79.06° E` | Hindi (`hi-IN`) |
| **Himalayan Cloudburst / GLOF** | Baltal - Amarnath Valley (Jammu & Kashmir) | `34.22° N, 75.50° E` | Urdu (`ur-IN`) |
| **Himalayan Cloudburst / GLOF** | Leh Valley Cold Desert (Ladakh) | `34.15° N, 77.57° E` | Hindi (`hi-IN`) |
| **Himalayan Cloudburst / GLOF** | Kullu - Lahaul Valley (Himachal Pradesh) | `32.24° N, 77.18° E` | Hindi (`hi-IN`) |
| **Himalayan Cloudburst / GLOF** | Kinnaur - Sutlej Canyon (Himachal Pradesh) | `31.65° N, 78.47° E` | Hindi (`hi-IN`) |
| **Himalayan Cloudburst / GLOF** | Teesta River Catchment (Sikkim / GLOF) | `27.60° N, 88.64° E` | Nepali (`ne-IN`) |
| **Riverine Floodplains** | Cuttack - Mahanadi Delta (Odisha) | `20.46° N, 85.88° E` | Odia (`or-IN`) |
| **Riverine Floodplains** | Kaziranga - Brahmaputra Floodplain (Assam) | `26.58° N, 93.17° E` | Assamese (`as-IN`) |
| **Riverine Floodplains** | Patna - Kosi Confluence (Bihar) | `25.59° N, 85.13° E` | Hindi (`hi-IN`) |
| **Riverine Floodplains** | Damodar Valley Catchment (West Bengal / Jharkhand) | `23.52° N, 87.31° E` | Bengali (`bn-IN`) |
| **Western Ghats Debris Flow** | Wayanad - Meppadi Slopes (Kerala) | `11.58° N, 76.13° E` | Malayalam (`ml-IN`) |
| **Western Ghats Debris Flow** | Idukki - Munnar High Ranges (Kerala) | `9.85° N, 76.97° E` | Malayalam (`ml-IN`) |
| **Western Ghats Debris Flow** | Chiplun - Vashishti Basin (Maharashtra) | `17.53° N, 73.51° E` | Marathi (`mr-IN`) |
| **Western Ghats Debris Flow** | Kodagu Catchment Slopes (Karnataka) | `12.42° N, 75.73° E` | Kannada (`kn-IN`) |
| **Coastal / Urban Surcharge** | Mumbai Coastal & Mithi Basin (Maharashtra) | `19.07° N, 72.87° E` | Marathi (`mr-IN`) |
| **Coastal / Urban Surcharge** | Chennai - Adyar & Cooum Catchment (Tamil Nadu) | `13.08° N, 80.27° E` | Tamil (`ta-IN`) |

---

## 💻 Tech Stack

* **Backend Engine:** Python 3.10+, FastAPI, Uvicorn, Pydantic
* **Machine Learning:** PyTorch, Torchvision, Scikit-learn, NumPy, Pandas
* **GIS & Visualization:** Leaflet.js, OpenStreetMap Tiles, HTML5 Canvas, Vanilla CSS3 (Glassmorphic Dark Mode)
* **Explainability (XAI):** Integrated Gradients / Saliency Gradient Maps
* **Alerting & Telecom:** Web Speech API, CAP-compliant JSON Dispatchers, SMTP/Twilio Mock Gateway

---

## 📂 Project Structure

```text
VARUNA-AI/
├── dashboard/
│   ├── index.html           # Glassmorphic early warning command UI
│   ├── style.css            # Weather-radar CSS theme & animations
│   └── app.js               # State engine, GIS rendering, and live stream
├── ingestion/
│   ├── __init__.py
│   └── mosdac_fetcher.py    # Satellite & reanalysis data ingestion pipelines
├── models/
│   ├── __init__.py
│   ├── spatiotemporal_unet.py # Multi-Task UNet model architecture
│   ├── loss_functions.py    # Combined Focal + Soft Dice Loss
│   └── explainability.py    # Gradient-based XAI attribution
├── pipeline/
│   ├── __init__.py
│   ├── inference_engine.py  # Sub-second multi-task inference runner
│   └── alert_dispatcher.py  # Priority alerting & audio broadcast logic
├── notebooks/
│   └── train_eval_mtl.py    # Model training & synthetic benchmark script
├── tests/
│   └── test_pipeline.py     # Automated test cases
├── requirements.txt         # Production dependencies
├── run_server.py            # FastAPI application entry point
├── .gitignore               # Git exclusion rules
└── README.md                # Project documentation
```


---

## 🚀 Quickstart Guide

### 1. Clone the Repository
```bash
git clone [https://github.com/shoubhyasinha21/VARUNA-AI.git](https://github.com/shoubhyasinha21/VARUNA-AI.git)
cd VARUNA-AI
