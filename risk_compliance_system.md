# Risk, Compliance & Legal System
## Legal Infrastructure, Risk Management, Board Governance

---

## PART 1: LEGAL INFRASTRUCTURE

### Contract Approval Tiers

| Amount / Type | Approver | Legal Review | Timeline |
|---|---|---|---|
| <$10K | Manager self-approve | Optional | Same day |
| $10K - $100K | VP + Finance | Required (standard) | 3-5 business days |
| $100K - $1M | C-Suite + CFO | Required (full review) | 1-2 weeks |
| $1M+ | CEO + Board notification | Required (full review + negotiation) | 2-4 weeks |
| Employment agreements | HR + Legal | Required | 3 business days |
| IP assignments | Legal | Required | 3 business days |
| Any contract with indemnification | Legal | Required | 5 business days |
| Any contract with exclusivity | C-Suite | Required | 1 week |

**Contract request form fields:**
- Counterparty name and entity type
- Contract type (NDA, MSA, SOW, etc.)
- Contract value and term
- Business justification
- DRI for this contract
- Date needed by

---

### Standard Contract Library

Every company needs these contracts. Do not use verbal agreements for anything.

| Contract | Purpose | When You Need It |
|---|---|---|
| NDA (Mutual) | Protect confidential information shared in both directions | Before any partnership discussion, vendor evaluation, or M&A conversation |
| NDA (One-way) | Protect your information when you're sharing with someone who isn't sharing with you | Press briefings, vendor pitches |
| MSA (Master Services Agreement) | Framework for ongoing services relationship | Any vendor providing recurring services |
| SOW (Statement of Work) | Define specific work under an MSA | Each project with a services vendor |
| Employment Agreement | Define terms of employment | All full-time employees |
| Offer Letter | Confirm offer details | All new hires (precedes full employment agreement) |
| Contractor/Consulting Agreement | Hire independent contractors | Any freelancer or consultant |
| IP Assignment Agreement | Assign IP created by employees/contractors to the company | All employees (in employment agreement) and all contractors |
| Terms of Service | Define user rights and responsibilities | Before any public product launch |
| Privacy Policy | Disclose data collection practices | Before any public product launch (legally required in most jurisdictions) |
| Revenue Share Agreement | Define rev-share terms with partners | Any affiliate or creator partnership |

---

### IP Ownership and Assignment Protocol

**Employee IP assignment:**
- Standard employment agreement includes IP assignment clause
- All work created within scope of employment belongs to the company
- Carve-outs for: pre-existing IP (documented before start date), personal projects unrelated to company business
- Any ambiguous IP brought to Legal within 30 days

**Contractor IP assignment:**
- Contractors do NOT automatically assign IP (unlike employees in most jurisdictions)
- All contractor agreements must include "work for hire" language OR explicit IP assignment clause
- If a contractor refuses to sign IP assignment, do not engage them for product-related work
- Legal reviews all contractor agreements before signing

**Open source policy:**
- Policy document required before engineers use open source in products
- Key questions: license type (permissive vs. copyleft), attribution requirements, distribution implications
- Copyleft licenses (GPL) in commercial products require Legal approval
- Maintain a registry of all open source components used

**Patent filing decision tree:**
1. Is this technology novel and non-obvious? → If no, don't file
2. Does it provide meaningful competitive advantage? → If no, consider publishing (defensive publication) instead
3. Can we afford to file and maintain? → Consider provisional patent ($2-3K) first
4. Patent application filed through patent counsel
5. Track all filed patents in IP registry

---

### Data Privacy Compliance Framework

**GDPR Key Requirements (if you have EU users):**
- [ ] Lawful basis for all data processing documented
- [ ] Privacy policy published and accessible
- [ ] Cookie consent mechanism implemented (no pre-ticked boxes)
- [ ] Data subject rights process: respond to access/deletion/portability requests within 30 days
- [ ] Data Processing Agreements (DPAs) signed with all vendors who process EU user data
- [ ] Data breach notification process: 72-hour notification to supervisory authority
- [ ] DPO (Data Protection Officer) appointed if required by your processing activities
- [ ] Records of processing activities maintained
- [ ] Privacy by design in all new product development
- [ ] Annual privacy audit

