# Implementation Roadmap
## 90-Day Activation Plan + Scaling Guide

---

## 90-DAY ACTIVATION PLAN

### Days 1-30: Foundation

**Week 1: Org Structure + DRI Assignments**

Day 1-2: Leadership alignment
- [ ] CEO and C-Suite read the full Company OS (org_architecture.md through this document)
- [ ] CEO designates one person as "Chief of Staff" for OS implementation (or owns it directly)
- [ ] Schedule all Week 1-4 activities on the calendar now

Day 3-4: Org chart and DRI matrix
- [ ] Draw the current org chart (who reports to whom)
- [ ] Identify every critical process, product, and project that currently has no named DRI
- [ ] Assign DRIs to all unowned items (use org_architecture.md DRI matrix template)
- [ ] Publish the DRI matrix to the whole company

Day 5: Communication
- [ ] CEO sends all-company memo: "Here is how we're going to operate" (use comms_system.md memo format)
- [ ] Announce the Company OS exists and where to find it

**Week 2: Financial Controls**

Day 8-9:
- [ ] CFO reviews current budget against ZBB framework
- [ ] Identify any spend without an approved DRI
- [ ] Publish vendor spend approval tiers (financial_control_system.md) to all managers

Day 10-11:
- [ ] Activate weekly flash report (template in financial_control_system.md)
- [ ] First flash report sent to C-Suite

Day 12:
- [ ] Budget owner assignments confirmed for every department
- [ ] Month-end close checklist adopted by Finance

**Week 3: Talent Framework Published**

Day 15-16:
- [ ] HR and CPO/COO define job levels for current team (IC1-IC7, M1-M5)
- [ ] Every current employee assigned a level (do this privately first; communicate after calibration)

Day 17-18:
- [ ] Calibration session: leadership aligns on level assignments
- [ ] Compensation band check: are current salaries consistent with levels?

Day 19:
- [ ] Individual managers have 1:1 with each direct to share their level
- [ ] Framing: "This is where you are and here's what the next level looks like"

**Week 4: OKR Draft**

Day 22-23:
- [ ] CEO drafts company-level OKRs for current quarter (or next quarter if mid-quarter)
- [ ] Uses strategic_planning_system.md OKR template

Day 24:
- [ ] C-Suite reviews and challenges OKRs: are these the right 3? Are KRs measurable?

Day 25:
- [ ] OKRs socialized with VPs: do these cascade properly?

**Month 1 Success Criteria:**
- [ ] Every project has a named DRI
- [ ] Weekly flash report is live and being sent
- [ ] All employees know their level
- [ ] Draft company OKRs exist and have been reviewed by C-Suite
- [ ] Vendor spend approval tiers are published and understood

---

### Days 31-60: Systems

**Week 5-6: OKR Finalization and Cascade**

Day 31-35:
- [ ] Company OKRs finalized and published to all employees
- [ ] VPs draft division OKRs using cascade rules (strategic_planning_system.md)
- [ ] Cascade verification: every company KR has a division owner

Day 36-40:
- [ ] Team OKRs drafted by Directors with team input
- [ ] All OKRs reviewed for alignment: no team OKR should conflict with company OKR
- [ ] OKR all-hands: CEO presents company OKRs, VPs present division OKRs

**Week 7: Ops Tracker Live**

Day 43-44:
- [ ] ops_tracker.py set up in the project directory
- [ ] All active projects logged with: DRI, deadline, budget, status, priority

Day 45-46:
- [ ] Every project over 2 weeks of work has a logged risk register entry
- [ ] At-risk projects identified and escalated

Day 47:
- [ ] First weekly ops digest generated and sent to C-Suite

**Week 8: Talent Tracker Live**

Day 50-51:
- [ ] talent_tracker.py set up
- [ ] All current employees logged with level, department, tenure, manager

Day 52-53:
- [ ] First attrition analysis run: who left in the last 12 months and why?
- [ ] Flight risks identified and flagged in the system

Day 54:
- [ ] First talent health report generated
- [ ] VP level discussions on any red flags

**Month 2 Success Criteria:**
- [ ] All OKRs set and cascaded to team level
- [ ] ops_tracker.py live with all projects logged
- [ ] talent_tracker.py live with all employees logged
- [ ] Weekly ops digest sent for 2 consecutive weeks
- [ ] First talent health report reviewed by C-Suite

---

### Days 61-90: Culture

**Week 9-10: Meeting Protocols**

