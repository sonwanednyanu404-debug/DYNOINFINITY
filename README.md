# DYNOINFINITY ∞
## Beyond AI. Beyond Imagination.

DYNOINFINITY is an ultra-premium, next-generation AI Operating System (AIOS) and Workspace. Combining the power of IBM watsonx.ai, enterprise IBM Granite models, and standard multi-model pathways, DYNOINFINITY delivers a seamless, high-performance, and futuristic web, desktop, and mobile workspace.

---

## 🚀 Features

- **Multi-Model Cognitive Core:** Switch dynamically between IBM Granite, GPT-4o, Claude 3.5, Gemini, and DeepSeek.
- **Agent Orchestrator:** Collaborate with a multi-agent system (CTO, Developer, and Designer) simultaneously via the `@agent` flag.
- **Enterprise Security:** JWT asymmetric authentication, password encryption, and Role-Based Access Control (RBAC).
- **Stripe Payments:** Automated user tier upgrading to premium on successful stripe session checkout.
- **Speech & Vision Processing:** Bilingual OCR (English + Marathi), programmatically generated ReportLab PDFs, and live Text-to-Speech + Speech-to-Text translation.
- **PWA & Desktop-Ready:** Fully functional Progressive Web App with offline service worker caching and Tauri/Flutter compilation support.

---

## 🛠️ Project Structure

```text
dynoinfinity/
├── core-backend/          # FastAPI Backend Server
│   ├── app/
│   │   ├── main.py        # Gateway routers & endpoints
│   │   ├── api/           # Specialized payment and media APIs
│   │   ├── ai/            # Multi-model router & Agent orchestrator
│   │   ├── db/            # SQLAlchemy database models
│   │   ├── core/          # JWT configuration and auth
│   │   └── utils/         # OCR engine & PDF generator
├── web-frontend/          # Next.js 14+ UI Engine
│   ├── src/
│   │   ├── app/           # UI Context, Chat and Admin Views
│   │   ├── components/    # Glassmorphism base styling (GlassCard)
│   │   └── i18n/          # English and Marathi translation matrix
│   └── public/            # PWA manifest and service workers
├── docker/                # Multi-stage production container profiles
└── docs/                  # SVG Logos, brand guidelines, and builds
```

---

## ⚡ Quick Start

### 1. Prerequisites
- Docker & Docker Compose
- Node.js (v18+)
- Python 3.11+
- Tesseract OCR (with `eng` and `mar` trained data)

### 2. Backend Setup
1. Navigate to the backend folder:
   ```bash
   cd core-backend
   ```
2. Copy `.env.example` to `.env` and fill in your API keys:
   ```bash
   cp ../.env.example .env
   ```
3. Run with uvicorn:
   ```bash
   pip install -r requirements.txt
   uvicorn app.main:app --reload
   ```

### 3. Frontend Setup
1. Navigate to the frontend:
   ```bash
   cd web-frontend
   ```
2. Install dependencies & launch:
   ```bash
   npm install
   npm run dev
   ```

### 4. Docker Launch
Compile and launch the entire enterprise microservices cluster:
```bash
docker-compose up --build
```
