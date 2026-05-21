# NIST Cybersecurity Framework 2.0 — Study Notes
**Blake Bahlmann | 26086393 | Professional Learning Plan Goal 4**  
**Reference:** NIST CSF 2.0 (February 2024) — https://www.nist.gov/cyberframework

---

## Overview

The NIST Cybersecurity Framework (CSF) 2.0 is a voluntary framework developed by the National Institute of Standards and Technology to help organisations manage and reduce cybersecurity risk. Version 2.0 (released February 2024) expanded the original five functions to six, adding **Govern** as an overarching function reflecting the importance of cybersecurity governance at the executive and board level.

The six core functions are:

| Function | Abbreviation | Purpose |
|----------|-------------|---------|
| Govern | GV | Establish and monitor cybersecurity risk management strategy, policy, and roles |
| Identify | ID | Understand assets, risks, and vulnerabilities |
| Protect | PR | Implement safeguards to ensure delivery of services |
| Detect | DE | Identify cybersecurity events |
| Respond | RS | Take action on detected cybersecurity incidents |
| Recover | RC | Restore capabilities and services after incidents |

---

## Function 1: Govern (GV) — *New in CSF 2.0*

### Purpose
The Govern function establishes the organisational context for cybersecurity risk management. It ensures that cybersecurity strategy is aligned with business objectives and that clear roles, responsibilities, and policies exist.

### Key Categories
- **GV.OC – Organisational Context:** The mission and stakeholder expectations inform cybersecurity risk management.
- **GV.RM – Risk Management Strategy:** Priorities, constraints, and risk tolerance are documented and communicated.
- **GV.RR – Roles, Responsibilities & Authorities:** Cybersecurity roles are clearly defined across the organisation.
- **GV.PO – Policy:** Cybersecurity policies are established, communicated, and enforced.
- **GV.OV – Oversight:** Results of risk management are used to inform and improve the cybersecurity program.
- **GV.SC – Supply Chain Risk Management:** Cybersecurity risk in the supply chain is identified and managed.

### Why This Matters for a CISO Pathway
The Govern function is the most strategically important for executive cybersecurity roles. A CISO must be able to translate business risk tolerance into technical security policy, communicate cybersecurity posture to the board, and ensure accountability across the organisation.

---

## Function 2: Identify (ID)

### Purpose
The Identify function develops an organisational understanding of assets, risks, and vulnerabilities to prioritise cybersecurity efforts.

### Key Categories
- **ID.AM – Asset Management:** Hardware, software, data, and other assets are inventoried and managed in relation to their importance and risk.
- **ID.RA – Risk Assessment:** Cybersecurity risks to the organisation, assets, and individuals are identified and evaluated.
- **ID.IM – Improvement:** Improvements to cybersecurity risk management are identified from across the organisation.

### Practical Notes
You cannot protect what you don't know you have. Asset management is the foundation of every other CSF function. In enterprise environments, this typically involves a Configuration Management Database (CMDB) and automated asset discovery tools.

**Key tools used in practice:** Nmap (network discovery), Qualys or Tenable (vulnerability scanning), ServiceNow CMDB.

---

## Function 3: Protect (PR)

### Purpose
The Protect function develops and implements safeguards to ensure delivery of critical services.

### Key Categories
- **PR.AA – Identity Management, Authentication & Access Control:** Access to assets is managed consistently with access policies (IAM, MFA, least privilege).
- **PR.AT – Awareness and Training:** Personnel are provided cybersecurity awareness education.
- **PR.DS – Data Security:** Data is managed consistent with risk strategy (encryption, DLP, classification).
- **PR.PS – Platform Security:** Hardware and software are managed to reduce vulnerabilities (patching, hardening, secure configuration).
- **PR.IR – Technology Infrastructure Resilience:** Security architectures are designed to provide resilience.

### Practical Notes
The Protect function maps most directly to day-to-day security operations. For a Security Architect role, the key focus is on **PR.AA** (Zero Trust architecture, IAM design) and **PR.IR** (resilient cloud architecture, network segmentation).

**Key frameworks referenced:** Zero Trust Architecture (NIST SP 800-207), CIS Controls v8.

---

## Function 4: Detect (DE)

