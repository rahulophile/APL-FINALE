# CrowdShield AI

[![Python 3.12](https://img.shields.io/badge/Python-3.12-blue.svg)](https://www.python.org/downloads/release/python-3120/)
[![Next.js](https://img.shields.io/badge/Next.js-15-black.svg)](https://nextjs.org/)
[![Google ADK](https://img.shields.io/badge/Google-ADK-orange.svg)](https://github.com/google/google-adk)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

An advanced, multi-agent AI system for real-time crowd management, safety, and security at large-scale cricket stadiums. Powered by the Google Agent Development Kit (ADK) and Gemini.

## Features

- **Multi-Agent Architecture**: 6 specialized AI agents (Orchestrator, Crowd Flow, Security, Weather, Ticketing, Emergency) collaborating in real-time.
- **Predictive Crowd Flow**: Identifies bottlenecks before they become critical.
- **Real-Time Dashboards**: Premium Next.js UI with interactive heatmaps.
- **Privacy & Security**: Built-in GDPR compliance, RBAC, PII encryption, and strict audit logging.
- **Scalable Deployment**: Containerized on Google Cloud Run with serverless Firestore.

## Quickstart

### Prerequisites
- Python 3.12+
- Node.js 22+
- Firebase project
- Gemini API Key

### Backend Setup
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env # Add your keys
uvicorn app.main:app --reload
```

### Frontend Setup
```bash
cd frontend
npm install
cp .env.example .env.local
npm run dev
```

### Deployment
Use the included deployment script to deploy to Google Cloud Platform:
```bash
./deploy.sh
```

## Security & Privacy
This application implements strict security controls including:
- HTTP Security Headers (HSTS, CSP)
- Granular Rate Limiting
- Data Minimization (No PII in crowd analytics)
- GDPR Compliance Endpoints (Export/Erasure)
- Immutable Audit Logging

## License
MIT