Day 61:
- [ ] CEO announces new meeting protocols at all-hands (comms_system.md)
- [ ] Calendar defaults changed company-wide to 25/50 min
- [ ] DRI required on all meeting invites — calbot rejects invites without DRI in title (if technically feasible)

Day 62-70:
- [ ] Each VP audits their team's recurring meetings
- [ ] Cancel all recurring meetings for 2 weeks (meeting audit protocol)
- [ ] Restart only what's essential with the new format

Day 71-75:
- [ ] Async-first protocol published
- [ ] Channel rules (Slack vs. email vs. wiki) published and trained

**Week 11: Comms Architecture + Knowledge Base**

Day 76-77:
- [ ] Company wiki structure created (comms_system.md architecture)
- [ ] First 10 pages published: mission, values, org chart, OKRs, decision log, product roadmap, expense policy, meeting rules, onboarding guide, contact directory

Day 78-79:
- [ ] Decision log seeded with last 10 major company decisions
- [ ] Each C-Suite member documents their key recent decisions

Day 80:
- [ ] Onboarding knowledge path created for each key role
- [ ] Next new hire will follow the documented path

**Week 12: First Reports + 90-Day Retrospective**

Day 81-84:
- [ ] company_os.py initialized and health score generated
- [ ] First monthly board report compiled using financial + talent + ops data
- [ ] Board report distributed (or retained for next board meeting)

Day 85-87:
- [ ] 90-day retrospective: what worked, what didn't in this rollout
- [ ] CEO leads a C-Suite session: "What should we keep, modify, or drop from the Company OS?"
- [ ] company_os.py health score reviewed: what's red and why?

