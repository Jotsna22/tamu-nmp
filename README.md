# Texas A&M 590 Organic Nutrient Management Plan

Web application that modernizes the legacy `590_Organic_NM_Plan_ver_5_Rev8-1-14.xlsm` workbook (NRCS Conservation Practice Standard 590).

The calculation engine is plain Python (`engine/`). The UI is FastAPI (`app/`). They do not import each other the other way around.

---

## 📊 Project Documentation


### For Feature Details
👉 [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)
- Major features breakdown (6 features, 18-20 hours)
- Technical stack
- Implementation highlights
- Testing & verification
- Repository structure

### For Technical Deep Dive
👉 [TECHNICAL_OVERVIEW.md](TECHNICAL_OVERVIEW.md)
- System architecture diagrams
- Data flow examples
- Runoff calculation engine details
- Regional routing logic
- State persistence patterns
- Code locations
- Client-side JavaScript

### Interactive Visual Overview
👉 [Project Overview Canvas](file:///Users/jotsna/.cursor/projects/Users-jotsna-Projects-tamu-nmp/canvases/project-overview.canvas.tsx)
- Visual summary of all features
- Time investment charts
- Challenge-solution mapping
- Deliverables checklist

---


## 🚀 Run Locally

### Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Start Server
```bash
python3 -m uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000

### Run Tests
```bash
python -m unittest discover -s tests -v
```

---




