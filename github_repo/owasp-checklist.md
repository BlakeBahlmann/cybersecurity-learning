# OWASP Top 10 (2021) — Web Security Checklist
**Blake Bahlmann | 26086393 | Professional Learning Plan Goal 3**  
**Reference:** OWASP Top 10 2021 — https://owasp.org/www-project-top-ten/

---

## Overview

The OWASP Top 10 is the most widely referenced list of critical web application security risks, published by the Open Web Application Security Project. It is updated periodically based on data from real-world vulnerabilities and is used as the baseline for secure web application development and code review.

This checklist documents each vulnerability category, explains what it means, provides mitigation guidance, and notes how it maps to DevSecOps practice.

---

## A01:2021 — Broken Access Control

**What it is:** Users are able to act outside their intended permissions. This includes accessing other users' data, escalating to admin functions, or bypassing access restrictions.

**Real-world examples:**
- Changing a URL parameter from `?user_id=123` to `?user_id=124` to access another user's data
- Accessing `/admin` routes without being authenticated as an admin
- Forcing browsing to pages that require authentication

**Mitigation checklist:**
- [ ] Implement deny-by-default: access should be denied unless explicitly granted
- [ ] Enforce access controls server-side — never trust client-side checks alone
- [ ] Use role-based access control (RBAC) consistently across all endpoints
- [ ] Invalidate session tokens on logout
- [ ] Log all access control failures and alert on repeated failures
- [ ] Ensure API endpoints enforce the same access controls as web UI

**DevSecOps integration:** Include access control tests in automated test suite. Tools like OWASP ZAP can automate checks for common access control flaws.

---

## A02:2021 — Cryptographic Failures

**What it is:** Sensitive data is exposed due to weak or missing encryption. Previously called "Sensitive Data Exposure."

**Real-world examples:**
- Passwords stored as MD5 or SHA-1 hashes (easily cracked)
- Sensitive data transmitted over HTTP instead of HTTPS
- Encryption keys hardcoded in source code

**Mitigation checklist:**
- [ ] Classify all data processed by sensitivity level
- [ ] Do not store sensitive data unnecessarily — discard it as soon as possible
- [ ] Enforce HTTPS everywhere; use HSTS headers
- [ ] Use strong, modern hashing for passwords: bcrypt, scrypt, or Argon2
- [ ] Never use MD5, SHA-1, or DES for cryptographic purposes
- [ ] Store encryption keys separately from encrypted data
- [ ] Scan code repositories for hardcoded secrets (use tools like Trufflehog, GitGuardian)

**DevSecOps integration:** Integrate secret scanning into CI/CD pipeline pre-commit hooks. Tools: GitGuardian, GitHub Secret Scanning, Trufflehog.

---

## A03:2021 — Injection

**What it is:** Hostile data is sent to an interpreter as part of a command or query, causing unintended execution. SQL injection is the most common form, but the category includes OS command injection, LDAP injection, and others.

**Real-world examples:**
- `SELECT * FROM users WHERE username = '' OR '1'='1'` — classic SQL injection
- `; rm -rf /` appended to an OS command input
- NoSQL injection in MongoDB queries

**Mitigation checklist:**
- [ ] Use parameterised queries / prepared statements — never concatenate user input into SQL
- [ ] Use an ORM with query parameterisation
- [ ] Validate and sanitise all user input server-side
- [ ] Apply the principle of least privilege to database accounts
- [ ] Use stored procedures where appropriate
- [ ] Implement a Web Application Firewall (WAF) as a secondary control

**DevSecOps integration:** Static analysis tools (SonarQube, Snyk Code) can detect unsanitised query construction in code. Include SQLi tests in automated security regression suite.

---

## A04:2021 — Insecure Design

**What it is:** Security flaws that are baked into the design of a system, rather than arising from implementation mistakes. No amount of correct coding can fix a fundamentally insecure design.

**Real-world examples:**
- A password reset flow that uses security questions with guessable answers
- An architecture where all microservices share a single highly privileged database account
- A mobile app that stores authentication tokens in unprotected local storage

**Mitigation checklist:**
- [ ] Incorporate threat modelling during design phase (see threat-modelling-notes.md)
- [ ] Use secure design patterns and reference architectures
- [ ] Establish security requirements before development begins
- [ ] Conduct design review with security team before implementation
- [ ] Apply defence-in-depth: multiple layers of control, not single points of trust

**DevSecOps integration:** Threat modelling is the primary Insecure Design mitigation. This must happen before the sprint, not after.

---

## A05:2021 — Security Misconfiguration

**What it is:** Insecure default configurations, incomplete configurations, or cloud storage misconfiguration — the most commonly seen vulnerability in practice.

**Real-world examples:**
- S3 bucket left publicly readable, exposing customer data
- Default admin credentials not changed on a web server
- Detailed error messages exposed to users, revealing stack traces and file paths
- Unnecessary services, ports, or features left enabled

**Mitigation checklist:**
- [ ] Harden all environments using a documented baseline configuration
- [ ] Remove or disable all unused features, components, and services
- [ ] Change all default credentials immediately on deployment
- [ ] Ensure cloud storage (S3, Azure Blob) is private by default; audit regularly
- [ ] Suppress detailed error messages in production — log them server-side only
- [ ] Automate configuration audits using tools like AWS Config, Azure Security Center
- [ ] Apply the same hardening standards to development and staging environments

**DevSecOps integration:** Infrastructure-as-Code (IaC) scanning tools (Checkov, tfsec) can detect misconfigurations in Terraform/CloudFormation before deployment.

---

## A06:2021 — Vulnerable and Outdated Components

**What it is:** Using components (libraries, frameworks, OS packages) with known vulnerabilities.

