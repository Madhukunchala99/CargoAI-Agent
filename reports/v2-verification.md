# Cargo AI 2.0 verification

## Executed checks
- Python test suite: **39 passed** (8.27 s; one harmless pytest class collection warning).
- Python package consistency: pip check reported no broken requirements.
- Frontend: TypeScript and Vite production build completed; Vite warned about bundle size and a shared static/dynamic Firebase import.
- Browser smoke: isolated test backend and explicit mock Firebase adapter, desktop 1440×900 and mobile 390×844. Navigation, dashboard charts, informal shipment query, report rendering and mobile horizontal viewport fit verified. Included screenshots use test-only identity and model output, not live credentials or a live Gemini response.
- Source knowledge index: 218 chunks, 3072 dimensions, manifest fingerprint matches supplied knowledge files and database metadata.

## Reproducing tests
Run `python -m pytest -q` from the project root after setup. Run `npm run build` in frontend.
For optional isolated UI testing, install Playwright separately (`pip install playwright; python -m playwright install chromium`), start `python -m uvicorn browser_server:app --app-dir tests --port 8100` from the root, then run `npx vite --config test-only/vite.config.mjs` from frontend. Run `python tests/browser_smoke.py` from root. All mock components are test-only and never used by the normal application. Do not deploy the test harness.

## Not verified in this environment
Live Firebase sign-in/verification, actual MySQL migration on your Windows installation, actual Gemini and LangSmith requests, Docker infrastructure, and external RSS connectivity require your configured services. The application does not promise a fixed response duration or offer live carrier telemetry. The supplied business records and risk scores describe a synthetic dataset snapshot.