### Purpose
The Detect function enables timely discovery of cybersecurity events.

### Key Categories
- **DE.CM – Continuous Monitoring:** Assets and the environment are monitored to identify anomalies and indicators of compromise.
- **DE.AE – Adverse Event Analysis:** Anomalies are analysed to characterise incidents and their impact.

### Practical Notes
Detection capability is where SOC operations live. SIEM platforms (Splunk, Elastic SIEM, Microsoft Sentinel) are the primary tools for implementing DE.CM. The quality of detection depends heavily on the quality of log ingestion — organisations that only collect some log sources will have significant blind spots.

**Personal learning:** Completed hands-on SIEM work via TryHackMe SOC Level 1 path (April 2026), including Splunk queries, alert triage, and anomaly analysis.

---

## Function 5: Respond (RS)

### Purpose
The Respond function takes action on detected cybersecurity incidents.

### Key Categories
- **RS.MA – Incident Management:** Incidents are managed consistent with the response plan.
- **RS.AN – Incident Analysis:** Incidents are analysed to determine the attack vector, scope, and impact.
- **RS.CO – Incident Response Reporting & Communication:** Response activities are coordinated with internal and external stakeholders.
- **RS.MI – Incident Mitigation:** Activities are performed to prevent expansion of an event and resolve the incident.

### Practical Notes
A mature Respond capability requires a documented Incident Response Plan (IRP), clearly defined roles (Incident Commander, Communications Lead, Technical Lead), and regular tabletop exercises to test procedures.

**NIST SP 800-61** (Computer Security Incident Handling Guide) provides detailed guidance for implementing this function.

---

## Function 6: Recover (RC)

### Purpose
The Recover function restores capabilities and services impaired by a cybersecurity incident.

### Key Categories
- **RC.RP – Incident Recovery Plan Execution:** Recovery plans are executed and recovery activities are coordinated.
- **RC.CO – Incident Recovery Communication:** Restoration activities are communicated to internal and external stakeholders.

### Practical Notes
Recovery is often under-invested relative to detection and response. For enterprise organisations, recovery objectives are defined as:
- **RTO (Recovery Time Objective):** How quickly must systems be restored?
- **RPO (Recovery Point Objective):** How much data loss is acceptable?

These objectives must drive backup architecture, failover design, and business continuity planning — all areas where the Security Architect and CISO have direct input.

---

## CSF 2.0 Tiers

The CSF defines four implementation tiers that describe the maturity of an organisation's cybersecurity risk management practices:

| Tier | Name | Description |
|------|------|-------------|
| 1 | Partial | Informal, reactive practices; limited risk awareness |
| 2 | Risk Informed | Risk management practices exist but may not be organisation-wide |
| 3 | Repeatable | Formal, documented practices; organisation-wide policies |
| 4 | Adaptive | Continuous improvement; organisation adapts practices based on lessons learned |

Most enterprise organisations target Tier 3 as a baseline; Tier 4 is aspirational and typically seen only in highly mature security programs.

---

## CSF and Related Frameworks

| Framework | Relationship to NIST CSF |
|-----------|-------------------------|
| ISO/IEC 27001 | International ISMS standard; maps well to CSF; more prescriptive |
| CIS Controls v8 | Provides specific technical controls that implement CSF categories |
| MITRE ATT&CK | Threat intelligence framework that informs DE and RS functions |
| Zero Trust Architecture (NIST SP 800-207) | Implements PR.AA controls in cloud and enterprise environments |
| SOC 2 | Audit framework for service organisations; aligns with Protect and Detect |

---

## Key Takeaways

1. The addition of **Govern** in CSF 2.0 reflects the maturation of cybersecurity from a purely technical discipline to a board-level governance concern.
2. Effective cybersecurity requires capability across **all six functions** — organisations that over-invest in Protect while neglecting Detect and Respond are systematically vulnerable.
3. The CSF is a **risk management framework**, not a compliance checklist. Its value comes from tailoring implementation to the specific risk profile and business context of each organisation.
4. For the CISO pathway, the Govern and Identify functions are most strategically important; technical staff implement Protect, Detect, Respond, and Recover.

---

*Notes compiled April 2026 as part of Professional Learning Plan Goal 4 — Enterprise Security Architecture Capability.*
