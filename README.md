# BoloCare v1.0 MVP (local demonstration)

Requires Docker Engine and Compose v2. Run `docker compose up --build` from this directory and visit http://localhost:8080. Chrome or Edge recommended. Create a patient account with a fictional email and password of at least 12 characters. Create a separate caregiver account, sign back into the patient account, enable consent and grant access using the caregiver email. Sign in as caregiver to read shared records. Disable consent to revoke all grants. Refresh caregiver view to reflect revocation.

Enter a fictional medication name and time, or ask about medicines. Entries are unverified, not prescriptions. Try `My BP is 120/80`, confirm and save, then sign out and back in to check persistence. Set a reminder while the app is open. API docs: http://localhost:8080/api/docs.

This is a local MVP, not a production medical device. No real patient data. Browser speech may send audio to a browser provider. No LLM, clinician verification, background notifications, email verification, password recovery, rate limiting, TLS, encrypted database, audit trail or clinical validation. Auth uses expiring opaque bearer tokens in memory, hashed in the database; passwords use salted scrypt. State is per patient but JSONB snapshots can overwrite concurrent edits. Existing v0.2 demo data is not migrated. Use a fresh Compose project. Only localhost is exposed. Default DB credentials are for local demo only. Docker runtime not tested in authoring environment.

Stop with `docker compose down`; data persists. `docker compose down -v` permanently deletes the database. Do not expose this service publicly.
