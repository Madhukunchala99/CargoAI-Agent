# Cargo AI 2.0 — Supply Chain Intelligence

A Firebase-authenticated supply-chain decision-support application. React + TypeScript and FastAPI; MySQL operational storage, Gemini via LangChain, dependency-aware LangGraph orchestration, FAISS policy retrieval, optional LangSmith tracing. All supplied operational records are a **synthetic snapshot at 2026-12-08**, not live tracking. Planner decisions are simulated; the application never books freight, releases goods or makes payments.

check it out: https://cargo-ai-agent.vercel.app/
https://cargo-ai-agent.vercel.app

## Upgrade your existing working Windows installation (recommended)

1. Extract this ZIP into a **new folder**, e.g. `Cargo_AI_2_Complete\Cargo-AI`. Keep the original project and the database backup.
2. From your original `Cargo-AI` folder, copy **locally only**:
   - root `.env` to the new root `.env`;
   - `frontend/.env.local` to the new frontend folder;
   - **`data/processed/checkpoints.sqlite`** if it exists (stop the original backend first). Required for resuming old pending/interrupted graph workflows. Existing database reports and approvals remain in MySQL even if this file is absent; pending approvals without a matching checkpoint cannot be reviewed.
   Do not upload these secret/runtime files or place the Firebase Admin key in the source tree. Keep the same Firebase project, MySQL database name and credentials. Remove the obsolete REVIEWER_TOKEN setting (ignored). Existing employee roles remain; old viewer users are blocked, not deleted.
3. Ensure MySQL is running and the existing database has a backup. No dataset reimport or rebuild of the included matching knowledge index is needed. Verify the new .env includes the settings in .env.example, especially FIREBASE_PROJECT_ID and GOOGLE_APPLICATION_CREDENTIALS. Use your working Gemini model name and key. The supplied FAISS index uses `models/gemini-embedding-001`; do not change that embedding model unless you rebuild the index.
4. Open the **inner Cargo-AI folder** in VS Code. In PowerShell:
   ```powershell
   powershell -ExecutionPolicy Bypass -File .\setup-local.ps1
   ```
   This creates a Python 3.12 environment, installs dependencies, applies the additive migration, checks dependencies, installs frontend packages and builds the frontend. The migration does not delete populated business data or user/history/approval records.
5. With any old server stopped, run:
   ```powershell
   powershell -ExecutionPolicy Bypass -File .\run-local.ps1
   ```
   Open **http://localhost:5173**. Sign in with your existing verified Firebase account. Use Ctrl+C in the PowerShell terminal to stop the dev server; the backend launched by the script is also stopped.

