<p align="center">
  <img src="https://img.shields.io/badge/Google_ADK-Agentic_AI-4285F4?style=for-the-badge&logo=google&logoColor=white" alt="Google ADK"/>
  <img src="https://img.shields.io/badge/Gemini_2.5-Powered-EA4335?style=for-the-badge&logo=google&logoColor=white" alt="Gemini"/>
  <img src="https://img.shields.io/badge/Cloud_Run-Deployed-34A853?style=for-the-badge&logo=googlecloud&logoColor=white" alt="Cloud Run"/>
  <img src="https://img.shields.io/badge/Firebase-Auth_+_Firestore-FBBC05?style=for-the-badge&logo=firebase&logoColor=black" alt="Firebase"/>
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Next.js-16-000000?style=for-the-badge&logo=nextdotjs&logoColor=white" alt="Next.js"/>
</p>

<h1 align="center">🏟️ CrowdShield AI</h1>

<h3 align="center">
  <em>Multi-Agent AI Stadium Command Platform</em>
</h3>

<p align="center">
  <strong>10 Autonomous AI Agents • Real-Time Digital Twin • Predictive Crowd Intelligence • Swarm Emergency Response</strong>
</p>

<p align="center">
  <a href="https://crowdshield-web-238327312902.us-central1.run.app">🌐 Live Demo</a> •
  <a href="https://crowdshield-api-238327312902.us-central1.run.app">⚡ API Endpoint</a> •
  <a href="#architecture">📐 Architecture</a> •
  <a href="#demo-scenarios">🎬 Demo Scenarios</a>
</p>

---

## 🎯 The Problem

> **Massive crowds at cricket matches create dangerous bottlenecks, severe security vulnerabilities, and logistical chaos during highly congested pre- and post-match movements.**

Current stadium operations rely on **fragmented, manual systems** — leaving security and volunteers unable to adapt instantly to rapid crowd surges, unpredictable weather shifts, or emerging threats. Organizers urgently need an **integrated, real-time command platform** to unify ticketing, dynamically route crowd flow, and automate emergency responses for a safe and seamless fan experience.

### The Scale of the Challenge
- **50,000+ fans** moving through 4 zones, 8 corridors, and 4 gates simultaneously
- **15-minute windows** where crowd density can spike from safe → critical
- **Weather shifts** that instantly make uncovered zones dangerous
- **Security threats** that require coordinated response across all zones in seconds

---

## 💡 Our Solution: CrowdShield AI

CrowdShield AI is a **production-grade, multi-agent AI command platform** that transforms stadium operations from reactive to predictive. Built entirely on the **Google technology stack**, it deploys **10 autonomous AI agents** powered by **Google ADK (Agent Development Kit)** and **Gemini 2.5**, orchestrated in real-time to protect 50,000+ fans.

### What Makes CrowdShield Different

| Traditional Systems | CrowdShield AI |
|---|---|
| Manual CCTV monitoring | 🤖 **10 AI agents** analyzing crowds autonomously |
| Static gate assignments | 🎫 **Dynamic smart ticketing** with live gate rerouting |
| Fragmented radio communication | 📢 **Swarm communication** — synchronized phone alerts to thousands |
| Reactive emergency response | 🔮 **Predictive engine** — 15-min advance bottleneck warnings |
| Paper-based volunteer coordination | 👷 **AI Copilot** auto-assigns tasks based on proximity & skill |
| No weather adaptation | 🌧️ **Weather-adaptive ops** — auto-adjusts zone capacities |

---

## 🚀 Live Deployment

> **Fully deployed on Google Cloud Platform — both services live and serving traffic.**

