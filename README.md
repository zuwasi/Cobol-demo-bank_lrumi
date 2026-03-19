# Amp for Banking — COBOL Modernization Demo

## 🎬 Demo Video

**Watch the full demo on YouTube:**
[https://www.youtube.com/watch?v=Q1hd7oaxA8Q](https://www.youtube.com/watch?v=Q1hd7oaxA8Q)

---

## What This Is

A complete demo kit showing how [Amp](https://ampcode.com) (AI coding agent) can instantly understand, audit, and modernize a real COBOL banking application. Built for presenting to bank IT departments.

**Source COBOL project:** [RocketSoftware/BankDemo](https://github.com/RocketSoftwareCOBOLandMainframe/BankDemo) — 80+ COBOL programs, CICS transactions, VSAM/SQL backends, BMS screen maps.

## What's In This Repo

| Folder/File | Description |
|---|---|
| `slides.html` | 21-slide HTML presentation with cinematic AI-generated backgrounds |
| `demo_controller.py` | Python GUI controller — progress bar, slide sync, live Amp console |
| `run_demo.ps1` | PowerShell automation script (alternative to GUI controller) |
| `PRESENTER_GUIDE.md` | Per-slide talking points and rehearsal guide |
| `modernized-app/` | **Working REST API + modern web dashboard** (FastAPI) |
| `modernized-app/api.py` | 6 REST endpoints mapped from COBOL COMMAREA fields |
| `modernized-app/static/index.html` | Modern banking dashboard replacing BMS green screens |
| `cobol-source/` | Original COBOL source code from RocketSoftware BankDemo |
| `cobol-source/cobol/core/` | 80+ core COBOL programs (SBANK, BBANK, etc.) |
| `cobol-source/cobol/data/vsam/` | VSAM data access programs |
| `cobol-source/cobol/data/sql/` | SQL data access programs |
| `cobol-source/copybook/` | 82 copybooks (CBANKDAT.cpy, etc.) |
| `cobol-source/bms/` | 11 BMS screen maps |
| `cobol-source/jcl/` | 12 JCL batch jobs |
| `cobol-source/sql/` | DB2/XDB DDL scripts |
| `assets/slide-images/` | 21 cinematic slide background images |

## Quick Start

### 1. Clone and set up
```powershell
git clone https://github.com/zuwasi/Cobol-demo-bank_lrumi.git
cd Cobol-demo-bank_lrumi
```

### 2. Preview slides only
```powershell
# Open in browser, use Arrow keys to navigate, F11 for fullscreen
start slides.html
```

### 3. Run the modernized banking app
```powershell
pip install fastapi uvicorn
python modernized-app/api.py
# Open http://127.0.0.1:8899 — Login: C0001 / 1234
```

### 4. Run the full automated demo (with Amp)
```powershell
# Clone the original BankDemo repo for Amp to analyze
git clone https://github.com/RocketSoftwareCOBOLandMainframe/BankDemo.git C:\Users\danie\BankDemo

# Launch the GUI controller
python demo_controller.py

# Or use the PowerShell script
.\run_demo.ps1
```

## Demo Flow (21 Slides)

| # | Slide | Type |
|---|---|---|
| 1 | Title — Amp for Banking | Static |
| 2 | The Challenge Every Bank Faces | Static |
| 3 | What is Amp? | Static |
| 4 | The Demo Project: BankDemo | Static |
| 5 | Section: Instant Codebase Comprehension | Header |
| 6 | Demo 1a: Architecture Walkthrough | ⚡ Live Amp |
| 7 | Demo 1b: Data Structure Translation | ⚡ Live Amp |
| 8 | Demo 1c: Call Chain Mapping | ⚡ Live Amp |
| 9 | Section: Automated Bug & Risk Detection | Header |
| 10 | Demo 2a: Bug Detection | ⚡ Live Amp |
| 11 | Demo 2b: Hidden Business Rules | ⚡ Live Amp |
| 12 | Demo 2c: Security Audit | ⚡ Live Amp |
| 13 | Section: Modernization Assistance | Header |
| 14 | Demo 3a: REST API Generation | ⚡ Live Amp |
| 15 | Demo 3b: VSAM to SQL Conversion | ⚡ Live Amp |
| 16 | Section: Documentation Generation | Header |
| 17 | Demo 4: Complete Documentation Suite | ⚡ Live Amp |
| 18 | The Result: Live Modernized App | 🚀 App Launch |
| 19 | Return on Investment | Static |
| 20 | Enterprise-Ready for Banking | Static |
| 21 | Closing | Static |

## Demo Accounts (Modernized App)

| Customer ID | PIN | Name |
|---|---|---|
| C0001 | 1234 | Sarah Mitchell |
| C0002 | 5678 | James Rivera |
| C0003 | 9012 | Diana Chen |

## Built With

- **[Amp](https://ampcode.com)** — AI coding agent (analysis, code generation, documentation)
- **FastAPI** — REST API framework
- **Python/tkinter** — Demo controller GUI
- **Original COBOL source** — [RocketSoftware BankDemo](https://github.com/RocketSoftwareCOBOLandMainframe/BankDemo)