**CCPA Key Requirements (if you have California users):**
- [ ] Privacy policy discloses data categories collected and purposes
- [ ] "Do Not Sell My Personal Information" link on website (if you sell data)
- [ ] Process for honoring opt-out requests
- [ ] Process for honoring deletion requests (45 days to respond)
- [ ] No retaliation for users who exercise rights
- [ ] Annual update to privacy notice

**SOC 2 Type II Basics (five trust service criteria):**
1. **Security:** System is protected against unauthorized access (logical and physical)
2. **Availability:** System is available for operation as committed
3. **Processing Integrity:** System processing is complete, valid, accurate, timely
4. **Confidentiality:** Information designated as confidential is protected
5. **Privacy:** Personal information is collected, used, retained, disclosed, and disposed of appropriately

---

## PART 2: RISK MANAGEMENT

### Enterprise Risk Register Template

```
ENTERPRISE RISK REGISTER
Company: [Name] | Last Updated: [Date] | Owner: COO/CFO | Review Cadence: Quarterly

Risk ID | Category | Description | Probability(1-5) | Impact(1-5) | Score | Risk Level | Owner | Mitigation | Residual Risk | Review Date

R-2026-001 | Technology | Single cloud provider dependency | 2 | 5 | 10 | High | CTO | Multi-region deployment, BCP tested | Medium | 2026-04-01
R-2026-002 | People | Key person dependency (sole engineer for critical system) | 3 | 4 | 12 | High | CPO | Documentation + cross-training program | Medium | 2026-04-01
R-2026-003 | Financial | Customer concentration (>30% revenue from 1 customer) | 2 | 5 | 10 | High | CRO | Diversification target: no customer >15% | Medium | 2026-06-01
R-2026-004 | Compliance | GDPR non-compliance | 1 | 5 | 5 | Medium | CLO | Annual audit + DPO appointed | Low | 2026-07-01
```

**Risk categories:**
- Strategic: threats to business model, market position, competitive advantage
- Operational: process failures, system outages, supply chain disruption
- Financial: cash, credit, liquidity, currency, concentration risks
- Compliance/Legal: regulatory violations, litigation, IP disputes
- Reputational: brand damage, PR crises, social media incidents
- Technology: cybersecurity, system reliability, data integrity
- People: key person dependency, talent shortage, culture deterioration

---

### Business Continuity Plan Framework

**Scenario Planning (4 key scenarios):**

**Scenario 1: Office unavailable**
- Trigger: Physical office inaccessible (fire, natural disaster, pandemic)
- Response: Activate remote work protocol
- Requirements: All employees have home office capability; all systems accessible remotely; communication via Slack + video
- RTO (Recovery Time Objective): 4 hours
- RPO (Recovery Point Objective): 0 (no data loss — everything is cloud-based)

**Scenario 2: Key person loss (sudden)**
- Trigger: Unexpected departure of DRI for critical system or customer relationship
- Response: Backup DRI activated immediately
- Prevention: Every critical role has a documented backup and knowledge transfer
- Key person registry: maintained by COO, reviewed quarterly

**Scenario 3: Cyberattack / Data breach**
- See Cybersecurity Incident Response Protocol below

**Scenario 4: Major vendor failure (Tier 1 vendor goes down)**
- Trigger: Critical vendor has outage or goes out of business
- Response: Activate backup vendor (Tier 1 vendors must have identified backup)
- Prevention: No single-vendor dependency for critical systems; contracts include SLAs with penalties

---

### Cybersecurity Incident Response Protocol

**Phase 1: Preparation (ongoing)**
- All employees complete security awareness training annually
- Password manager mandated
- MFA required on all company systems
- Security contact: [email and phone] published internally
- Incident response team identified and trained

**Phase 2: Detection**
- Source: Monitoring alert, employee report, external notification
- DRI: CTO
- First action: Log it (time, who detected it, what they observed)
- Classify severity:
  - P1 (Critical): Active breach, data exfiltration occurring, or major system compromise
  - P2 (High): Suspicious activity, potential breach, system partially compromised
  - P3 (Medium): Vulnerability discovered, no active exploitation confirmed

**Phase 3: Containment**
- P1: Isolate affected systems immediately (disconnect from network if necessary)
- Preserve evidence: take snapshots before wiping
- Notify CEO, CLO, and CTO within 1 hour of P1 classification
- Do NOT announce publicly until legal reviews the communication

