# Threat Modelling — STRIDE Methodology & Worked Example
**Blake Bahlmann | 26086393 | Professional Learning Plan Goal 3 & 4**  
**Reference:** Microsoft STRIDE Model; OWASP Threat Modelling Cheat Sheet

---

## What is Threat Modelling?

Threat modelling is a structured process for identifying security threats, understanding their potential impact, and designing controls to mitigate them — ideally before a system is built. It is a core component of secure design (OWASP A04) and is required practice for Security Architect and CISO-level roles.

The goal is to answer four questions:
1. **What are we building?** (system scope and architecture)
2. **What can go wrong?** (threats)
3. **What are we going to do about it?** (mitigations)
4. **Did we do a good job?** (validation)

---

## The STRIDE Model

STRIDE is a threat classification framework developed by Microsoft. Each letter represents a category of threat:

| Letter | Threat | Violates | Description |
|--------|--------|----------|-------------|
| **S** | Spoofing | Authentication | Attacker impersonates another user, system, or component |
| **T** | Tampering | Integrity | Attacker modifies data or code without authorisation |
| **R** | Repudiation | Non-repudiation | User denies performing an action; no evidence to contradict |
| **I** | Information Disclosure | Confidentiality | Data is exposed to unauthorised parties |
| **D** | Denial of Service | Availability | Legitimate users are prevented from accessing the system |
| **E** | Elevation of Privilege | Authorisation | Attacker gains capabilities beyond those intended |

---

## The Threat Modelling Process

### Step 1: Define the Scope
Document what system or feature you are threat modelling. Define the boundaries (what is in scope vs out of scope).

### Step 2: Draw a Data Flow Diagram (DFD)
A DFD maps:
- **Processes** (circles): components that process data
- **Data stores** (parallel lines): databases, files, caches
- **External entities** (rectangles): users, external systems
- **Data flows** (arrows): how data moves between components
- **Trust boundaries** (dashed lines): where data crosses between security zones

### Step 3: Apply STRIDE to Each Element
For each process, data store, data flow, and external entity, systematically ask: which STRIDE threats apply here?

### Step 4: Document Threats
For each identified threat, record:
- **Threat ID** (for tracking)
- **Category** (STRIDE letter)
- **Description** (what the attacker does)
- **Target** (which component is affected)
- **Impact** (what happens if exploited)
- **Mitigation** (control to address it)
- **Risk rating** (High / Medium / Low)

### Step 5: Validate Mitigations
After implementing mitigations, revisit the threat model to confirm each threat has been adequately addressed.

---

## Worked Example: Simple Web Application Login System

### System Description
A web application with a login page. Users enter a username and password, the application validates credentials against a database, and returns an authenticated session token.

### Components
- **User** (external entity): the person logging in
- **Web Browser** (external entity): client-side interface
- **Login API** (process): receives credentials, validates, returns token
- **User Database** (data store): stores usernames and hashed passwords
- **Session Store** (data store): stores active session tokens (Redis)

### Trust Boundaries
- Internet / Application server (Browser → Login API)
- Application server / Database tier (Login API → User Database, Session Store)

---

### Threat Register

#### T-001 — Credential Spoofing via Brute Force
| Field | Detail |
|-------|--------|
| **STRIDE Category** | Spoofing (S) |
| **Description** | Attacker repeatedly submits username/password combinations to gain access as a legitimate user |
| **Target** | Login API |
| **Impact** | Unauthorised account access; data breach |
| **Risk** | High |
| **Mitigation** | Implement rate limiting (e.g. max 5 attempts per 5 minutes); account lockout after threshold; CAPTCHA for repeated failures; alert on unusual login patterns |

---

#### T-002 — Password Database Compromise
| Field | Detail |
|-------|--------|
| **STRIDE Category** | Information Disclosure (I) |
| **Description** | Attacker gains access to the user database and obtains stored credentials |
| **Target** | User Database |
| **Impact** | Mass credential exposure; credential reuse attacks on other services |
| **Risk** | Critical |
| **Mitigation** | Store passwords using bcrypt/Argon2 with high work factor; never store plaintext; restrict database access to application service account only; encrypt database at rest |

---

