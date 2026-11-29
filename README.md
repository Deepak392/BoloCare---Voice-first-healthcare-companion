# BoloCare v2.0 release candidate (local demo)
Run `docker compose up --build` from this directory and open http://localhost:8080. API docs: /api/docs. Stop with `docker compose down`. Run `python tests/smoke.py` against a disposable running database. Use fictional data only.

## Changes from v1.1
- Database-backed authentication throttling (20 attempts per minute per API peer; behind Nginx this is shared across clients).
- Patient-only activity history for state changes and sharing grants, with no reading values in audit events.
- PWA manifest, public shell offline fallback, improved keyboard focus and emergency guidance for selected phrases.
- Additional smoke checks for account isolation. Existing revision checks and consent controls retained.

## Boundaries
Not a production or clinical release. No LLM, clinician verification, background push, full offline workflows, normalized clinical schema, HTTPS, encrypted database, comprehensive audit trail or clinical validation. Browser speech may use external services. No real patient data. Reminders only while open. PWA installation depends on browser. Default database password is local-demo-only. Existing v1.1 schema is extended at startup; back up before upgrading and explicitly reuse the previous Compose project name if retaining its volume. No migration from older demo schemas. Docker runtime and browser tests have not been run here. Authentication throttling is coarse and not suitable for public deployment.