**Phase 4: Eradication**
- Identify root cause
- Remove malware, revoke compromised credentials, patch vulnerabilities
- Document all actions taken with timestamps

**Phase 5: Recovery**
- Restore systems from clean backups
- Verify systems are clean before reconnecting
- Monitor closely for 72 hours post-recovery

**Phase 6: Lessons Learned (within 2 weeks)**
- Post-mortem using the standard blameless post-mortem format
- Update security policies and training based on findings
- Regulatory notification if required (GDPR: 72 hours; CCPA: "expedient")

---

## PART 3: BOARD GOVERNANCE

### Board Composition Best Practices

**Optimal board size:** 7-9 members for growth-stage companies
- Below 7: Not enough diverse perspective
- Above 11: Too unwieldy; subcommittees do all the real work

**Independence requirements:**
- Majority of board should be independent (not employees or major investors)
- Audit Committee must be majority independent
- CEO should not be Board Chair at early stage (separation of powers)

**Board skills matrix (ensure coverage in these areas):**
| Skill Area | Why It Matters |
|---|---|
| Finance / Accounting | Audit oversight, financial strategy |
| Technology / Product | Product decisions, technical risk |
| Sales / Marketing / GTM | Revenue strategy, market assessment |
| Legal / Regulatory | Compliance, M&A, governance |
| HR / Talent | Compensation committee, executive assessment |
| Your Industry | Domain expertise, network, customer insight |
| Public Market Experience | For IPO-path companies |
| International | For global expansion |

**Diversity consideration:** Boards with diverse gender, ethnic, and cognitive backgrounds consistently make better decisions. This is not just ethics — it's performance.

---

### Board Committee Structure

**Audit Committee:**
- Members: 3 independent directors (1 must be "financial expert")
- Responsibilities: Financial statement oversight, internal controls, external auditor relationship, whistleblower policy
- Cadence: Meets before each board meeting + as needed

**Compensation Committee:**
- Members: 3 independent directors
- Responsibilities: CEO and executive compensation, equity plan administration, performance target setting for executive bonuses
- Cadence: Quarterly + as needed for offers

**Nominating/Governance Committee:**
- Members: 3 independent directors
- Responsibilities: Board candidate identification and evaluation, governance policies, CEO succession planning, director onboarding
- Cadence: Semi-annually + as needed

---

### Board Meeting Cadence and Materials

**Meeting frequency:**
- Early stage (<$5M ARR): Monthly board meetings
- Growth stage ($5M-$50M ARR): Quarterly board meetings + monthly written updates
- Scale stage ($50M+ ARR): Quarterly board meetings + monthly written updates

**Materials timeline:**
- D-10 (10 days before): Board package distributed
- D-5: Directors have reviewed; questions submitted to management
- D-2: Revised materials sent if significant updates
- D-0: Board meeting
- D+2: Minutes distributed for review
- D+5: Minutes approved and signed

**Board package contents (distributed D-10):**
1. Agenda (1 page)
2. Minutes from last meeting (for approval)
3. CEO letter (1-2 pages: honest narrative on state of business)
4. Financial package (per financial control system)
5. Strategic update (OKR progress, roadmap)
6. Risk register update
7. Consent items (routine approvals that don't require discussion)
8. Appendix (supporting data, deep dives)

---

### D&O and Corporate Insurance Checklist

**Required insurance for all funded companies:**
- [ ] Directors & Officers (D&O): Protects directors and officers from personal liability. Coverage: $1M-$10M depending on stage.
- [ ] General Liability: Covers bodily injury, property damage, personal injury claims
- [ ] Errors & Omissions (E&O) / Professional Liability: Covers claims that your service caused financial harm
- [ ] Cyber Liability: Covers data breaches, ransomware, privacy violations
- [ ] Employment Practices Liability (EPLI): Covers wrongful termination, discrimination, harassment claims
- [ ] Workers' Compensation: Required by law if you have employees

**Coverage level guidelines by stage:**
| Stage | D&O Coverage |
|---|---|
| Pre-revenue | $1M |
| Seed-Series A | $2-5M |
| Series B-C | $5-10M |
| Pre-IPO | $10-25M |

**Key D&O exclusions to avoid:**
- Fraud exclusion (standard — cannot be covered for intentional fraud)
- Insured vs. insured exclusion (claims brought by one officer against another)
- Watch for: prior acts exclusion if switching carriers (ensure continuity of coverage)