### Manual run (if preferred)
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r backend/requirements.txt
python -m scripts.setup_database
python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000
```
In another terminal at the project root:
```powershell
cd frontend
npm ci
npm run dev -- --host 127.0.0.1 --port 5173 --strictPort
```
Node 22.15+ (or Node 24 LTS) is recommended. If npm reports an unsupported engine, update Node rather than changing dependencies blindly. Run setup again only when dependencies or schema change. No old patch scripts should be executed.

## Fresh installation (new database only)

Install Python 3.12, Node 22.15+, MySQL 8 and VS Code. Create an empty `cargo_ai` database and a dedicated application user with schema migration and table DML permission **only for this database**. Example in MySQL, substitute a private password:
```sql
CREATE DATABASE IF NOT EXISTS cargo_ai CHARACTER SET utf8mb4;
CREATE USER 'cargo_user'@'localhost' IDENTIFIED BY 'YOUR_PRIVATE_PASSWORD';
GRANT ALL PRIVILEGES ON cargo_ai.* TO 'cargo_user'@'localhost';
```
Create `.env` from `.env.example` and `frontend/.env.local` from `frontend/.env.example`. Use the Firebase Console to enable Google and/or Email/Password sign-in, authorize your app domain, and obtain the web configuration. Download Admin service-account JSON into a private directory outside the project. Set GOOGLE_APPLICATION_CREDENTIALS to its absolute path and FIREBASE_PROJECT_ID to the same project. Set BOOTSTRAP_ADMIN_EMAIL to the chosen first admin's verified email **on a fresh DB only**; sign in with that account, then clear this environment variable and restart. Enable email verification for password users (verification screen provided). Set Gemini key; LangSmith tracing is optional. If tracing is enabled, tool inputs and operational evidence may be transmitted to LangSmith; configure appropriate access and retention. 
Run the setup and run scripts above. Empty database setup imports all 14 data tables. Partial data is rejected rather than overwritten. Existing populated databases are preserved.

## Employee access and approvals

- **Admin:** manage users, role audit, invitation emails, recent application login activity, access-session termination, investigations and independent reviews.
- **Manager:** investigations and independent reviews; no user-management access.
- **Analyst:** investigations and simulated approval requests; no approval decision permission.
- **Blocked (legacy database value viewer):** cannot enter workspace. Existing records remain intact.
- Admin authorizes an employee's email under User Management → Employee access. Employee signs in with a verified matching email. This records an invitation, not an email delivery. For password-based employees, create their Firebase account in the Firebase Console; they can use the reset flow to set a password, then verify email. Google sign-in can create a Firebase identity but without invitation it cannot access Cargo AI. No public registration UI.
- Access sessions are separate from persistent history. Logout/expiry/revocation end app sessions; ending sessions does not disable a still-authorized Firebase identity. To prevent future entry set role to Blocked, or disable that Firebase account. Admin's own role is protected, and role changes are audited.
- Activity shows authenticated application sessions and last request time, not all Firebase authentication failures or guaranteed live presence.
- A manager/admin cannot approve their own proposal, and the approver cannot see the requester's private conversation. Review queue shares candidate fields only. No pending request without evidence/shortlist checks.
- Delete chat is soft deletion; audit/approval records are preserved. Unfinished chats cannot be deleted. Archive, pin, rename, and search are available.

## Interfaces and analysis

- Assistant understands natural questions using Gemini semantic routing; asks clarifying questions and answers non-logistics topics normally. Every operational response uses factual tools and evidence. Multi-shipment investigations use deterministic ranking and required evidence collection. Activity events show real workflow stages and tool timing; complete Markdown appears after the report node, not simulated token streaming. Auto-follow pauses when you scroll up.
- Dashboard charts, KPI drill-down, shipment filters, and workbook export. Intelligence exposes historical inventory, carriers, disruptions and budgets. Scenario planner applies hypothetical budget/slot constraints using the same deterministic prioritization tool; it does not submit requests.
- Reports can be copied, saved as Markdown, or printed / saved as PDF through the browser's print dialog. Shipment workbook is real XLSX. No fake live data or fabricated risk probabilities. External market RSS headlines are optional: set MARKET_RSS_FEEDS to trusted public RSS URLs, separated by commas. Refresh cache is 15 minutes; unavailable sources are explicitly reported. Market headlines never change snapshot facts or automatically trigger actions.
- Dark/light theme and responsive navigation; account and role are bottom left. System uses a simulated classroom dataset and labels historical stock, quotes and tracking limitations.

Try:
- `why shipment delay of shp0017`
- `Compare the top 5 highest-risk shipments with customer impact, inventory, mitigation costs and hub budget.`
- `Investigate SHP0017 and submit an eligible mitigation recommendation for simulated planner approval.`
- `What is the difference between machine learning and deep learning?`
- `Why is the shipment delayed?` (without context, should prompt for shipment ID)

## Deployment

Docker Compose is supplied for a self-contained deployment with new MySQL persistent volume, backend, and Nginx proxy. It does **not** automatically migrate your Windows database to Docker. For a deployment intended to retain existing data, export the database and checkpoint locally and restore to the chosen environment before first use. Ensure .env and frontend/.env.local are configured as above; the frontend build includes only public Firebase WEB config, and Admin credentials are mounted read-only. Run:
```bash
docker compose up --build -d
```
The backend runs the non-destructive migration on startup. The frontend binds localhost:5173. For Internet deployment put a TLS reverse proxy in front of it, configure Firebase authorized domains and FRONTEND_ORIGIN, use managed secrets, persistent backups and private network access for MySQL. Do not expose port 3306 or Admin credentials. The graph uses a local SQLite checkpoint and process-local locks, so run **one backend worker/replica**. Multi-worker deployment requires shared checkpointing and distributed locking, not included. Deployable configuration is supplied; no external deployment has been performed.

## Verification and limitations

Run `python -m pytest -q` from root after dependency install and `npm run build` inside frontend. Tests use isolated SQLite, scripted Gemini responses and explicit auth/policy fixtures; no production authentication bypass. See reports/v2-verification.md. Live Gemini quota, Firebase credentials, MySQL data/permissions and deployment must be tested in your environment. Response latency depends on Gemini availability and evidence scope. No promised fixed speed. The included index matches the provided data and model; only rebuild if data/model changes: `python scripts/build_knowledge_index.py` (free tier pacing included). 
Not included: real-time GPS/booking integrations, trained predictive ML, global maps without reliable coordinates, voice or arbitrary file uploads, automatic email invitations, or background market alerts. These require separate trustworthy data/services and security review.

## Layout
```
Cargo-AI/
  backend/app/             API, auth, permissions, graph, tools, analytics, RAG
  data/raw/                original 14 datasets + dictionary + knowledge docs
  data/processed/          processed data (checkpoint created at runtime)
  database/                original schema/views/reference SQL
  knowledge_base/          validated persistent FAISS index
  frontend/src/            React application, design system, authentication
  scripts/                 setup, migration, import/index utilities
  tests/                   offline workflow and security tests
  docs/                    project requirements and technical references
  reports/                 verification and data reconciliation
```
Obsolete source patch scripts have been removed from this distribution; do not rerun them from the original project. Database schema.sql is a V1 reference; use scripts.setup_database for V2. The original import command is for intentional data replacement only, not upgrading.
