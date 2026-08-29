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

**VARUNA-AI** overcomes these physical bottlenecks by fusing geostationary satellite imagery (ISRO MOSDAC), atmospheric reanalysis (NCMRWF IMDAA), and high-resolution digital elevation models (ISRO CartoDEM) into a lightweight **Multi-Task Spatiotemporal Deep Learning Network**. The system delivers:
* **Sub-second Inference:** Generates pan-catchment hazard grids in $<80\text{ ms}$.
* **Actionable Lead Time:** Provides 2 to 6 hours of advance warning prior to severe ground impact.
* **Explainable AI (XAI):** Uses gradient attribution to expose the primary physical precursor behind every warning.
* **Automated Vernacular Dispatches:** Broadcasts Common Alerting Protocol (CAP) compliant notifications and speech advisories in regional Indian languages.

---

## 🔬 Physics-Informed Atmospheric Triad

VARUNA-AI is anchored on three physical atmospheric pillars and topographic hydrodynamics:
┌────────────────────────────────────────┐
              │          CONVECTIVE NOWCASTING         │
              └───────────────────┬────────────────────┘
                                  │
     ┌────────────────────────────┼────────────────────────────┐
     │                            │                            │
     ▼                            ▼                            ▼
┌──────────────────┐        ┌──────────────────┐        ┌──────────────────┐
│  MOISTURE (Fuel) │        │ INSTABILITY(Load)│        │ KINEMATICS(Lift) │
├──────────────────┤        ├──────────────────┤        ├──────────────────┤
│ INSAT-3D/3DR WV  │        │ IMDAA CAPE/CIN   │        │ INSAT-3D/3DR TIR │
│ Integrated Water │        │ Convective Avail.│        │ Cloud Top Temp   │
│ Vapor (IWV) Peak │        │ Potential Energy │        │ Drop Rate (CTT)  │
└────────┬─────────┘        └────────┬─────────┘        └────────┬─────────┘
│                           │                           │
└─────────────────────┬─────┴───────────────────────────┘
▼
┌─────────────────────┐
│ TOPOGRAPHY (Vector) │
├─────────────────────┤
│ CartoDEM (30m)      │
│ Slope (∇z) & Aspect │
└─────────────────────┘


1. **Moisture Convergence (The Fuel):** Derived from INSAT-3D/3DR Water Vapor ($6.8\,\mu\text{m}$) channels to detect boundary-layer moisture surges ($>55\text{ kg/m}^2$).
2. **Atmospheric Instability (The Energy):** IMDAA reanalysis thermodynamic soundings track $\text{CAPE} > 2500\text{ J/kg}$ and eroded $\text{CIN} < 30\text{ J/kg}$.
3. **Kinematic Updrafts (The Trigger):** INSAT-3D/3DR Thermal Infrared ($10.8\,\mu\text{m}$) computes brightness temperature cooling rates ($\Delta\text{CTT}/\Delta t \le -16\text{ K / } 15\text{ min}$), identifying rapid vertical convection.
4. **Orographic Channeling (The Catalyst):** CartoDEM $30\text{m}$ terrain elevation yields surface slope gradients ($\nabla z$) and flow accumulation to project flash flood runoffs.

---

## 🧠 Deep Learning Architecture

VARUNA-AI uses a **Multi-Task Learning (MTL) Spatiotemporal UNet** with shared feature encoders and task-specific decoders:

[ 8-Channel Dynamic Ingestion Tensor ]
(IWV, TIR1, CAPE, CIN, U-Wind, V-Wind, QPE, CartoDEM Slope)
│
▼
[ Shared Spatiotemporal Encoder ]
(DoubleConv + Residual Downsampling)
│
▼
[ Cross-Attention Bottleneck ]
│
▼
[ Shared Feature Decoder Mesh ]
(Skip-Connected Feature Reconstruction)
│
┌────────────────┼────────────────┐
▼                ▼                ▼
[ Head 1: CB ]   [ Head 2: FF ]   [ Head 3: TS ]
Cloudburst       Flash Flood      Thunderstorm
Probability      Inundation       Squall Risk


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

VARUNA-AI/
├── dashboard/
│   ├── index.html          # Glassmorphic early warning command UI
│   ├── style.css           # Weather-radar CSS theme & animations
│   └── app.js              # State engine, GIS rendering, and live stream
├── ingestion/
│   ├── init.py
│   └── mosdac_fetcher.py   # Satellite & reanalysis data ingestion pipelines
├── models/
│   ├── init.py
│   ├── spatiotemporal_unet.py # Multi-Task UNet model architecture
│   ├── loss_functions.py   # Combined Focal + Soft Dice Loss
│   └── explainability.py   # Gradient-based XAI attribution
├── pipeline/
│   ├── init.py
│   ├── inference_engine.py # Sub-second multi-task inference runner
│   └── alert_dispatcher.py # Priority alerting & audio broadcast logic
├── notebooks/
│   └── train_eval_mtl.py   # Model training & synthetic benchmark script
├── tests/
│   └── test_pipeline.py    # Automated test cases
├── requirements.txt        # Production dependencies
├── run_server.py           # FastAPI application entry point
├── .gitignore              # Git exclusion rules
└── README.md               # Project documentation


---

## 🚀 Quickstart Guide

### 1. Clone the Repository
```bash
git clone [https://github.com/shoubhyasinha21/VARUNA-AI.git](https://github.com/shoubhyasinha21/VARUNA-AI.git)
cd VARUNA-AI