#### T-003 — Session Token Theft
| Field | Detail |
|-------|--------|
| **STRIDE Category** | Spoofing (S) + Information Disclosure (I) |
| **Description** | Attacker steals a valid session token via XSS, network sniffing, or log exposure, and uses it to impersonate the authenticated user |
| **Target** | Session Store / Browser |
| **Impact** | Account takeover without knowing the user's credentials |
| **Risk** | High |
| **Mitigation** | Use HTTPS everywhere (prevents sniffing); set session cookies as `HttpOnly` and `Secure`; implement short session expiry and idle timeout; regenerate session token on authentication; avoid logging session tokens |

---

#### T-004 — SQL Injection on Login Endpoint
| Field | Detail |
|-------|--------|
| **STRIDE Category** | Tampering (T) + Elevation of Privilege (E) |
| **Description** | Attacker injects SQL into the username or password field to bypass authentication or extract data |
| **Target** | Login API → User Database |
| **Impact** | Authentication bypass; access to all user data; potentially full database compromise |
| **Risk** | Critical |
| **Mitigation** | Use parameterised queries / prepared statements; never concatenate user input into SQL; apply least privilege to database account (SELECT only on auth queries) |

---

#### T-005 — Repudiation of Login Events
| Field | Detail |
|-------|--------|
| **STRIDE Category** | Repudiation (R) |
| **Description** | A user performs malicious actions and later denies having logged in; insufficient logs exist to prove otherwise |
| **Target** | Login API |
| **Impact** | Inability to attribute actions to an actor; failed forensic investigation |
| **Risk** | Medium |
| **Mitigation** | Log all login attempts (success and failure) with timestamp, source IP, and user agent; store logs in a tamper-resistant, centralised system; ensure logs are retained for at least 90 days |

---

#### T-006 — Denial of Service via Login Flood
| Field | Detail |
|-------|--------|
| **STRIDE Category** | Denial of Service (D) |
| **Description** | Attacker floods the login endpoint with requests, exhausting server resources and preventing legitimate users from authenticating |
| **Target** | Login API |
| **Impact** | Service unavailability; business disruption |
| **Risk** | Medium |
| **Mitigation** | Rate limiting at application and WAF layer; queue-based request handling; autoscaling; CDN/DDoS protection (e.g. Cloudflare) for public-facing endpoints |

---

#### T-007 — Privilege Escalation via Tampered Session
| Field | Detail |
|-------|--------|
| **STRIDE Category** | Elevation of Privilege (E) |
| **Description** | Attacker modifies a session token or its associated claims to escalate from a normal user to an admin role |
| **Target** | Session Store / Login API |
| **Impact** | Attacker gains admin capabilities; full application compromise |
| **Risk** | Critical |
| **Mitigation** | Use cryptographically signed tokens (JWT with HS256/RS256); validate token signature and claims server-side on every request; never trust client-supplied role claims without server-side verification |

---

### Threat Summary

| ID | Category | Target | Risk | Status |
|----|----------|--------|------|--------|
| T-001 | Spoofing | Login API | High | Mitigated |
| T-002 | Info Disclosure | User Database | Critical | Mitigated |
| T-003 | Spoofing / Info Disclosure | Session Store | High | Mitigated |
| T-004 | Tampering / EoP | Login API | Critical | Mitigated |
| T-005 | Repudiation | Login API | Medium | Mitigated |
| T-006 | Denial of Service | Login API | Medium | Mitigated |
| T-007 | Elevation of Privilege | Session Store | Critical | Mitigated |

---

## Key Takeaways

1. **Threat modelling should happen before implementation**, not after. Fixing a design flaw in a diagram costs nothing; fixing it in production is expensive.
2. **STRIDE is systematic** — going through each category for each component ensures you don't miss threat classes.
3. **Authentication and session management** consistently produce the highest density of threats in web applications — they deserve the most scrutiny.
4. **Critical threats require layered mitigations** — a single control is rarely sufficient for a Critical-rated threat.
5. **The threat register is a living document** — it should be updated whenever the system architecture changes.

---

## Tools for Threat Modelling

| Tool | Description |
|------|-------------|
| Microsoft Threat Modeling Tool | Free, purpose-built STRIDE tool with DFD templates |
| OWASP Threat Dragon | Open-source, web-based threat modelling tool |
| IriusRisk | Enterprise threat modelling platform |
| Draw.io | General diagramming, commonly used for DFDs |
| Miro / Lucidchart | Collaborative diagramming for team threat modelling sessions |

---

*Notes compiled April 2026 as part of Professional Learning Plan Goal 3 (DevSecOps) and Goal 4 (Enterprise Security Architecture).*
