# Organizational Architecture
## Fortune 100-Grade Org Design — Apple DRI Model

---

## PART 1: STRUCTURAL DESIGN

### Org Chart Framework by Company Size

#### 10 Employees — Flat + DRI
```
CEO
├── Product/Tech Lead (DRI: all product decisions)
├── Growth Lead (DRI: all revenue decisions)
└── Ops Lead (DRI: all operational decisions)
```
- No middle management. CEO is DRI for company strategy and culture.
- Every person owns a domain completely.

#### 100 Employees — Functional Pods
```
CEO
├── CPO → Product Pod (PM, Design, Engineering)
├── CTO → Platform Pod (Infra, Security, Data)
├── CMO → Growth Pod (Marketing, Content, Partnerships)
├── VP Sales → Revenue Pod (AEs, SDRs, CS)
└── COO → Ops Pod (Finance, HR, Legal)
```
- Pods are self-contained. Cross-pod dependencies documented in DRI matrix.
- Each pod has ONE DRI. Pods max 8 people (two-pizza rule).

#### 1,000 Employees — Division + Pod Matrix
```
CEO
├── Divisions (5-7 max, each led by SVP/VP)
│   ├── Each Division → 3-6 Teams
│   └── Each Team → 2-4 Pods
└── Corporate Functions (Finance, Legal, HR, IT)
```

#### 10,000 Employees — Business Unit Model
```
CEO
├── Business Units (P&L owners, SVP/EVP level)
│   ├── Each BU operates as semi-autonomous company
│   └── Shared services from Corporate (Finance, Legal, HR, IT, Security)
└── Corporate Strategy, M&A, Investor Relations (C-Suite direct)
```

---

### DRI Assignment Matrix

The DRI is the ONE person accountable for a decision or deliverable. Not the committee. Not the team. One person.

**DRI Rules:**
1. Every project, product, process, and decision has exactly ONE DRI
2. DRI is responsible for the outcome, not just the activity
3. DRI can delegate tasks but cannot delegate accountability
4. If you can't name the DRI in 5 seconds, there isn't one — fix that now

**DRI Assignment Template:**

| Domain | DRI | Backup | Last Updated |
|---|---|---|---|
| Company Strategy | CEO | Board | Quarterly |
| Annual Budget | CFO | COO | Annual |
| Product Roadmap | CPO | VP Product | Monthly |
| Engineering Releases | CTO | VP Engineering | Per-release |
| Hiring (each role) | Hiring Manager | Recruiter | Per-opening |
| [Project Name] | [Name] | [Name] | [Date] |

**DRI Conflict Resolution Protocol:**
1. **Hour 0:** DRI conflict identified — both parties document their position in writing (1 paragraph each)
2. **Hour 4:** Direct conversation between the two DRIs to resolve. 80% of conflicts end here.
3. **Hour 8:** If unresolved, escalate to the shared manager with both written positions
4. **Hour 24:** Shared manager makes the call. Decision is final. Documented in decision log.
5. **No exceptions:** Every conflict resolved within 24 hours. Culture does not tolerate unresolved ownership disputes.

---

### Decision Rights Framework (Evolved RACI)

Traditional RACI creates committees. This framework creates clarity.

**DACI Model:**
- **D — Driver:** The DRI. Makes the decision. One person only.
- **A — Approver:** Must sign off before decision is final. Usually one level up from Driver.
- **C — Consulted:** Must be consulted before decision. Input required, not optional. 2-5 people max.
- **I — Informed:** Told after decision is made. No input required.

**DACI Decision Template:**

| Decision | Driver (DRI) | Approver | Consulted | Informed | Deadline |
|---|---|---|---|---|---|
| Hire VP Engineering | CEO | Board | CPO, CTO, CFO | All staff | [Date] |
| Q3 Marketing Budget | CMO | CFO | VP Sales, CEO | Marketing team | [Date] |
| Product Feature Cut | CPO | CEO | CTO, VP Sales | Engineering | [Date] |
| Vendor Contract >$100K | Dept VP | CFO + C-Suite | Legal | Finance team | [Date] |

**Conflict Resolution — 24-Hour Rule:**
- Any DACI dispute escalates to the Approver immediately
- Approver has 24 hours to make a binding decision
- Decision documented in the Decision Log with rationale
- No revisiting decisions without new material information

---

### Two-Pizza Team Rule

**Definition:** A team should be small enough to be fed by two pizzas. In practice: **3-8 people**.

**Why it works:**
- Communication paths = n(n-1)/2. At 8 people = 28 paths. At 12 people = 66 paths.
- Accountability diffuses past 8 people
- Meetings become unmanageable past 8