**Real-world examples:**
- Log4Shell (CVE-2021-44228) — a critical vulnerability in the widely used Log4j library
- Heartbleed — vulnerability in OpenSSL affecting a huge percentage of HTTPS servers
- Outdated WordPress plugins with known SQL injection vulnerabilities

**Mitigation checklist:**
- [ ] Maintain an inventory of all components and their versions (Software Bill of Materials)
- [ ] Subscribe to CVE feeds for components in use (NVD, vendor advisories)
- [ ] Use dependency scanning tools in CI/CD pipeline: Snyk, Dependabot, OWASP Dependency-Check
- [ ] Remove unused dependencies, features, and components
- [ ] Obtain components only from official sources over signed/verified channels
- [ ] Patch or upgrade vulnerable components promptly — have a defined SLA

**DevSecOps integration:** This is one of the most directly automatable OWASP categories. Snyk and GitHub Dependabot can automatically detect and raise PRs for vulnerable dependencies.

---

## A07:2021 — Identification and Authentication Failures

**What it is:** Weaknesses in how users are identified and authenticated, allowing attackers to compromise passwords, keys, or session tokens.

**Real-world examples:**
- Permitting brute force or credential stuffing attacks with no rate limiting
- Weak or well-known default passwords
- Sensitive session tokens exposed in URLs
- Sessions that don't expire after inactivity or logout

**Mitigation checklist:**
- [ ] Implement multi-factor authentication (MFA) for all users, especially admins
- [ ] Do not use default credentials in any environment
- [ ] Implement rate limiting and account lockout for failed login attempts
- [ ] Use secure, randomly generated session IDs — regenerate on authentication
- [ ] Invalidate session tokens on logout and session expiry
- [ ] Check passwords against known breached password lists (Have I Been Pwned API)
- [ ] Store passwords using bcrypt, scrypt, or Argon2 with appropriate work factor

---

## A08:2021 — Software and Data Integrity Failures

**What it is:** Code and infrastructure that does not protect against integrity violations — including insecure CI/CD pipelines and untrusted update mechanisms.

**Real-world examples:**
- SolarWinds supply chain attack — malicious code inserted into a trusted software update
- Deserialisation attacks where untrusted data is deserialised and executed
- CI/CD pipeline with no signing or verification of build artifacts

**Mitigation checklist:**
- [ ] Use digital signatures to verify software and data integrity
- [ ] Ensure CI/CD pipelines have proper access controls and integrity checks
- [ ] Do not deserialise data from untrusted sources
- [ ] Review code and configuration changes through peer review process
- [ ] Use package managers that support signature verification

**DevSecOps integration:** Sign all build artifacts. Use GitHub Actions with protected environments and required reviewers for production deployments.

---

## A09:2021 — Security Logging and Monitoring Failures

**What it is:** Insufficient logging, monitoring, and alerting — meaning attacks are not detected, or not detected in time to limit damage.

**Real-world examples:**
- Auditable events (logins, access control failures) not logged
- Logs not monitored or reviewed
- No alerting on suspicious activity
- Logs stored locally on compromised systems

**Mitigation checklist:**
- [ ] Log all login attempts (success and failure), access control failures, and admin actions
- [ ] Ensure logs include sufficient context: timestamp, user, source IP, action taken
- [ ] Store logs on a separate, tamper-resistant system (centralised SIEM)
- [ ] Establish monitoring and alerting for suspicious patterns (e.g. repeated failures)
- [ ] Define and test an incident response plan that incorporates log evidence
- [ ] Ensure logs are retained for a period consistent with compliance requirements

**DevSecOps integration:** Ship application logs to a centralised SIEM (Splunk, Elastic) from day one. Treat logging as a functional requirement, not an afterthought.

---

## A10:2021 — Server-Side Request Forgery (SSRF)

**What it is:** The application fetches a remote resource based on user-supplied input, which can be manipulated to make the server send requests to unintended destinations — including internal network resources.

**Real-world examples:**
- An application that accepts a URL to fetch an image, manipulated to fetch `http://169.254.169.254/latest/meta-data/` (AWS metadata service)
- SSRF used to scan internal network services not exposed to the internet
- Bypassing firewalls by using the server as a proxy

**Mitigation checklist:**
- [ ] Validate and sanitise all user-supplied URLs before fetching
- [ ] Use an allowlist of permitted domains/IP ranges for outbound requests
- [ ] Disable HTTP redirects where possible
- [ ] Block requests to internal IP ranges (10.x.x.x, 172.16.x.x, 192.168.x.x) and cloud metadata endpoints
- [ ] Enforce network-level controls to limit outbound traffic from application servers

---

## Summary Table

| # | Vulnerability | Severity | Primary Mitigation |
|---|--------------|----------|-------------------|
| A01 | Broken Access Control | Critical | Deny-by-default, server-side enforcement |
| A02 | Cryptographic Failures | High | HTTPS everywhere, strong hashing, no hardcoded secrets |
| A03 | Injection | Critical | Parameterised queries, input validation |
| A04 | Insecure Design | High | Threat modelling, secure design patterns |
| A05 | Security Misconfiguration | High | Hardening baselines, IaC scanning |
| A06 | Vulnerable Components | High | Dependency scanning in CI/CD (Snyk, Dependabot) |
| A07 | Authentication Failures | Critical | MFA, rate limiting, secure session management |
| A08 | Integrity Failures | High | Code signing, secure CI/CD, no insecure deserialisation |
| A09 | Logging Failures | Medium | Centralised SIEM, alerting, log retention policy |
| A10 | SSRF | High | URL allowlisting, network controls, metadata endpoint blocking |

---

*Checklist compiled March–April 2026 as part of Professional Learning Plan Goal 3 — DevSecOps & Secure Software Integration.*