Day 88-90:
- [ ] Company OS updated based on retrospective (it's a living document)
- [ ] Q2 implementation priorities identified
- [ ] All-hands: "Here's what we built and why it matters"

**Month 3 Success Criteria:**
- [ ] 30% fewer meetings (verified by calendar audit)
- [ ] Company wiki has >20 pages with real content
- [ ] Decision log has >10 entries
- [ ] First board report generated and reviewed
- [ ] Company health score calculated and baselined
- [ ] 90-day retro completed and OS updated

---

## CHANGE MANAGEMENT PROTOCOL

### Stakeholder Mapping

**Power vs. Interest Grid:**

| | Low Interest | High Interest |
|---|---|---|
| **High Power** | Manage closely (brief regularly, get their buy-in) | Key stakeholders (partner deeply, involve in design) |
| **Low Power** | Monitor (keep informed, minimal effort) | Keep satisfied (keep informed, address concerns) |

**Typical stakeholder map for OS rollout:**
- **Key stakeholders (High Power, High Interest):** CEO, COO, VP Engineering, VP Sales
- **Manage closely (High Power, Low Interest):** Board members, CFO (if focused on financials only)
- **Keep satisfied (Low Power, High Interest):** Middle managers, senior ICs with tenure
- **Monitor (Low Power, Low Interest):** New employees, junior ICs

**Buy-in sequencing:**
1. CEO must be the visible champion — if it looks like the COO's project, it will fail
2. C-Suite alignment before VP rollout — VPs should hear about this from their CEO, not from a memo
3. VP enablement before manager rollout — give VPs the tools to explain it to their teams
4. Manager coaching before IC communication — managers should be able to answer "why are we doing this?"

---

### Top 8 Resistance Objections + Responses

**Objection 1:** "We're too small for this — we don't need all this structure."
**Response:** "We're implementing the 20% of this that prevents the 80% of problems that kill startups at scale: unclear ownership, financial surprises, and talent failures. We're not implementing everything — just what prevents compounding problems."

**Objection 2:** "This will slow us down."
**Response:** "Ambiguity slows us down. Unclear DRIs, undocumented decisions, and ad hoc processes slow us down. This accelerates us by removing the coordination overhead that happens informally anyway — just badly."

**Objection 3:** "We already have a system that works."
**Response:** "Great — we're codifying what works, not replacing it. Show me where it's documented." [Usually silence.] "This is us writing it down so it scales beyond the people who currently carry it in their heads."

**Objection 4:** "OKRs don't work — I've seen them fail before."
**Response:** "OKRs executed as a reporting checkbox fail. OKRs connected to real prioritization decisions and resource allocation work. The difference is whether leadership uses them to decide what NOT to do."

**Objection 5:** "I don't want to write memos — I'm not a writer."
**Response:** "Writing is thinking. If you can't write a clear memo, you don't have a clear idea yet. We're not grading prose — we're checking for clear thinking. The memo template makes this easy."

**Objection 6:** "The DRI model doesn't work for collaborative decisions."
**Response:** "Collaboration and DRI are not opposites. DRI means one person is accountable for the outcome. Everyone else can contribute input. We're preventing the situation where a decision fails because everyone assumed someone else was responsible."

**Objection 7:** "This is just more bureaucracy."
**Response:** "Bureaucracy is process that exists for its own sake. Every element of this OS serves a business outcome. Show me one element that doesn't — we'll remove it."

**Objection 8:** "We don't have time to implement this."
**Response:** "We don't have time not to. The cost of unclear ownership, financial surprises, and talent departures is enormous. The implementation is 30-60 minutes per week for 90 days. The ROI is permanent."

---

## SCALING GUIDE

### 10 Employees — Minimal Viable OS

**Implement:**
- DRI for every project and decision (5 min to set up)
- Weekly flash report (template takes 30 min/week)
- Job levels for current team (half day)
- Decision log (5 min per decision)
- Meeting rules (immediately enforceable)

**Skip:**
- Formal OKR system (too much overhead for 10 people — use a simple priority list)
- Board committees (informal board is fine)
- Full HR system (use common sense + basic policies)
- ZBB (budget is simple enough to manage informally)

---

### 50 Employees — Core OS Active

**Add to the 10-person system:**
- Company OKRs (3 max) cascaded to teams
- Weekly all-hands (required at this size — people lose context)
- Formal job leveling and compensation bands
- Performance reviews (quarterly check-ins minimum)
- First culture pulse survey
- ops_tracker.py for all projects >2 weeks
- Meeting taxonomy and pre-read requirements

**Org structure:** Functional pods, no more than 3 management layers

---

### 100 Employees — Inflection Point

**What changes at 100:**
- Informal communication breaks down — people don't know each other
- Culture requires active maintenance (pulse surveys, all-hands, manager training)
- Financial controls need tightening (more ways for spend to leak)
- Recruiting needs a formal process (Bar Raiser model critical)
- Middle management layer emerges — requires Director-level management training

**Add:**
- Bar Raiser program for hiring
- Formal calibration sessions for performance reviews
- QBR structure (too much happening quarterly for a monthly review to capture it all)
- Internal SLAs between teams (friction increases at this size)
- Company wiki becomes critical (institutional knowledge can't live in heads)

---

### 500 Employees — Enterprise Layer

**What changes at 500:**
- Business unit structure makes sense (if multi-product)
- Board committees become mandatory
- Legal and compliance infrastructure must be robust
- Dedicated HR/People team required (not just HR as an admin function)
- Finance team needs a Controller + FP&A function
- Security posture must be enterprise-grade (SOC 2 audit)

**Add:**
- Full enterprise risk register with quarterly board review
- SOC 2 Type II certification process
- Dedicated legal counsel (in-house for contracts, outside counsel for litigation/M&A)
- Executive coaching program for VPs
- Succession planning documented for every M4+ role
- M&A readiness if relevant (financial reporting, data room)

---

### 1,000+ Employees — Full Fortune 100 Activation

**What changes at 1,000:**
- All 10 modules of the Company OS are fully active
- Dedicated CoS (Chief of Staff) or Business Operations function owns OS maintenance
- Governance is as important as execution
- Investor relations and board management become major CEO time commitments
- Cultural transmission requires active programs (not just values posters)
- Innovation requires protection from the core (Skunkworks protocol critical)

**The OS at 1,000+ is maintained, not built.** The work shifts from "setting up the system" to "running the system" and "continuously improving the system."

---

## SUCCESS METRICS FOR THE OS ITSELF

How do you know the Company OS is working?

| Metric | Baseline | Target | Measurement |
|---|---|---|---|
| Decision speed | Time from "decision needed" to "decision made" | 50% reduction | Decision log timestamps |
| OKR achievement rate | Current rate | 70% of KRs at 0.7+ | Quarterly OKR grades |
| Meeting hours per IC per week | Current hours | <8 hours/week | Calendar analytics |
| Regrettable attrition | Current rate | <10% annually | talent_tracker.py |
| Financial surprise events | # of >10% budget variances | <2 per quarter | financials_dashboard.py |
| Time to close a role | Current days | <45 days average | talent_tracker.py |
| Company health score | Initial baseline | 75+ within 12 months | company_os.py |