**Team Size Governors:**
| Team Size | Status | Action Required |
|---|---|---|
| 1-2 | Under-resourced | Add a person or merge with adjacent team |
| 3-5 | Optimal (small team) | None |
| 6-8 | Optimal (full team) | None |
| 9-10 | Warning | Plan to split or identify removals |
| 11+ | Critical | Split into two teams within 30 days |

**Exceptions to the rule:**
- Sales territories: pod model doesn't apply to individual contributors with quotas
- Customer support: volume-based scaling, not two-pizza rule
- Manufacturing/operations: workflow-based sizing

**How to split a team:**
1. Identify the two largest domains of work within the team
2. Assign a DRI to each domain
3. Split the team along domain lines
4. Establish a formal interface between the two new teams (weekly sync, shared OKR)

---

### Cross-Functional Team Formation Protocol

Apple assembles hardware + software + design into unified pods. Here's how to replicate it.

**When to form a cross-functional team:**
- Project requires >2 functional areas to deliver
- Duration >6 weeks
- Revenue or product impact >$1M or strategic priority

**Formation Steps:**
1. **Name the DRI** — not a committee, one person owns the outcome
2. **Define the mission** — one sentence, specific outcome, time-bound
3. **Identify required functions** — which disciplines are mandatory vs. optional
4. **Pull talent** — DRI requests specific individuals from functional leads (not just "someone from engineering")
5. **Set operating cadence** — weekly pod sync, bi-weekly stakeholder update
6. **Define the exit** — when is this team dissolved? What does done look like?
7. **Document in DRI matrix** — add the pod and its DRI

**Cross-Functional Pod Template:**
```
Mission: [One sentence]
DRI: [Name]
Duration: [Start] → [End]
Members:
  - Engineering: [Name] (20% time)
  - Design: [Name] (50% time)
  - Marketing: [Name] (30% time)
  - Finance: [Name] (10% time)
Operating Cadence: Monday 10am, 25 minutes
Success Criteria: [Measurable outcome]
Exit Criteria: [What ends this team]
```

---

## PART 2: LEADERSHIP TIERS

### Tier 1: C-Suite Operating Cadence

**Who is in the C-Suite:**
CEO, COO, CFO, CPO, CTO, CMO, CLO (Chief Legal Officer)

**C-Suite Operating Rhythm:**
| Cadence | Format | Duration | DRI | Output |
|---|---|---|---|---|
| Daily standup (optional) | Slack async | 5 min | COO | Blockers surfaced |
| Weekly leadership sync | In-person/video | 60 min | CEO | Decisions documented |
| Monthly operating review | In-person | 3 hours | COO | MOR document |
| Quarterly business review | Offsite | Full day | CEO | QBR deck + decisions |
| Annual planning | Offsite 2 days | 2 days | CEO | Annual plan approved |

**C-Suite Decision Rights:**
| Decision Type | Authority |
|---|---|
| Company strategy | CEO (board approval for major pivots) |
| Annual budget | CFO + CEO (board approval) |
| Executive hiring/firing | CEO (board notification for C-level) |
| Spend >$1M | C-Suite unanimous + board notification |
| M&A | CEO + Board approval |
| Pricing strategy | CPO + CMO + CFO |
| Product roadmap | CPO (CEO has veto) |

**5 Behavioral Expectations for C-Suite:**
1. You operate on a 3-year time horizon while executing in the present quarter
2. You resolve conflicts between your organization and adjacent functions within 24 hours — never escalate to CEO what you can resolve peer-to-peer
3. You make fewer, better decisions — delegation is your primary output
4. You build your replacement — your succession plan is always 12 months from being activated
5. You protect the culture — you fire fast when someone violates values, regardless of performance

---

### Tier 2: VP/SVP Governance Model

**Span of control:** 4-8 direct reports (Directors or senior ICs)
**Time horizon:** 12-18 months
**Primary output:** Systems and teams, not individual work

**VP Decision Rights:**
| Decision | Authority |
|---|---|
| Headcount within approved budget | Yes |
| Spend up to $100K | Yes |
| Team structure/org design | Yes (notify C-Suite) |
| Vendor selection <$100K | Yes |
| Performance ratings for directs | Yes |
| Promotion to Director | Yes (C-Suite approval for senior Director) |

**VP Escalation Triggers (must escalate to C-Suite):**
- Spend >$100K unplanned
- Cross-functional conflict not resolved at Director level within 48 hours
- Attrition of a critical role (sole owner of critical system/relationship)
- Legal/compliance risk identified
- Missed quarterly target by >20%

