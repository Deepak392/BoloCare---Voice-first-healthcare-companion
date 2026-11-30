BoloCare — Healthcare that speaks your language
A voice-first, multilingual healthcare companion for elderly people in India.
Care begins with a conversation. Not a complicated screen.

   
Problem · Solution · Demo · Architecture · Run locally · Safety
The problem
For many older adults, managing everyday healthcare means remembering medication schedules, tracking blood pressure or glucose, attending appointments and coordinating with family. Digital tools can make these tasks harder when they assume fluent English, precise typing, good eyesight or confidence navigating complex interfaces.

Consider an older adult who wants to ask when their next medicine is due. They should not need to navigate several menus or learn a new interface to get that information.

What if managing everyday healthcare were as simple as speaking a familiar language?
Our solution
BoloCare turns common healthcare tasks into simple conversations. Users can speak or type a request, review what the application understood, and explicitly confirm the action. A structured intent engine connects the request to stored schedules, health readings and reminders rather than inventing medical answers.

The Saathi interface is designed around a prominent microphone, warm colours, readable typography, large touch targets and clear navigation. Family members can participate through consent-based caregiver access without taking away the patient's control.
Who it is for
- Older adults, particularly people aged 60+ who prefer speaking to typing.
- People who are more comfortable using Indian regional languages than English.
- Family caregivers who need permission-based visibility into a loved one's routine.
What makes BoloCare different?
Design challenge	BoloCare's approach
Language barriers	English, Hindi, Tamil and Telugu core interactions
Complex interfaces	Voice-centred dashboard with suggested questions and typed fallback
Speech recognition mistakes	Review and confirm the transcript before processing
Unsafe medical AI responses	Bounded, rule-based intents and stored schedule lookup
Fragmented daily routines	Medication schedules, health readings and reminders in one place
Caregiver dependence	Separate accounts and patient-controlled sharing
Limited connectivity	Installable PWA shell where supported; clinical workflows still require connectivity


Features implemented
Feature	Prototype capability
Voice interaction	Browser speech recognition and text-to-speech, subject to browser and language support
Multilingual UI	Four languages for core prompts and interactions; some secondary controls remain in English
Medication schedules	Add and retrieve user-entered schedules; explicitly marked unverified
Health journal	Capture blood pressure and glucose readings, confirm and save
Reminders	Schedule medicine or appointment reminders while the application is open
Caregiver access	Separate caregiver account, explicit sharing grant, read-only view and revocation
Persistence	PostgreSQL-backed patient state with revision checks to prevent stale updates
Account protection	Password hashing, expiring bearer sessions and basic authentication throttling
Activity history	Limited patient-visible audit events for state updates and sharing grants
Accessibility	Large controls, keyboard focus, responsive layout and reduced-motion support


Judge demo: 90 seconds
Use fictional accounts and readings only.
Time	Demonstration
0–15 sec	Register or sign in as a patient; introduce the Saathi dashboard and language selector.
15–35 sec	Add a fictional medication schedule, ask about medicines and confirm the transcript.
35–55 sec	Say or type My blood pressure is 120/80, confirm the request, then save the reading.
55–70 sec	Create a future reminder using the reminder form.
70–90 sec	Demonstrate consent-based caregiver sharing using a second account, then revoke access.


For a live demonstration, prepare both accounts beforehand and check microphone permissions. If speech recognition is unavailable, use the typed input to demonstrate the same workflow.
Example conversation
User: When is my medicine?

BoloCare: Displays the stored medication schedule and can read the response aloud.

User: My blood pressure is 120/80.

BoloCare: Displays the interpreted reading for review. The user chooses whether to save it.

These are illustrative interactions, not a clinical assessment or prescription.
Architecture
```mermaid
flowchart TD
    U[Patient] --> UI[Saathi web interface / PWA]
    UI --> S[Browser speech recognition and synthesis]
    S --> C[Transcript review and confirmation]
    UI --> C
    C --> I[Rule-based intent engine]
    I --> UI
    UI --> N[Nginx reverse proxy]
    G[Caregiver] --> UI
    N --> A[FastAPI REST API]
    A --> P[Authentication and access checks]
    P --> D[(PostgreSQL)]
```
The browser handles voice interaction and intent matching. FastAPI manages accounts, sessions, patient state and sharing permissions. PostgreSQL stores persistent data. Nginx serves the frontend and proxies API requests. Docker Compose orchestrates the three services.
Technology stack
Layer	Technology
Frontend	HTML5, CSS3, vanilla JavaScript
Voice	Web Speech API
Intent understanding	Deterministic multilingual pattern matching
Backend	Python 3.12, FastAPI
Database	PostgreSQL 16
Web server	Nginx
Deployment	Docker Compose
Progressive web app	Web app manifest and service worker
Testing	Python API smoke test


