
<div align="center">

# 🌿 BoloCare

### Healthcare That Speaks Your Language

**A multilingual, voice-first healthcare companion designed for elderly India.**

*Care begins with a conversation, not a complicated screen.*

![Release](https://img.shields.io/badge/Release-v2.1.0--rc.1-185b49?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Hackathon_Prototype-orange?style=for-the-badge)
![Languages](https://img.shields.io/badge/Languages-4-blue?style=for-the-badge)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)

[About](#-about-bolocare) •
[Features](#-key-features) •
[Architecture](#-system-architecture) •
[Installation](#-getting-started) •
[Demo](#-hackathon-demonstration) •
[Roadmap](#-future-roadmap)

---

**Making everyday healthcare more accessible, inclusive and independent.**

</div>

## 💡 The Inspiration

Imagine an elderly person who wants to know when to take their next medicine.

They open a healthcare application, only to encounter unfamiliar English instructions, small buttons, complicated menus and confusing medical terminology.

What should have been a simple question becomes a technological challenge.

For many elderly individuals in India, accessing digital healthcare is not just a medical challenge — it is also a challenge of language, accessibility and digital literacy.

**Why should someone need to understand technology to manage their own health?**

This question inspired BoloCare.

---

## 🎯 The Problem

Existing digital healthcare platforms often assume that users:

- Are comfortable reading and writing English.
- Can navigate complex mobile applications.
- Have good eyesight and motor coordination.
- Understand technical and medical terminology.
- Can independently manage digital health records.
- Are comfortable typing on smartphones.

These assumptions can exclude elderly individuals who need healthcare assistance the most.

Common challenges include:

- Remembering medication schedules.
- Recording blood pressure and blood glucose readings.
- Remembering medical appointments.
- Communicating health information to family members.
- Understanding healthcare interfaces in unfamiliar languages.
- Depending on caregivers for simple digital tasks.

BoloCare aims to bridge this accessibility gap.

---

## 🌿 About BoloCare

**BoloCare** is a multilingual, voice-first healthcare companion that enables elderly users to manage everyday healthcare activities through simple conversations.

Instead of navigating multiple menus, users can speak naturally in their preferred language, review what the application understood and confirm their intended action.

BoloCare connects these conversations to structured healthcare workflows, persistent health records and consent-based caregiver access.

### Our Vision

To create a future where accessing everyday healthcare is as simple as having a conversation.

### Our Mission

To empower elderly individuals with accessible, inclusive and responsible digital healthcare technology that respects their language, independence and dignity.

### Our Philosophy

> Technology should adapt to people, not force people to adapt to technology.

---

## 👥 Target Users

| User Group | How BoloCare Helps |
|---|---|
| Elderly individuals aged 60+ | Simplifies everyday healthcare management |
| Regional language speakers | Enables familiar-language interactions |
| Users with limited digital literacy | Reduces dependence on complex interfaces |
| Individuals managing chronic conditions | Helps organize routine health readings |
| Family members | Supports permission-based caregiver involvement |
| Caregivers | Provides authorized visibility into patient records |

---

## ✨ Key Features

### 🎙️ 1. Voice-First Healthcare Assistant

Voice interaction is the primary interface of BoloCare.

Users can ask questions such as:

- "When should I take my medicine?"
- "What is my medication schedule?"
- "My blood pressure is 120 over 80."

The application supports:

- Speech-to-text recognition.
- Transcript review.
- Explicit user confirmation.
- Structured intent recognition.
- Text-to-speech responses.
- Manual text input as a fallback.

Users remain in control of their actions.

### 🌐 2. Multilingual Accessibility

BoloCare supports core interactions in four languages:

| Language | Native Script |
|---|---|
| English | English |
| Hindi | हिंदी |
| Tamil | தமிழ் |
| Telugu | తెలుగు |

Users can select their preferred language and interact with the application using supported browser speech capabilities.

Some secondary interface controls remain in English in the current prototype.

### 💊 3. Medication Schedule Management

BoloCare helps users organize and retrieve their medication schedules.

Features include:

- Adding medication schedules.
- Viewing medication timings.
- Retrieving stored schedules through voice queries.
- Organizing daily medication routines.

Medication schedules are user-entered and explicitly marked as unverified.

BoloCare does not prescribe medicines or recommend dosage changes.

### ❤️ 4. Personal Health Journal

Users can record routine health measurements, including:

- Blood pressure.
- Blood glucose.

The workflow is designed around user confirmation:

1. The user speaks or enters a health reading.
2. BoloCare identifies the intended measurement.
3. The interpreted reading is displayed.
4. The user reviews and confirms it.
5. The reading is saved to the health journal.

Health records are stored persistently in PostgreSQL.

### 🔔 5. Healthcare Reminders

BoloCare allows users to create reminders for:

- Medication schedules.
- Doctor appointments.
- Routine healthcare activities.

The current prototype supports reminders while the application is open.

Reliable background notifications are part of the future roadmap.

### 👨‍👩‍👧 6. Caregiver Connectivity

BoloCare recognizes the importance of family involvement while respecting patient independence.

The caregiver module supports:

- Separate patient and caregiver accounts.
- Explicit patient consent.
- Permission-based sharing.
- Read-only caregiver access.
- Revocation of sharing permissions.

Patients remain in control of who can access their information.

### 🔐 7. Authentication and Privacy

The prototype includes:

- Patient and caregiver registration.
- Secure password hashing.
- Expiring authentication sessions.
- Role-based access restrictions.
- Patient-specific data isolation.
- Basic authentication rate limiting.
- Limited activity history.
- Revision-based protection against stale updates.

These mechanisms provide a foundation for future security hardening.

### 📱 8. Progressive Web Application

BoloCare includes Progressive Web App capabilities:

- Installable application shell on supported browsers.
- Responsive layouts.
- Web application manifest.
- Service worker.
- Public application asset caching.

Patient API responses are not cached by the service worker.

Healthcare workflows still require connectivity to the backend.

---

## 🎨 Saathi — The Elderly-First Experience

Version 2.1 introduces **Saathi**, a redesigned interface inspired by the warmth and familiarity of a personal companion.

Rather than presenting users with a conventional hospital dashboard, Saathi places conversation at the centre of the experience.

### Design Principles

| Principle | Implementation |
|---|---|
| Simplicity | Clear navigation and focused interactions |
| Accessibility | Large typography and touch targets |
| Familiarity | Warm colours and recognizable icons |
| Independence | Voice-first interaction |
| Safety | Explicit confirmation before important actions |
| Inclusivity | Multilingual core interactions |
| Flexibility | Manual input when voice recognition is unavailable |
| Comfort | Reduced-motion support |
| Responsiveness | Desktop and mobile-friendly layouts |

### Visual Identity

| Colour | Hex Code | Purpose |
|---|---|---|
| Forest Green | `#185B49` | Trust and reassurance |
| Warm Ivory | `#F7F3E9` | Comfortable background |
| Soft Terracotta | `#F9E3D9` | Warmth and human connection |
| Golden Sand | `#F7E9C6` | Familiarity and positivity |

The interface deliberately avoids unnecessary visual complexity, small controls and distracting animations.

---

## 🚀 What Makes BoloCare Different?

BoloCare is not simply another healthcare chatbot.

It combines conversational interaction with structured healthcare workflows, accessibility and patient-controlled information sharing.

| Conventional Healthcare Interfaces | BoloCare |
|---|---|
| Text-heavy navigation | Voice-first interaction |
| Complex dashboards | Elderly-first interface |
| English-dependent experiences | Four core languages |
| Multiple screens for routine tasks | Conversational access |
| Potentially unrestricted chatbot responses | Bounded intent processing |
| Caregiver-dependent navigation | Independent patient interaction |
| Limited patient control over sharing | Explicit consent and revocation |
| Generic interface design | Saathi accessibility-focused experience |

### Core Innovation

BoloCare combines five important principles:

1. **Voice-first computing**
2. **Regional language accessibility**
3. **Elderly-centred human-computer interaction**
4. **Structured and responsible healthcare assistance**
5. **Consent-driven caregiver collaboration**

The innovation lies in integrating these principles into a functional, deployable prototype.

---

## 🧠 How BoloCare Works

```mermaid
flowchart TD
    A[User speaks or types] --> B[Speech recognition or manual input]
    B --> C[Display interpreted request]
    C --> D{User confirms?}
    D -->|No| E[Correct or retry]
    E --> B
    D -->|Yes| F[Structured intent recognition]
    F --> G{Identify healthcare task}
    G --> H[Medication schedule]
    G --> I[Health reading]
    G --> J[Reminder]
    G --> K[Safety guidance]
    H --> L[Retrieve stored information]
    I --> M[Review and save reading]
    J --> N[Manage reminder]
    L --> O[Display response]
    M --> O
    N --> O
    K --> O
    O --> P[Optional spoken response]
```

The current implementation uses deterministic multilingual intent matching rather than an unrestricted generative AI model.

This design choice reduces the risk of fabricated medical responses and makes supported workflows more predictable.

---

## 💬 Example User Journey

### Scenario: An elderly patient managing their daily routine

**BoloCare:**

> Namaste! How can I help you today?

**User:**

> When is my medicine?

BoloCare retrieves the patient's stored medication schedule and displays the available information.

---

**User:**

> My blood pressure is 120 over 80.

BoloCare identifies the measurement and displays it for confirmation.

| Measurement | Value |
|---|---|
| Systolic | 120 mmHg |
| Diastolic | 80 mmHg |

The user reviews and saves the reading.

---

The patient can then create a reminder through the reminder interface and optionally share their records with an authorized caregiver.

These examples demonstrate application workflows, not medical advice or clinical assessment.

---

## 🏗️ System Architecture

BoloCare uses a containerized, three-service architecture that separates the presentation layer, application logic and persistent storage.

```mermaid
flowchart TB
    subgraph Users
        P[Patient]
        C[Caregiver]
    end

    subgraph Presentation
        UI[Saathi Frontend]
        VOICE[Web Speech API]
        INTENT[Multilingual Intent Engine]
        PWA[Progressive Web App]
    end

    subgraph Application
        NGINX[Nginx Reverse Proxy]
        API[FastAPI Backend]
        AUTH[Authentication and Authorization]
        SHARE[Caregiver Sharing]
        STATE[Patient State Management]
        AUDIT[Activity History]
    end

    subgraph Storage
        DB[(PostgreSQL Database)]
    end

    P --> UI
    C --> UI
    UI <--> VOICE
    UI <--> INTENT
    UI <--> PWA
    UI --> NGINX
    NGINX --> API
    API --> AUTH
    API --> SHARE
    API --> STATE
    API --> AUDIT
    AUTH --> DB
    SHARE --> DB
    STATE --> DB
    AUDIT --> DB
```

### Architecture Highlights

- Separation of frontend and backend responsibilities.
- REST-based API communication.
- Persistent PostgreSQL storage.
- Patient-specific data access.
- Role-based authorization.
- Containerized deployment.
- Modular foundation for future development.

---

## 🛠️ Technology Stack

### Frontend

![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)

### Backend

![Python](https://img.shields.io/badge/Python_3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)

### Database

![PostgreSQL](https://img.shields.io/badge/PostgreSQL_16-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)

### Infrastructure

![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Nginx](https://img.shields.io/badge/Nginx-009639?style=for-the-badge&logo=nginx&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)

| Layer | Technology |
|---|---|
| User Interface | HTML5, CSS3, Vanilla JavaScript |
| Speech Recognition | Web Speech API |
| Speech Synthesis | Browser Text-to-Speech |
| Intent Recognition | Multilingual Pattern Matching |
| Backend | Python 3.12 and FastAPI |
| Database | PostgreSQL 16 |
| Reverse Proxy | Nginx |
| Deployment | Docker Compose |
| PWA | Service Worker and Web Manifest |
| Testing | Python API Smoke Tests |
| Version Control | Git and GitHub |

---

## 📂 Project Structure

```text
BoloCare/
│
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── tests/
│   └── smoke.py
│
├── index.html
├── style.css
├── app.js
├── sw.js
├── manifest.webmanifest
├── icon.svg
├── nginx.conf
├── Dockerfile
├── compose.yaml
├── .dockerignore
├── .gitignore
├── .gitattributes
└── README.md
```

---

## ⚙️ Getting Started

### Prerequisites

Ensure the following are installed:

- Git
- Docker Desktop or Docker Engine
- Docker Compose v2
- Google Chrome or Microsoft Edge
- Python 3 for optional testing

### Step 1: Clone the Repository

```bash
git clone https://github.com/Deepak392/BoloCare---Voice-first-healthcare-companion.git
```

### Step 2: Navigate to the Project

```bash
cd BoloCare---Voice-first-healthcare-companion
```

### Step 3: Build and Run

```bash
docker compose up --build -d
```

### Step 4: Verify Containers

```bash
docker compose ps
```

The application consists of three services:

| Service | Responsibility |
|---|---|
| bolocare | Frontend and Nginx |
| api | FastAPI backend |
| db | PostgreSQL database |

### Step 5: Access the Application

| Resource | URL |
|---|---|
| BoloCare Application | http://localhost:8081 |
| Swagger API Documentation | http://localhost:8081/api/docs |
| API Health Check | http://localhost:8081/api/health |

The actual port depends on the configuration in `compose.yaml`.

### Step 6: Start Using BoloCare

1. Register a fictional patient account.
2. Select your preferred language.
3. Allow microphone permissions.
4. Add a demonstration medication schedule.
5. Start interacting with BoloCare.

### Stop the Application

```bash
docker compose down
```

The database volume is preserved when using this command.

Avoid using `docker compose down -v` unless you intend to delete stored demonstration data.

---

## 🔌 API Documentation

BoloCare provides REST API endpoints for account management, patient records and caregiver access.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/health` | Application health check |
| POST | `/api/register` | Register an account |
| POST | `/api/login` | Authenticate a user |
| POST | `/api/logout` | End a session |
| GET | `/api/state` | Retrieve patient state |
| PUT | `/api/state` | Update patient state |
| POST | `/api/share` | Grant caregiver access |
| GET | `/api/shared` | Retrieve authorized shared records |
| GET | `/api/audit` | Retrieve patient activity history |

Interactive API documentation is available through Swagger UI:

```text
http://localhost:8081/api/docs
```

---

## 🧪 Testing and Validation

The project includes automated API smoke tests.

```bash
python tests/smoke.py
```

Ensure the test script uses the same port as the running application.

Run tests against a disposable demonstration database.

### Testing Scope

- API availability.
- User registration.
- Authentication.
- Session management.
- Patient data isolation.
- Role-based access.
- Caregiver permissions.
- Sharing revocation.
- Revision conflict handling.
- Logout.
- Activity history access.

### Usability Evaluation

Future user evaluation will focus on:

- Independent task completion.
- Ease of voice interaction.
- Speech recognition accuracy.
- Regional accent handling.
- Background noise.
- Code-switching between languages.
- Accessibility for elderly users.
- Mobile responsiveness.
- Caregiver permission comprehension.

Clinical validation and formal accessibility certification have not yet been completed.

---

## 🎬 Hackathon Demonstration

### 90-Second Demo Plan

| Duration | Demonstration |
|---|---|
| 0–15 seconds | Introduce the problem and Saathi dashboard |
| 15–30 seconds | Demonstrate language selection and voice interaction |
| 30–45 seconds | Retrieve a stored medication schedule |
| 45–60 seconds | Record and confirm a blood pressure reading |
| 60–75 seconds | Create a healthcare reminder |
| 75–90 seconds | Demonstrate caregiver sharing and revocation |

### The Demonstration Story

An elderly patient signs in to BoloCare, selects their preferred language and asks about their medication schedule.

They then record their blood pressure using their voice, confirm the reading and save it.

Finally, they create a reminder and authorize a trusted family member to access their records.

This demonstrates how everyday healthcare activities can be simplified through accessible technology.

---

## 🛡️ Responsible Healthcare and Safety

Healthcare technology must prioritize safety, privacy and user trust.

BoloCare follows a bounded-assistance approach.

### What BoloCare Does

- Retrieves stored healthcare information.
- Helps organize medication schedules.
- Records user-provided health measurements.
- Supports reminders.
- Facilitates authorized caregiver access.
- Provides basic emergency guidance for selected urgent phrases.

### What BoloCare Does Not Do

- Diagnose medical conditions.
- Prescribe medications.
- Recommend dosage changes.
- Replace healthcare professionals.
- Guarantee emergency detection.
- Provide clinically validated treatment recommendations.

### Privacy Principles

- Patient-controlled sharing.
- Explicit consent.
- Separate user accounts.
- Access revocation.
- Password hashing.
- Patient-specific data isolation.
- No patient API response caching by the service worker.

Browser speech recognition may rely on external services and is not guaranteed to operate privately on-device.

> **Important:** BoloCare is a hackathon prototype, not a clinically validated medical device or production healthcare system. Use fictional patient data only. Real-world deployment requires additional security, privacy, regulatory and clinical validation.

---

## 🌍 Social Impact

BoloCare addresses the intersection of healthcare accessibility, digital inclusion and elderly independence.

### Intended Impact

| Stakeholder | Potential Benefit |
|---|---|
| Elderly individuals | Greater independence in everyday healthcare tasks |
| Family members | Improved coordination and authorized visibility |
| Caregivers | Easier access to shared routine information |
| Regional language speakers | Reduced language barriers |
| Digitally underserved communities | More approachable healthcare technology |

These are intended outcomes that require validation through real-world user studies.

### United Nations Sustainable Development Goals

#### SDG 3 — Good Health and Well-being

Supporting accessible healthcare routines and personal health awareness.

#### SDG 10 — Reduced Inequalities

Reducing barriers associated with age, language and digital literacy.

BoloCare aims to contribute towards a more inclusive digital healthcare ecosystem.

---

## 📈 Scalability and Future Potential

The current prototype provides a foundation for future expansion.

Potential applications include:

- Home healthcare assistance.
- Elderly care communities.
- Assisted living facilities.
- Community healthcare initiatives.
- Rural healthcare accessibility.
- Family-based healthcare coordination.
- Integration with healthcare providers.

The modular architecture allows individual components to evolve without requiring a complete redesign of the application.

---

## 🗺️ Future Roadmap

### Phase 1 — Foundation

- [x] Voice-first interface
- [x] Multilingual core interactions
- [x] Medication schedule management
- [x] Health journal
- [x] Healthcare reminders
- [x] Patient authentication
- [x] Caregiver authentication
- [x] Persistent database
- [x] Docker deployment

### Phase 2 — Saathi Experience

- [x] Elderly-first interface redesign
- [x] Accessible typography
- [x] Large interaction controls
- [x] Conversation starters
- [x] Responsive layouts
- [x] Progressive Web App foundation
- [x] Consent-based caregiver access

### Phase 3 — Enhanced Intelligence

- [ ] Advanced multilingual intent understanding
- [ ] Responsible LLM integration
- [ ] Regional accent optimization
- [ ] Code-switching recognition
- [ ] Noise-resistant speech recognition
- [ ] Personalized conversational assistance
- [ ] Full interface localization

### Phase 4 — Healthcare Integration

- [ ] Clinician-verified medication schedules
- [ ] Prescription digitization
- [ ] Reliable background notifications
- [ ] Wearable device integration
- [ ] Healthcare provider connectivity
- [ ] Advanced health record management

### Phase 5 — Real-World Readiness

- [ ] Elderly-user usability studies
- [ ] Clinical safety validation
- [ ] Security penetration testing
- [ ] Encryption and secret management
- [ ] Comprehensive audit logging
- [ ] Privacy and regulatory review
- [ ] Supervised pilot deployment

---

## 📊 Current Project Status

| Component | Status |
|---|---|
| Functional Prototype | Implemented |
| Frontend | Implemented |
| Backend | Implemented |
| PostgreSQL Database | Implemented |
| Voice Interaction | Implemented |
| Multilingual Core Interface | Implemented |
| Caregiver Sharing | Implemented |
| Docker Deployment | Implemented |
| Saathi Redesign | Implemented |
| Advanced AI Integration | Planned |
| Clinical Validation | Planned |
| Production Deployment | Planned |

**Current Version:** `v2.1.0-rc.1`

**Development Stage:** Hackathon Release Candidate

---

## 🏆 Why BoloCare?

BoloCare represents more than a technical solution.

It represents an approach to building technology around people who are frequently overlooked by conventional digital experiences.

Its value comes from combining:

- A meaningful real-world problem.
- Inclusive human-centred design.
- Regional language accessibility.
- Voice-first interaction.
- Functional healthcare workflows.
- Responsible medical boundaries.
- Patient-controlled caregiver collaboration.
- Reproducible technical deployment.

The goal is not to make healthcare technology more complicated.

**The goal is to make healthcare technology more human.**

---

## 👨‍💻 Developer

**Deepak Patro**

Developer of BoloCare — Voice-first Healthcare Companion.

[![GitHub](https://img.shields.io/badge/GitHub-Deepak392-181717?style=for-the-badge&logo=github)](https://github.com/Deepak392)

---

## 🤝 Contributions

Suggestions, feedback and ideas related to accessibility, multilingual computing, healthcare technology and elderly-centred design are welcome.

For major changes, please open an issue to discuss the proposed improvement.

---

## 🙏 Acknowledgements

BoloCare is inspired by elderly individuals, caregivers and families who navigate the challenges of everyday healthcare.

The project also acknowledges the open-source technologies and developer communities that make accessible innovation possible.

---

<div align="center">

## 🌿 BoloCare

### Listen. Understand. Assist. Empower.

**Built for people. Designed with empathy. Powered by technology.**

*Because healthcare should speak your language.*

---

⭐ If you believe in accessible and inclusive healthcare technology, consider starring this repository.

[View Repository](https://github.com/Deepak392/BoloCare---Voice-first-healthcare-companion) • [View Release](https://github.com/Deepak392/BoloCare---Voice-first-healthcare-companion/tree/v2.1.0-rc.1)

</div>
