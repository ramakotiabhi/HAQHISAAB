# HAQHISAAB
### Your Ration. Your Rights. Your Record.
**India's Voice-First Ration Accountability Companion**  
*Speak in your language. Understand your ration rights. Record what happened. Know what to do next.*

🔗 **Live Prototype:** [https://haqhisaab.onrender.com](https://haqhisaab.onrender.com)  
💻 **GitHub Repository:** [https://github.com/ramakotiabhi/HAQHISAAB](https://github.com/ramakotiabhi/HAQHISAAB)

---

## Overview

**HAQHISAAB** is an independent, voice-first public-service technology prototype designed to help beneficiaries understand and document issues related to India's Public Distribution System (PDS).

It brings together multilingual voice interaction, conversational intelligence, beneficiary-owned transaction records, issue identification, and evidence-supported grievance preparation.

Our vision is to make ration-related information and accountability accessible to every beneficiary — regardless of their language, literacy level, location, or ability to navigate complicated digital systems.

HAQHISAAB is designed for India, not for a single state. It aims to support different PDS rules, languages, operational realities, and beneficiary experiences across India's States and Union Territories.

> **Disclaimer:** HAQHISAAB is an independent prototype. It is not affiliated with, endorsed by, or operated by any government department.

---

## Table of Contents

1. [The Problem We Are Solving](#1-the-problem-we-are-solving)
2. [Major PDS Problem Areas](#2-major-pds-problem-areas)
3. [Why HAQHISAAB Is Different](#3-why-haqhisaab-is-different)
4. [The Core Innovation: Voice-First Multilingual Intelligence](#4-the-core-innovation-voice-first-multilingual-intelligence)
5. [The Ration Truth Ledger](#5-the-ration-truth-ledger)
6. [Conversational Intelligence Engine](#6-conversational-intelligence-engine)
7. [India-Wide, State-Aware Intelligence](#7-india-wide-state-aware-intelligence)
8. [Advanced Features: The Roadmap](#8-advanced-features-the-roadmap)
9. [Current Implementation](#9-current-implementation)
10. [System Architecture](#10-system-architecture)
11. [Technology and Design Principles](#11-technology-and-design-principles)
12. [Expected Impact and Evaluation](#12-expected-impact-and-evaluation)
13. [National Expansion Strategy](#13-national-expansion-strategy)
14. [Limitations and Responsible Use](#14-limitations-and-responsible-use)
15. [Run Locally](#15-run-locally)
16. [API Overview](#16-api-overview)
17. [Official References and Research](#17-official-references-and-research)
18. [Project Vision](#18-project-vision)

---

## 1. The Problem We Are Solving

India's Public Distribution System supports food security at an enormous scale. However, access to a digital ration system does not automatically mean every beneficiary can easily understand their entitlements, identify a problem, preserve evidence, or navigate the grievance process.

A beneficiary may know that something went wrong, but may not know:
- How much foodgrain they were entitled to receive.
- Whether the quantity received matches their entitlement.
- What to do when biometric authentication fails.
- How to document a failed ration-distribution attempt.
- What happens when a Fair Price Shop reports insufficient stock.
- How to understand a transaction or payment discrepancy.
- How to raise a complaint through the appropriate official channel.
- How to explain the same issue when they speak a different language from the available digital interface.

Many beneficiaries also face barriers involving digital literacy, language accessibility, migration, connectivity, and access to understandable information.

The central problem is not simply the absence of digital infrastructure. **It is the gap between digital service delivery and the beneficiary's ability to understand, document, and act on their experience.** HAQHISAAB focuses on that gap.

---

## 2. Major PDS Problem Areas

HAQHISAAB is designed around real-world problem categories that may occur differently across States and Union Territories.

### A. Quantity Discrepancies and Transaction Transparency
A beneficiary may report receiving less foodgrain than expected, being asked to pay an unexpected amount, or not understanding the quantity recorded in a transaction.
- **Proposed Solution:**
  - Voice-based reporting of entitlement and received quantity.
  - Automatic comparison of beneficiary-entered quantities.
  - Clear explanations of reported differences.
  - A monthly **Ration Truth Ledger**.
  - Evidence notes for receipts, SMS messages, and transaction records.

### B. Biometric Authentication and Access Barriers
Biometric authentication can create difficulties for people whose fingerprints are difficult to capture, including some elderly people and manual workers. Authentication failures can also occur because of device, network, or operational problems.
- **Proposed Solution:**
  - Voice-based documentation of failed authentication attempts.
  - Guided questions to capture when and where the issue occurred.
  - A record of repeated unsuccessful visits.
  - Information about the appropriate official grievance route.
  - Clear explanations **without collecting Aadhaar numbers or OTPs**.
- *Note: HAQHISAAB does not bypass or replace official authentication systems.*

### C. Network, ePoS, and Service Interruptions
A beneficiary may visit a Fair Price Shop but be unable to complete a transaction because of connectivity problems, an unavailable device, or a service interruption.
- **Proposed Solution:**
  - Natural-language reporting of failed visits.
  - Structured incident records.
  - Date, location, and issue categorisation.
  - Repeated-incident identification.
  - Preparation of a clear incident summary.

### D. Migrant Workers and Ration Portability
Migration can create practical difficulties for households trying to access foodgrain entitlements away from their home location. The One Nation One Ration Card (ONORC) system already enables nationwide portability for eligible NFSA beneficiaries. HAQHISAAB is intended to complement this infrastructure by helping beneficiaries understand and document their experiences.
- **Proposed Solution:**
  - Voice-based reporting of portability difficulties.
  - Questions about the home state and current location.
  - Guidance on relevant official information.
  - Documentation of unsuccessful portability attempts.
  - Support for multilingual communication.

### E. Eligibility, Ration-Card, and Documentation Difficulties
Some beneficiaries may encounter difficulties related to ration-card details, member information, e-KYC, eligibility records, or corrections.
- **Proposed Solution:**
  - Conversational issue identification.
  - Plain-language explanations of the reported problem.
  - Guidance to relevant official state resources.
  - A checklist of information the beneficiary may need.
  - Grievance-summary preparation.
- *Note: HAQHISAAB will not independently decide a person's legal eligibility or modify government records.*

### F. Grievance Accessibility and Lack of Personal Records
A beneficiary may not know where to complain or may struggle to explain the issue clearly. Even when a problem is reported, the beneficiary may not maintain a consistent record of previous visits, quantities, payments, or supporting evidence.
- **Proposed Solution:**
  - Conversational grievance preparation.
  - Beneficiary-owned incident history.
  - Chronological records of reported events.
  - Evidence notes and transaction details.
  - Links to official grievance channels.
  - Follow-up guidance based on the information supplied by the beneficiary.

---

## 3. Why HAQHISAAB Is Different

Existing government systems are responsible for administering ration entitlements and distribution. HAQHISAAB is designed as a **beneficiary-side assistance layer**.

| Existing System Responsibilities | HAQHISAAB's Proposed Role |
| :--- | :--- |
| Administer ration entitlements | Help beneficiaries understand available entitlement information |
| Process distribution transactions | Help beneficiaries record what they report receiving |
| Perform official authentication | Document reported authentication difficulties |
| Maintain official government records | Maintain a beneficiary-owned incident history |
| Operate grievance mechanisms | Help prepare clear grievance summaries |
| Provide state-level PDS information | Make relevant information easier to understand through voice |

**Our Differentiator:** We are building a voice-first accountability companion around the beneficiary's experience. We are not rebuilding India's PDS infrastructure—we are making it more understandable and accessible to the people who depend on it.

---

## 4. The Core Innovation: Voice-First Multilingual Intelligence

Voice is not an optional feature in HAQHISAAB—it is the **primary interface** through which beneficiaries interact with the system. A beneficiary should not need to understand complicated forms, navigate multiple menus, or type a detailed complaint. They should be able to explain what happened naturally.

### Multilingual Voice Experience
The current prototype supports three interaction languages:
- **Telugu**
- **Hindi**
- **English**

*(The intended architecture is expandable to additional Indian languages.)*

### How the Voice Experience Works
1. The beneficiary selects their preferred language.
2. The application activates the microphone.
3. The beneficiary speaks naturally.
4. **Sarvam Saaras v4** processes the speech.
5. The recognised text appears in the selected language.
6. The conversational engine interprets the statement.
7. HAQHISAAB responds in the selected language.
8. Follow-up questions collect missing information.
9. The beneficiary reviews and confirms the details.
10. The application prepares a structured incident record.

The objective is a continuous conversational experience rather than a traditional form-based complaint system.

### Voice-First Interaction Principles
- Speak naturally instead of typing.
- Ask questions in the beneficiary's selected language.
- Keep responses understandable and actionable.
- Preserve context across conversational turns.
- Allow users to correct recognised speech.
- Provide a text alternative when microphone access is unavailable.
- Require confirmation before saving beneficiary-reported information.

---

## 5. The Ration Truth Ledger

The **Ration Truth Ledger** is HAQHISAAB's central accountability concept. It is a chronological, beneficiary-owned record of ration-related experiences. Instead of relying entirely on memory, beneficiaries can maintain a history of what they report happened.

### Information Recorded
- Reported monthly entitlement
- Reported quantity actually received
- Reported amount paid
- State and district
- Visit date
- Issue category
- Authentication or service failure details
- Evidence notes
- Incident description
- Generated grievance summary

### Information Integrity
Every record must distinguish between:
- **Beneficiary-reported:** Information supplied by the user.
- **Evidence-supported:** Information accompanied by a receipt, SMS, or other supporting material that has been reviewed.
- **Officially verified:** Information confirmed against an appropriate official source or record.
- **Unresolved:** Information that still requires confirmation.

> This distinction is essential. A reported discrepancy is not automatically proof of wrongdoing. HAQHISAAB must preserve the beneficiary's account without making unsupported accusations.

---

## 6. Conversational Intelligence Engine

HAQHISAAB is designed to move beyond simple speech-to-text. The conversational engine understands user intent, identifies missing information, asks relevant follow-up questions, and generates an actionable explanation.

### Example Conversation
> **Beneficiary:** *"I was entitled to 25 kg of rice, but I received only 20 kg."*  
> **HAQHISAAB:** *"You reported an entitlement of 25 kg and receipt of 20 kg. That indicates a reported difference of 5 kg. Was this the complete distribution for this month?"*  
> **Beneficiary:** *"Yes. The dealer said there was no more stock."*  
> **HAQHISAAB:** *"Thank you. I will record that you reported receiving 20 kg against 25 kg and that the dealer stated that additional stock was unavailable. Do you have a receipt or transaction message?"*

### Engine Capabilities
- Preserve conversation context across turns.
- Extract relevant quantities automatically.
- Ask only necessary follow-up questions.
- Identify the issue category.
- Explain the reported discrepancy clearly.
- Prepare a reviewable incident record.
- Generate a grievance summary in the selected language.

*(The system must not treat an unverified statement as an established fact.)*

---

## 7. India-Wide, State-Aware Intelligence

India does not have one uniform beneficiary experience. Although national frameworks provide common foundations, implementation details, distribution practices, local procedures, language requirements, and operational challenges differ between States and Union Territories.

HAQHISAAB's long-term architecture is designed around a **State-Aware PDS Knowledge Engine**.

### Proposed State-Aware Capabilities
- State-specific PDS information retrieval.
- State and district identification.
- Relevant official ration portals and grievance links.
- State-specific entitlement guidance from verified sources.
- Local-language explanations.
- State-specific issue categories and workflows.
- Official source references and last-verified dates.
- Clear handling of differences between central and state-level rules.

### Initial Research and Pilot Coverage
The initial research phase examines diverse operating conditions across:

| State | Research Focus |
| :--- | :--- |
| **Jharkhand** | Authentication barriers and last-mile access |
| **Bihar** | Accessibility, documentation, and beneficiary grievance journeys |
| **Telangana** | Language accessibility and state-level PDS workflows |
| **Karnataka** | Supply-chain monitoring and transaction transparency |
| **Odisha** | Rural access, connectivity, and distribution challenges |

> *These are proposed research and pilot areas, not a ranking of the worst-performing states. The same research framework can be extended to all States and Union Territories. Our objective is not to label states as failures—it is to understand different local problems and provide relevant assistance.*

---

## 8. Advanced Features: The Roadmap

The following capabilities represent the planned evolution of HAQHISAAB *(not all features are implemented in the current release)*:

1. **Voice-First Citizen Assistant:** Continuous conversational voice interaction, automatic speech recognition, language-aware responses, context-preserving follow-up questions, speech-based incident creation, voice-guided navigation, and optional text-to-speech responses.
2. **State-Aware PDS Knowledge Engine:** Retrieval-based knowledge system using verified government sources (NFSA/TPDS), state-specific guidance, source citations, document freshness checks, and clear separation between central and state rules.
3. **Intelligent Ration Discrepancy Detection:** Quantity comparisons, household-level entitlement calculations using verified rules, partial distribution tracking, monthly balance calculations, payment consistency checks, and transparent calculation breakdowns.
4. **Beneficiary-Owned Ration Truth Ledger:** Monthly ration history, chronological incident records, transaction/evidence references, repeated issue detection, exportable incident history, user-controlled deletion/corrections, and secure per-beneficiary access.
5. **Evidence Intelligence:** Receipt and SMS uploads, OCR-based extraction, quantity/date recognition, evidence-to-incident association, duplicate detection, provenance tracking, and user confirmation prior to saving.
6. **Voice-Based Grievance Preparation:** Conversational complaint drafting, language-specific summaries, official complaint links, required-information checklists, complaint-reference storage, and follow-up guidance.
7. **Offline-Resilient Voice Experience:** Local draft preservation, offline incident notes, retry/recovery mechanisms, network-status indicators, and safe synchronisation when connectivity returns.
8. **Accessibility and Inclusion:** Voice-guided onboarding, simple conversational navigation, large/readable UI controls, audio explanations, support for regional languages and code-mixed speech, and accessible text alternatives.
9. **Privacy and Trust Architecture:** Secure authentication, per-beneficiary data isolation, encryption in transit and at rest, minimal personal-data collection, and zero collection of unnecessary Aadhaar numbers, OTPs, passwords, or bank details.
10. **Anonymous, Aggregated Issue Insights:** Aggregated issue-category trends, state/district summaries (where sample sizes permit), repeated service interruptions, and time-based patterns with strict anti-re-identification safeguards.

---

## 9. Current Implementation

The current HAQHISAAB prototype demonstrates the foundation of the proposed system.

### Implemented Capabilities
- Multilingual welcome experience (Telugu, Hindi, English).
- Voice-based welcome interaction and live voice transcription workflow via **Sarvam Saaras v4**.
- Voice input for conversational follow-up questions.
- **Sarvam conversational model** integration (`sarvam-105b-conversations`) for context-aware, language-aware responses.
- Basic issue classification, quantity extraction, and AI-assisted detail extraction.
- Beneficiary review and confirmation workflow.
- SQLite-based incident storage and incident history display.
- Multilingual grievance-summary generation.
- FastAPI backend with interactive OpenAPI documentation and health-check endpoint.
- Docker and Docker Compose configuration with cloud deployment prototype on Render.

### Current Technology Stack

| Layer | Technology |
| :--- | :--- |
| **Frontend** | HTML, CSS, JavaScript |
| **Backend** | Python, FastAPI |
| **Speech Recognition** | Sarvam Saaras v4 |
| **Conversational AI** | Sarvam `sarvam-105b-conversations` |
| **Database** | SQLite |
| **API Documentation** | FastAPI / OpenAPI |
| **Deployment** | Docker, Docker Compose |
| **Hosting** | Render |

---

## 10. System Architecture

```text
                 BENEFICIARY
                      |
                      v
          MULTILINGUAL VOICE INTERFACE
             Telugu / Hindi / English
                      |
                      v
             SARVAM SAARAS V4
              Speech Recognition
                      |
                      v
          CONVERSATIONAL INTELLIGENCE
          Sarvam Conversation Model
                      |
          +-----------+-----------+
          |                       |
          v                       v
    INTENT UNDERSTANDING     FOLLOW-UP QUESTIONS
          |                       |
          +-----------+-----------+
                      |
                      v
             ISSUE IDENTIFICATION
                      |
          +-----------+-----------+
          |           |           |
          v           v           v
       QUANTITY     ISSUE       EVIDENCE
       ANALYSIS   CLASSIFICATION  DETAILS
          |           |           |
          +-----------+-----------+
                      |
                      v
             BENEFICIARY REVIEW
                      |
                      v
             RATION TRUTH LEDGER
                      |
          +-----------+-----------+
          |                       |
          v                       v
    INCIDENT HISTORY       GRIEVANCE SUMMARY
          |                       |
          +-----------+-----------+
                      |
                      v
          OFFICIAL INFORMATION LINKS
             AND NEXT-STEP GUIDANCE
```

*Future architecture extensions: State-aware retrieval, secure beneficiary accounts, evidence OCR, offline draft synchronisation, and privacy-preserving aggregated analytics.*

---

## 11. Technology and Design Principles

HAQHISAAB follows seven core principles:
1. **Voice before forms:** Users should be able to explain a problem naturally.
2. **Language before complexity:** The system should respond in the user's selected language.
3. **Beneficiary before bureaucracy:** The interface should be designed around the person seeking help.
4. **Evidence before conclusions:** A reported issue must not automatically become an accusation.
5. **Official sources before assumptions:** Entitlement and policy guidance must be grounded in verified information.
6. **Privacy before data collection:** Collect only what is necessary.
7. **National architecture, local understanding:** Build for India's diversity rather than assuming every state operates identically.

---

## 12. Expected Impact and Evaluation

HAQHISAAB aims to improve the beneficiary's ability to understand, document, and act on ration-related concerns. We propose evaluating the platform using measurable indicators *(these are evaluation goals, not claimed performance results)*:

| Evaluation Area | Proposed Measure |
| :--- | :--- |
| **Voice Accessibility** | Successful completion of voice-based tasks |
| **Language Consistency** | Correct language maintained across conversation turns |
| **Speech Recognition** | Transcription accuracy across languages and accents |
| **Conversational Quality** | Relevance and correctness of follow-up questions |
| **Quantity Analysis** | Accuracy against tested calculation cases |
| **Record Integrity** | Correct separation of reported and evidence-supported information |
| **Grievance Preparation** | Completeness and clarity of generated summaries |
| **Accessibility** | Successful task completion by users with limited digital literacy |
| **Reliability** | API availability and recovery from network failures |
| **Privacy** | Successful access-control and data-isolation tests |

---

## 13. National Expansion Strategy

HAQHISAAB is intended to evolve through a phased, evidence-driven approach:

- **Phase 1 — Working Prototype:** Multilingual voice interface, speech recognition, conversational issue understanding, follow-up questioning, basic discrepancy analysis, beneficiary-confirmed incident records, and grievance-summary preparation.
- **Phase 2 — State-Aware Intelligence:** Verified state-level PDS knowledge sources, official grievance directory, state-specific workflows, improved entitlement calculations, stronger multilingual evaluation, and evidence processing.
- **Phase 3 — Secure Beneficiary Platform:** Secure beneficiary accounts, per-user incident histories, privacy-preserving data management, offline-resilient operation, exportable records, and improved accessibility.
- **Phase 4 — National-Scale Assistance:** Additional Indian languages, research and pilot partnerships, expanded state-specific knowledge coverage, privacy-preserving issue insights, evaluation across rural/urban/migrant contexts, and official integrations only where authorised APIs and permissions exist.

---

## 14. Limitations and Responsible Use

HAQHISAAB is an **independent hackathon prototype**, not a production-ready public-benefits platform.

The current version:
- Does **not** connect to government PDS, ONORC, Aadhaar, ePoS, or state ration databases.
- Does **not** independently verify ration eligibility or official entitlements.
- Does **not** confirm whether a dealer or government department has violated a rule.
- Does **not** automatically file complaints.
- Does **not** track official grievance status unless information is supplied by the user.
- Does **not** currently provide secure beneficiary authentication or per-beneficiary access control.
- Does **not** implement production-grade evidence upload and verification.
- Does **not** provide a complete state-specific policy knowledge base.
- May produce incorrect speech transcripts or AI-generated responses.

> ⚠️ **Important:** Do not use real beneficiary personal information in this demonstration deployment. **Use fictional data only.** Every quantity, incident description, and generated summary must be reviewed by the beneficiary before saving. AI-generated explanations are assistance, not official legal decisions or government confirmations.

---

## 15. Run Locally

### Requirements
- Python 3.11 or newer
- Docker Desktop *(optional)*
- Sarvam API key for speech and conversational AI features

### Option 1: Windows PowerShell

1. **Clone the repository:**
   ```powershell
   git clone https://github.com/ramakotiabhi/HAQHISAAB.git
   cd HAQHISAAB
   ```

2. **Create and activate a virtual environment:**
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

4. **Create a `.env` file in the project root:**
   ```env
   SARVAM_API_KEY=your_sarvam_api_key
   DB_PATH=haqhisaab.db
   ```

5. **Start the application:**
   ```powershell
   uvicorn app.main:app --reload
   ```

6. **Access the endpoints:**
   - **Application:** [http://localhost:8000](http://localhost:8000)
   - **Health Check:** [http://localhost:8000/health](http://localhost:8000/health)
   - **API Documentation:** [http://localhost:8000/docs](http://localhost:8000/docs)

### Option 2: Docker

```bash
docker compose up --build
```
Open [http://localhost:8000](http://localhost:8000) in your browser.

> 🔒 **Security Reminder:** Keep API keys out of GitHub. Never commit your real `.env` file.

---

## 16. API Overview

| Method | Endpoint | Purpose |
| :--- | :--- | :--- |
| `GET` | `/health` | Application health check |
| `POST` | `/api/transcribe` | Audio transcription |
| `WS` | `/ws/voice` | Live voice session |
| `POST` | `/api/conversation` | Conversational AI interaction |
| `POST` | `/api/analyze` | Basic issue classification and quantity extraction |
| `POST` | `/api/incidents` | Save a confirmed incident |
| `GET` | `/api/incidents` | Retrieve incident records |
| `GET` | `/api/grievance/{id}` | Generate an incident summary |

*Refer to the interactive API documentation at `/docs` for detailed request and response schemas.*

---

## 17. Official References and Research

HAQHISAAB's future policy and knowledge modules should be grounded in official and independently verifiable sources:

1. **National Food Security Act (NFSA) Portal:** [https://nfsa.gov.in/](https://nfsa.gov.in/)
2. **Department of Food and Public Distribution (DFPD):** [https://dfpd.gov.in/](https://dfpd.gov.in/)
3. **One Nation One Ration Card (ONORC) Information:** [https://dfpd.gov.in/faqs/en](https://dfpd.gov.in/faqs/en)
4. **Official State and UT Grievance Registration Links:** [https://nfsa.gov.in/portal/Grievance](https://nfsa.gov.in/portal/Grievance)
5. **Comptroller and Auditor General of India (CAG):** [https://cag.gov.in/](https://cag.gov.in/)
6. **CAG — Karnataka PDS Supply-Chain Performance Audit:** [https://cag.gov.in/en/audit-report/details/121103](https://cag.gov.in/en/audit-report/details/121103)
7. **CAG — Public Distribution System Audit Reports:** [https://cag.gov.in/](https://cag.gov.in/)

*(These sources should be checked for their publication dates, jurisdiction, and current validity before their information is used in beneficiary-facing answers.)*

---

## 18. Project Vision

We believe access to food security information should not depend on a person's ability to read complex government websites, understand technical terminology, or navigate multiple digital services.

A beneficiary should be able to speak naturally, explain what happened, and receive understandable guidance in their own language.

HAQHISAAB aims to turn that simple interaction into something more meaningful:
- **A conversation** that understands.
- **An explanation** that informs.
- **A record** that preserves the beneficiary's experience.
- **A grievance summary** that helps the beneficiary take the next step.

Our long-term vision is to build India's trusted, voice-first ration accountability companion — designed around the people who depend on the Public Distribution System.

---

### **HAQHISAAB**
**Your Ration. Your Rights. Your Record.**  
*Speak. Understand. Record. Act.*

Built with the belief that technology should make essential public services easier to understand, more accessible, and more accountable to the people they serve.

- **GitHub:** [https://github.com/ramakotiabhi/HAQHISAAB](https://github.com/ramakotiabhi/HAQHISAAB)
- **Live Prototype:** [https://haqhisaab.onrender.com](https://haqhisaab.onrender.com)