| Service | URL | Infrastructure |
|---|---|---|
| 🌐 **Frontend Dashboard** | [crowdshield-web-238327312902.us-central1.run.app](https://crowdshield-web-238327312902.us-central1.run.app) | Cloud Run (Next.js 16) |
| ⚡ **Backend API** | [crowdshield-api-238327312902.us-central1.run.app](https://crowdshield-api-238327312902.us-central1.run.app) | Cloud Run (FastAPI + Uvicorn) |
| 🔐 **Auth & Database** | Firebase Auth + Cloud Firestore | Firebase Security Rules + RBAC |
| 📊 **Real-Time Streaming** | WebSocket `/ws/dashboard` | 2-second live state broadcasts |

---

<a id="architecture"></a>
## 📐 System Architecture

### 10-Agent Agentic Architecture (Google ADK)

CrowdShield deploys a **hierarchical multi-agent system** using Google's Agent Development Kit, with agents organized into sensing, action, and emergency layers:

```mermaid
graph TB
    subgraph "🖥️ Frontend — Next.js 16 + React 19"
        subgraph "Command Center"
            UI["🎛️ Dashboard UI"]
            HM["🏗️ Digital Twin Heatmap"]
            AF["📋 Agent Activity Feed"]
            EC["🚨 Emergency Controls"]
            CC["💬 Chat Command Interface"]
        end
        subgraph "Fan App"
            FN["📱 Fan Navigation"]
            FA["📢 Swarm Alerts"]
            FT["🎫 Smart Ticket"]
        end
    end

    subgraph "🔀 API Layer — FastAPI"
        GW["REST API Gateway"]
        WS["WebSocket Server"]
        AUTH["🔐 Firebase Auth + RBAC"]
    end

    subgraph "🧠 AI Agent Layer — Google ADK + Gemini 2.5"
        OA["🎯 Orchestrator Agent"]

        subgraph "ParallelAgent — Sensing Layer"
            CA["👥 Crowd Flow + Prediction"]
            SA["🛡️ Security Sentinel"]
            WA["🌦️ Weather-Adaptive Ops"]
            DT["🏗️ Digital Twin Agent"]
        end

        subgraph "ParallelAgent — Action Layer"
            TA["🎫 Smart Ticketing Agent"]
            NA["🧭 Navigation Agent"]
            VA["👷 Volunteer Copilot"]
        end

        subgraph "SequentialAgent — Emergency Pipeline"
            SC["📢 Swarm Communication"]
            EA["🚨 Emergency Agent"]
        end
    end

    subgraph "💾 Data Layer"
        FS["☁️ Cloud Firestore"]
        SS["⚡ Shared Session State"]
    end

    UI --> GW
    FN --> GW
    GW --> AUTH --> OA
    WS --> SS
    OA --> CA & SA & WA & DT & TA & NA & VA & SC & EA
    CA --> SS
    DT --> SS
```

### Agent Orchestration Pattern

The system uses ADK's `sub_agents` pattern for intelligent delegation:

```
User Command → Orchestrator
                  ├─→ ParallelAgent (Sensing Layer)
                  │     ├─→ Crowd Flow Agent    → density analysis + 15-min predictions
                  │     ├─→ Security Sentinel   → threat detection + panic wave analysis
                  │     ├─→ Weather Agent       → adaptive capacity adjustment
                  │     └─→ Digital Twin Agent  → full stadium state snapshot
                  │
                  ├─→ ParallelAgent (Action Layer)
                  │     ├─→ Smart Ticketing     → dynamic gate rerouting
                  │     ├─→ Navigation Agent    → A* crowd-aware pathfinding
                  │     └─→ Volunteer Copilot   → proximity-based task assignment
                  │
                  └─→ SequentialAgent (Emergency Pipeline)
                        ├─→ Swarm Communication → mass fan coordination
                        └─→ Emergency Agent     → protocol activation + evacuation
```

---

## 🧠 The 10 AI Agents — Deep Dive

### 1. 🎯 Orchestrator Agent
**The brain of CrowdShield.** Receives operator commands via natural language, assesses the situation using `get_stadium_overview()`, and intelligently delegates to specialized sub-agents. Synthesizes multi-agent responses into coherent action plans with full audit logging.

### 2. 👥 Crowd Flow + Prediction Agent
**8 tools** including a real-time **prediction engine** using exponential smoothing:
- `predict_bottleneck()` — 10-15 min lookahead with confidence scores
- `detect_anomalous_flow()` — statistical deviation from expected patterns
- `generate_optimal_route()` — Dijkstra's on density-weighted zone graph
- `get_historical_crowd_pattern()` — match-phase models (pre-match, halftime, exit surge)

```python
# Prediction Algorithm: Exponential smoothing + match-phase overlay
# 1. Rolling window of 30 density samples (1/min per zone)
# 2. Exponential smoothing (α=0.3) for trend extraction
# 3. Match-phase base rate adjustment
# 4. Weather impact factor from shared state
# 5. Output: predicted density + confidence + recommended actions
```

### 3. 🛡️ Security Sentinel Agent
**7 tools** with AI-powered threat detection:
- **Reverse crowd movement** — density increasing while adjacent zones decrease
- **Panic wave detection** — rapid density redistribution across multiple zones
- **Abandoned object flagging** — stationary anomaly detection
- `classify_threat()` — Gemini-powered context-aware threat classification

### 4. 🌦️ Weather-Adaptive Operations Agent
**5 tools** that dynamically adjust operations based on weather:
- `trigger_weather_protocol()` — auto-reduces uncovered zone capacities by 40%
- `get_weather_adjusted_capacities()` — covered vs. uncovered zone calculations
- Real OpenWeatherMap integration with 5-min cache + fallback chain

### 5. 🎫 Smart Ticketing Agent
**7 tools** for dynamic, AI-optimized entry management:
- `optimize_gate_allocation()` — calculates optimal gate (min queue + min walk + min density)
- `assign_entry_slot()` — staggered entry time assignment
- `reroute_ticket_holder()` — live reroute: "Gate A crowded → Use Gate C"

### 6. 🚨 Emergency Agent
**6 tools** with multi-level protocol management:
- 4-level system: GREEN → YELLOW → ORANGE → RED
- `generate_evacuation_routes()` — graph-based optimal exit paths per zone
- `broadcast_pa_announcement()` — zone-specific announcements via state push

### 7. 🏗️ Digital Twin Agent
Maintains the **live computational model** of the entire stadium — every gate, corridor, parking area, food zone, exit path, and seating block tracked with live occupancy and flow data. Powers all other agents' spatial reasoning.

### 8. 🧭 Navigation Agent
**Google Maps-style indoor navigation** for fans:
- A* pathfinding on the stadium connectivity graph
- Edge weights: `base_distance × density_penalty × corridor_width_factor`
- Accessibility-aware routing (wider corridors, elevator access)
- `find_nearest_facility()` — washroom/food/medical with queue time estimates

### 9. 👷 Volunteer Copilot Agent
AI-powered volunteer management for 200+ volunteers across 4 roles:
- **Proximity-based assignment** — nearest available volunteer to incident
- **Automatic SOP push** — emergency procedures sent to relevant volunteers
- **Coverage balancing** — rebalances volunteers if zones are under-covered

### 10. 📢 Swarm Communication Agent
**Mass fan coordination** during emergencies:
- 📱 Synchronized phone vibration patterns (alert codes)
- 🔦 Coordinated phone flashlight patterns via WebSocket
- 🗣️ Multilingual voice instructions (EN/HI) via Web Speech API
- ➡️ Directional arrows on fan screens ("→ Gate 5")

---

## 🏗️ Digital Twin Model

The stadium is modeled as a **connected graph** for pathfinding and flow analysis:

```
                    ┌─────────────────────┐
                    │    NORTH STAND      │
                    │  🏟️ 10,000 seats   │
                    │    (Covered ✅)      │
                    └──┬──────────────┬───┘
                       │              │
              NW Corridor (8m)  NE Corridor (8m)
                       │              │
        ┌──────────────┴──┐    ┌──────┴──────────────┐
        │  WEST STAND     │    │    EAST STAND       │
        │  🎩 VIP 15,000  │    │  🏏 15,000 seats   │
        │  (Covered ✅)    │    │  (Uncovered ❌)     │
        └──────────────┬──┘    └──────┬──────────────┘
                       │              │
              SW Corridor (8m)  SE Corridor (8m)
                       │              │
                    ┌──┴──────────────┴───┐
                    │    SOUTH STAND      │
                    │  🏟️ 10,000 seats   │
                    │    (Covered ✅)      │
                    └─────────────────────┘
```

**Total Capacity:** 50,000 seats | **4 Zones** | **8 Corridors** | **4 Entry/Exit Gates** | **8 Facilities** | **3 Parking Lots**

---

## 🛡️ Security & Compliance

| Layer | Implementation |
|---|---|
| **Authentication** | Firebase Auth with JWT token verification |
| **Authorization** | Role-Based Access Control (Admin, Operator, Security, Volunteer, Fan) |
| **API Security** | CORS middleware, rate limiting (slowapi), HTTPS enforced |
| **Data Encryption** | Fernet symmetric encryption for sensitive fields |
| **Firestore Rules** | Granular document-level access control with append-only audit logs |
| **Privacy** | GDPR-aligned consent management, data minimization |
| **Audit Trail** | Immutable agent action logging (no updates/deletes allowed) |
| **Security Headers** | HSTS, X-Content-Type-Options, X-Frame-Options, Referrer-Policy |

### Firestore Security Rules

```javascript
// Audit logs: append-only, no updates or deletes
match /audit_logs/{document=**} {
  allow read: if hasRole('admin') || hasRole('security');
  allow create: if isAuthenticated();
  allow update, delete: if false;  // Immutable audit trail
}
```

---

## ⚡ API Reference

### Core Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/agents/command` | Natural language command to AI orchestrator |
| `GET` | `/api/crowd/zones` | Real-time zone densities |
| `POST` | `/api/crowd/reroute` | Trigger crowd rerouting |
| `GET` | `/api/ticketing/gates` | Live gate statuses + throughput |
| `GET` | `/api/security/alerts` | Active security alerts |
| `POST` | `/api/simulator/start` | Start crowd simulation |
| `WS` | `/ws/dashboard` | Real-time dashboard data stream (2s intervals) |

### Advanced Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/predictions/zones` | 15-min density predictions for all zones |
| `GET` | `/api/predictions/bottlenecks` | Zones at risk of overload |
| `POST` | `/api/navigation/route` | A* crowd-aware pathfinding |
| `GET` | `/api/navigation/facilities` | Nearest facilities with queue times |
| `POST` | `/api/swarm/alert` | Send swarm alert to fan devices |
| `GET` | `/api/volunteers/positions` | All volunteer locations |
| `GET` | `/api/twin/snapshot` | Full digital twin state dump |

---

<a id="demo-scenarios"></a>
## 🎬 Demo Scenarios

### Scenario 1: Pre-Match Surge
```
1. Simulator starts → gate throughput increases
2. Crowd Flow Agent predicts: "Zone E will hit 90% in 12 minutes"
3. Ticketing Agent auto-reroutes: "Redirect Gate E arrivals to Gate N"
4. Dashboard heatmap updates in real-time with predictions overlay
```

### Scenario 2: Weather Emergency
```
1. Weather Agent detects: "Heavy rain incoming in 30 minutes"
2. Auto-triggers weather protocol:
   - East Stand (uncovered) capacity reduced by 40%
   - Covered zone exits prioritized
   - Food vendor shutdown in open areas
3. Navigation Agent recalculates routes avoiding uncovered zones
```

### Scenario 3: Security Incident
```
1. Security Sentinel detects: "Panic wave in Zone S — rapid density drop"
2. Emergency Agent activates: ORANGE protocol for South Stand
3. Swarm Agent sends: directional arrows ("→ Gate S") to 10,000 phones
4. Volunteer Copilot deploys: nearest 15 emergency responders to Zone S
5. Evacuation routes generated by pathfinding engine
```

### Scenario 4: Natural Language Command
```
Operator types: "What's happening at the North Stand?"

Orchestrator:
  → Delegates to Crowd Flow Agent → "Zone N at 72%, trending up"
  → Delegates to Security Sentinel → "No threats detected"
  → Delegates to Weather Agent → "Clear skies, no impact"
  → Synthesizes: "North Stand is at 72% capacity and rising gradually.
     No security concerns. Weather is clear. Prediction shows it will
     reach 85% in 8 minutes — consider opening Gate N wider."
```

---

## 🏗️ Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| **AI Framework** | [Google ADK](https://google.github.io/adk-docs/) (Agent Development Kit) | Multi-agent orchestration with `sub_agents` pattern |
| **LLM** | Gemini 2.5 Flash | Agent reasoning, threat classification, NL understanding |
| **Backend** | FastAPI + Uvicorn | Async REST API + WebSocket server |
| **Frontend** | Next.js 16 + React 19 | Server-side rendered dashboard with real-time updates |
| **Auth** | Firebase Authentication | JWT-based auth with custom role claims |
| **Database** | Cloud Firestore | Real-time document database with security rules |
| **Hosting** | Google Cloud Run | Auto-scaling containerized deployment |
| **Encryption** | Fernet (cryptography) | Symmetric encryption for sensitive data at rest |
| **Weather API** | OpenWeatherMap | Real-time weather data with cache + fallback |
| **State Management** | In-Memory Singleton + WebSocket | 2-second live state broadcasts to all clients |

---

## 📁 Project Structure

```
CrowdShield-AI/
├── backend/
│   ├── app/
│   │   ├── agents/                    # 🧠 10 AI Agents (Google ADK)
│   │   │   ├── orchestrator.py        #   Primary command agent
│   │   │   ├── crowd_flow.py          #   Crowd analysis + prediction
│   │   │   ├── security_sentinel.py   #   Threat detection AI
│   │   │   ├── weather_agent.py       #   Weather-adaptive operations
│   │   │   ├── ticketing_agent.py     #   Smart gate management
│   │   │   ├── emergency_agent.py     #   Emergency protocol handler
│   │   │   ├── digital_twin.py        #   Stadium model agent
│   │   │   ├── navigation.py          #   Fan indoor navigation
│   │   │   ├── volunteer.py           #   Volunteer copilot
│   │   │   └── swarm.py               #   Mass fan communication
│   │   │
│   │   ├── services/                  # ⚙️ Core Services
│   │   │   ├── state_manager.py       #   Central state singleton
│   │   │   ├── simulator.py           #   Crowd simulation engine
│   │   │   ├── prediction_engine.py   #   15-min predictive analytics
│   │   │   ├── pathfinding_service.py #   A* graph navigation
│   │   │   ├── weather_service.py     #   OpenWeatherMap integration
│   │   │   ├── firestore_service.py   #   Cloud Firestore persistence
│   │   │   ├── encryption_service.py  #   Fernet data encryption
│   │   │   ├── audit_service.py       #   Immutable audit logging
│   │   │   ├── privacy_service.py     #   GDPR consent management
│   │   │   └── monitoring_service.py  #   Health & performance monitoring
│   │   │
│   │   ├── routers/                   # 🔀 API Routes
│   │   │   ├── agents.py              #   /api/agents/* — AI command interface
│   │   │   ├── crowd.py               #   /api/crowd/* — density data
│   │   │   ├── security.py            #   /api/security/* — threat alerts
│   │   │   ├── ticketing.py           #   /api/ticketing/* — gate management
│   │   │   ├── simulator.py           #   /api/simulator/* — simulation control
│   │   │   └── privacy.py             #   /api/privacy/* — consent management
│   │   │
│   │   ├── models/                    # 📊 Data Models
│   │   │   ├── schemas.py             #   Pydantic models for all entities
│   │   │   └── stadium.py             #   Digital Twin: zones, corridors, gates
│   │   │
│   │   ├── middleware/                # 🔐 Security
│   │   │   └── auth.py                #   Firebase Auth + RBAC middleware
│   │   │
│   │   ├── config.py                  #   Environment configuration
│   │   └── main.py                    #   FastAPI app + WebSocket server
│   │
│   ├── tests/                         # 🧪 Test Suite
│   │   ├── test_agents.py
│   │   ├── test_api.py
│   │   ├── test_schemas.py
│   │   ├── test_security.py
│   │   ├── test_simulator.py
│   │   └── test_privacy.py
│   │
│   ├── Dockerfile                     # Container: Python 3.12-slim
│   └── pyproject.toml                 # Dependencies + tooling config
│
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── page.tsx               #   Login / Auth page
│   │   │   ├── dashboard/page.tsx     #   Main command center dashboard
│   │   │   ├── privacy/page.tsx       #   Privacy policy page
│   │   │   └── globals.css            #   Design system (dark mode, glassmorphism)
│   │   │
│   │   ├── components/                # 🎨 UI Components
│   │   │   ├── StadiumHeatmap.tsx     #   Interactive digital twin visualization
│   │   │   ├── AgentFeed.tsx          #   Live AI agent activity stream
│   │   │   ├── ChatCommand.tsx        #   Natural language command interface
│   │   │   ├── EmergencyPanel.tsx     #   Emergency protocol controls
│   │   │   ├── WeatherWidget.tsx      #   Live weather + impact status
│   │   │   ├── GateStatus.tsx         #   Gate throughput monitoring
│   │   │   ├── CapacityGauge.tsx      #   Stadium capacity visualization
│   │   │   ├── SimulatorControls.tsx  #   Simulation speed & scenario control
│   │   │   └── ConsentBanner.tsx      #   GDPR consent management
│   │   │
│   │   ├── hooks/                     # 🔗 React Hooks
│   │   │   ├── useWebSocket.ts        #   Real-time data with auto-reconnect
│   │   │   └── useAgents.ts           #   AI command interface hook
│   │   │
│   │   └── lib/                       # 📚 Utilities
│   │
│   ├── Dockerfile                     # Multi-stage: Node 22 Alpine
│   ├── next.config.ts                 # Standalone output for Docker
│   └── package.json
│
├── firebase.json                      # Hosting + Firestore config
├── firestore.rules                    # Security rules (RBAC + append-only audit)
├── deploy.sh                          # One-command GCP deployment
└── README.md
```

---

## 🛠️ Getting Started

### Prerequisites
- Python 3.12+
- Node.js 22+
- Google Cloud SDK (`gcloud`)
- Gemini API Key ([Get one](https://aistudio.google.com/apikey))

### Local Development

```bash
# 1. Clone the repository
git clone https://github.com/rahulophile/APL-FINALE.git
cd APL-FINALE

# 2. Backend Setup
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"

# Set environment variables
export GEMINI_API_KEY=your_gemini_api_key
export FERNET_KEY=$(python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())")

# Start API server
uvicorn app.main:app --reload --port 8080

# 3. Frontend Setup (new terminal)
cd frontend
npm install
npm run dev
```

Open http://localhost:3000 → Click "Access Command Center" → Dashboard loads with live data.

### Run Tests

```bash
cd backend
pytest tests/ -v --tb=short --cov=app --cov-report=term-missing
```

### Deploy to Google Cloud

```bash
# One-command deployment
export GEMINI_API_KEY=your_key
export FERNET_KEY=your_fernet_key
bash deploy.sh
```

This deploys both services to Cloud Run with auto-scaling, HTTPS, and public access.

---

## 🔬 Innovation Highlights

### 1. Predictive Crowd Intelligence
Unlike reactive monitoring systems, CrowdShield's **prediction engine** uses exponential smoothing on rolling density windows, overlaid with match-phase models, to predict bottlenecks **15 minutes before they occur** — giving operators a crucial response window.

### 2. Swarm Emergency Communication
During emergencies, CrowdShield can instantly coordinate **thousands of fans** through their smartphones — synchronized flashlight patterns for visibility, vibration codes for attention, multilingual voice instructions, and directional arrows — all zone-targeted via WebSocket.

### 3. Agent-to-Agent Collaboration
The 10 agents don't work in isolation. Via the **shared session state**, agents continuously read each other's outputs:
- Weather Agent reduces zone capacity → Crowd Flow Agent updates predictions → Ticketing Agent reroutes gates → Navigation Agent recalculates paths
- This creates **emergent intelligence** — the system adapts holistically without explicit programming for every scenario.

### 4. Digital Twin Architecture
The stadium isn't just a database — it's a **computational graph** where zones are nodes, corridors are weighted edges, and real-time density flows through the topology. This enables genuine A* pathfinding that accounts for live crowd conditions, not just static distances.

---

## 📊 Scalability Architecture

```
                    ┌─────────────────────────────────────────┐
                    │          Google Cloud Run                │
                    │  ┌─────────────┐  ┌─────────────┐      │
  Users ──HTTPS──▶  │  │  Frontend   │  │  Backend    │      │
                    │  │  (Next.js)  │  │  (FastAPI)  │      │
                    │  │  Auto-scale │  │  Auto-scale │      │
                    │  └─────────────┘  └──────┬──────┘      │
                    └──────────────────────────┼──────────────┘
                                               │
                    ┌──────────────────────────┼──────────────┐
                    │          Google Cloud     │              │
                    │  ┌─────────────┐  ┌──────┴──────┐      │
                    │  │  Firebase   │  │  Gemini 2.5 │      │
                    │  │  Auth +     │  │  Flash API  │      │
                    │  │  Firestore  │  │  (ADK)      │      │
                    │  └─────────────┘  └─────────────┘      │
                    └─────────────────────────────────────────┘
```

- **Cloud Run**: Auto-scales from 0 to N instances based on traffic
- **Stateless API**: Shared state in singleton — scales horizontally with sticky sessions
- **WebSocket**: Persistent connections with auto-reconnect (exponential backoff)
- **Firestore**: Serverless NoSQL — scales to millions of reads/writes automatically

---

## 🏆 Built For

<p align="center">
  <strong>Google Cloud Build with AI — Agentic Premier League 2025</strong><br/>
  <em>Advancing stadium safety through multi-agent AI intelligence</em>
</p>

---

## 👥 Team

Built with ❤️ using Google ADK, Gemini 2.5, and the full Google Cloud stack.

---

<p align="center">
  <img src="https://img.shields.io/badge/Status-Live_on_GCP-34A853?style=flat-square&logo=googlecloud&logoColor=white" alt="Status"/>
  <img src="https://img.shields.io/badge/Agents-10_Autonomous-4285F4?style=flat-square&logo=google&logoColor=white" alt="Agents"/>
  <img src="https://img.shields.io/badge/Zones-4_×_50K_seats-EA4335?style=flat-square" alt="Capacity"/>
  <img src="https://img.shields.io/badge/Prediction-15_min_lookahead-FBBC05?style=flat-square" alt="Prediction"/>
</p>