Repository structure
.
├── index.html                 # Saathi interface
├── style.css                  # Responsive accessible styling
├── app.js                     # Voice, intents and application workflows
├── sw.js                      # Public app shell cache
├── manifest.webmanifest       # PWA metadata
├── icon.svg                   # Application icon
├── nginx.conf                 # Frontend server and API proxy
├── Dockerfile                 # Frontend container
├── compose.yaml               # Service orchestration
├── backend/
│   ├── main.py                # API, persistence and access control
│   ├── requirements.txt
│   └── Dockerfile
├── tests/
│   └── smoke.py               # API smoke checks
└── README.md
Run locally
Prerequisites
Docker Desktop or Docker Engine with Compose v2; a modern browser (Chrome or Edge recommended for voice testing); Git; Python 3 for optional smoke tests.
git clone https://github.com/Deepak392/BoloCare---Voice-first-healthcare-companion.git
cd BoloCare---Voice-first-healthcare-companion
docker compose up --build -d
docker compose ps
The current local setup uses port 8081. Check compose.yaml for the actual published port; older releases use 8080.
Resource	URL
Application	http://localhost:8081
Interactive API docs	http://localhost:8081/api/docs
API health	http://localhost:8081/api/health


Register a fictional patient account to begin. Allow microphone access when prompted. If the port is occupied, stop the older deployment or change the host port in compose.yaml (keep the localhost binding).

To stop the application while preserving its database volume:
docker compose down
Do not use docker compose down -v unless you intend to delete the database. Changing the Compose project name or directory can create a separate volume.
API and testing
Method	Endpoint	Purpose
GET	/api/health	Service health
POST	/api/register, /api/login, /api/logout	Account and session management
GET / PUT	/api/state	Retrieve or update patient state
POST	/api/share	Grant caregiver access
GET	/api/shared	Retrieve authorized shared records
GET	/api/audit	Patient activity history


Run the smoke test against a disposable demo database. If BASE in tests/smoke.py still points to port 8080, change it to the actual local port first.
python tests/smoke.py
The supplied test covers health, authentication, role restrictions, revision conflicts, caregiver sharing and revocation, logout and account isolation. Docker startup and release publication have been reported successful by the project owner; independent clinical, accessibility and cross-device validation are not claimed.
Privacy and medical safety
BoloCare is designed to assist with routines, not replace clinicians.
- It does not diagnose conditions, prescribe medication or recommend dosage changes.
- Medication schedules are user-entered and unverified; consult the actual prescription and clinician.
- Selected urgent phrases trigger basic emergency guidance, not comprehensive emergency detection. In India, call 112 for an emergency.
- Patient sharing requires consent and a caregiver grant; access can be revoked.
- The service worker caches public assets only, not patient API responses.
- Browser speech recognition may use external services; it is not guaranteed to operate offline or privately on-device.
Use fictional data only. This is a local hackathon prototype, not a production healthcare system or clinically validated medical device. Public deployment requires HTTPS, hardened authentication, secure secret management, encryption at rest, comprehensive audit and privacy review. The default database password is for local demonstration only.
Impact and evaluation
BoloCare aims to improve independent access to everyday health routines and reduce avoidable caregiver coordination. These are intended outcomes, not measured results.

A pilot with consenting older adults should evaluate task completion without assistance, transcript correction frequency by language, time to complete routine tasks, reminder reliability and caregiver access comprehension. Testing should include varied accents, background noise, code-switching and low-cost mobile devices.

The project aligns with the goals of SDG 3 — Good Health and Well-being and SDG 10 — Reduced Inequalities through its focus on accessible healthcare interactions.
Roadmap
Stage	Focus
Current: v2.1 Saathi	Voice-first UI, four core languages, persistent records, consent-based sharing
Next	Full localization, usability testing, stronger accent and code-switching support
Future	Clinician-verified schedules, reliable background reminders and richer intent understanding with safety guardrails
Before real-world deployment	Security hardening, privacy and regulatory review, clinical validation and supervised pilot


Project status
Hackathon release candidate — v2.1.0-rc.1

Source repository · Version tag
BoloCare — Because access to everyday healthcare should not depend on how well someone can use technology.