**5 Behavioral Expectations for VP/SVP:**
1. You are a force multiplier — your team's output is 10x yours, or you're doing it wrong
2. You own your P&L — you know your cost structure, headcount cost, and ROI on every investment
3. You communicate proactively upward — no C-Suite leader hears bad news from someone else first
4. You develop Directors — you have a documented development plan for each direct report
5. You have strong opinions, loosely held — you advocate hard for your position, then commit fully once the decision is made

---

### Tier 3: Director-Level Execution Layer

**Span of control:** 4-8 direct reports (Managers or senior ICs)
**Time horizon:** 6-12 months
**Primary output:** Predictable, high-quality execution of defined programs

**Director Decision Rights:**
| Decision | Authority |
|---|---|
| Team task assignment | Yes |
| Spend up to $10K | Yes |
| Interview/hire (with VP approval) | Yes |
| Performance feedback and coaching | Yes |
| Process design within their domain | Yes |
| Vendor selection <$10K | Yes |

**5 Behavioral Expectations for Directors:**
1. You eliminate ambiguity — every project your team works on has a clear outcome, timeline, and DRI
2. You are the quality gate — you personally review critical outputs before they leave your org
3. You manage up effectively — your VP never has to ask for status; you provide it proactively
4. You resolve conflicts within your team same-day and across teams within 48 hours
5. You grow ICs into senior ICs and senior ICs into managers

---

### Tier 4: Individual Contributor Excellence Standards

**IC Levels:**

| Level | Title Examples | Scope | Autonomy | Impact |
|---|---|---|---|---|
| IC1 | Associate, Junior | Assigned tasks, defined scope | Low — needs daily guidance | Individual task |
| IC2 | Mid-level | Projects with guidance | Medium — weekly check-ins | Feature or campaign |
| IC3 | Senior | Complex projects, some ambiguity | High — bi-weekly check-ins | Team-level |
| IC4 | Staff/Lead | Org-wide initiatives, sets direction | Very High — monthly check-ins | Organization |
| IC5 | Principal | Cross-company impact, defines standards | Autonomous | Company-level |
| IC6 | Distinguished | Industry-level impact | Fully autonomous | Industry |
| IC7 | Fellow | Defines the field | Fully autonomous | Field-defining |

**5 Behavioral Expectations for All ICs:**
1. You own your work end-to-end — you don't deliver code, you deliver outcomes
2. You communicate blockers immediately — your manager hears about blockers before they become delays
3. You have strong opinions and voice them in the right forum — silence is not professionalism
4. You make your teammates better — peer reviews, knowledge sharing, documentation
5. You know the business — you understand how your work connects to company revenue and strategy

---

## PART 3: ANTI-PATTERNS

### Top 10 Org Design Mistakes

1. **DRI by committee** — "The team owns it" means no one owns it. Always name one person.
2. **Too many layers** — More than 5 reporting layers from CEO to IC means decisions die in transit. Flatten.
3. **Matrix org without clear primacy** — If an IC reports to two managers equally, they report to no one. One manager is primary.
4. **Function-first, not mission-first** — Organizing purely by function (all engineers together, all designers together) slows cross-functional execution. Balance functional homes with mission-based pods.
5. **Growing headcount to solve problems** — Headcount adds communication overhead. Solve with process first, people second.
6. **Promoting great ICs into bad managers** — Managing is a different skill. Create IC career paths to prevent this.
7. **Span of control too wide** — A VP with 15 directs manages no one. Cap at 8.
8. **Span of control too narrow** — A Director with 1 direct is an overpaid IC. Minimum 3.
9. **No succession planning** — Every key role has exactly one human who can do it. That's a single point of failure.
10. **Reorgs as a management substitute** — Reorgs should be rare and strategic. If you reorg more than once a year, you're avoiding the real problem: people or strategy.

### Committee Decision Traps
- **HIPPO effect:** Highest Paid Person's Opinion dominates. Counter with anonymous polling before group discussion.
- **Analysis paralysis:** Committees gather data forever. Set a decision deadline at meeting start.
- **Consensus requirement:** Consensus is not required. Commitment is. Make the decision, require commitment, not agreement.

### Matrix Org Failure Modes
- Functional manager and project manager give conflicting direction → IC loses. Solution: project manager has primacy for duration of project.
- Performance review by functional manager who doesn't see day-to-day work → Solution: project DRI provides input to functional manager's review.
- IC serves on too many pods simultaneously → Cap at 2 pods max per IC.
