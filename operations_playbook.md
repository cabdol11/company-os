# Operations Playbook
## Meeting Architecture, Project Execution, Supply Chain Thinking

---

## PART 1: MEETING ARCHITECTURE

### Meeting Taxonomy — 4 Types, 4 Rule Sets

#### Type 1: Decision Meeting
**Purpose:** Make a specific decision
**Max attendees:** 5 people
**Required elements:**
- Decision to be made stated explicitly in the calendar invite
- DRI named in invite title (e.g., "Pricing Model Decision — DRI: Sarah Chen")
- Pre-read with recommendation distributed 24 hours before
- If pre-read not sent 24 hours before, meeting is cancelled and rescheduled
**Rules:**
- No one speaks without having read the pre-read
- DRI presents recommendation first (not problem — recommendation)
- Discussion: 60% of time on disagreements, not on explaining what everyone already read
- Decision documented in writing within 1 hour of meeting ending
- Decision stored in Decision Log with rationale
**Duration:** 25 minutes. Never more.

#### Type 2: Alignment Meeting
**Purpose:** Ensure key stakeholders understand and can execute a direction already decided
**Max attendees:** 15 people
**Required elements:**
- Agenda distributed 24 hours before
- Clear statement of what was decided and why (not open for re-debate)
- Action items with DRIs and deadlines
**Rules:**
- No decisions are made in this meeting
- "I don't agree" is acknowledged and noted; it does not reopen the decision
- Questions about implementation are welcome; questions about the decision itself go to the DRI's manager
**Duration:** 25 or 50 minutes

#### Type 3: Brainstorm Meeting
**Purpose:** Generate options or solutions to a problem
**Max attendees:** 8 people
**Required elements:**
- Problem statement distributed 24 hours before
- Dedicated facilitator named (not the most senior person in the room)
- No-judgment phase: ideas captured without evaluation for first 20 minutes
**Rules:**
- Diverge before you converge: no evaluation during idea generation
- Facilitator cuts off analysis paralysis
- Output: ranked short-list of 3-5 ideas with next steps
- No HiPPO effect: facilitator cold-calls quieter voices before loudest voices
**Duration:** 50 minutes

#### Type 4: Status Meeting
**Challenge first:** Could this be an async update? If yes, cancel the meeting.
Status meetings exist only when:
- Genuine coordination is needed (not just information sharing)
- Blockers need live discussion to resolve
- High-stakes week where real-time alignment matters

**If status meeting must exist:**
- Max 25 minutes
- Each person has 2 minutes: What did you complete? What are you doing next? What are you blocked on?
- No elaborating beyond 2 minutes — blockers get a follow-up 1:1, not meeting time
- Async alternative: Slack thread or shared Notion doc updated daily

---

### Meeting Rules — Non-Negotiable

**25 or 50 minutes. Never 30 or 60.**
Why: 30 and 60-minute defaults create back-to-back meetings with no transition time. 25 and 50 minutes give people 5-10 minutes between meetings. This is not a suggestion.

How to enforce:
- Calendar invites default to 25 min (change your calendar settings)
- "It ran long" is a facilitation failure, not a schedule failure
- If a meeting consistently runs over, the agenda is wrong

**Pre-read is not optional:**
- No pre-read = no meeting (cancel and reschedule)
- Pre-read must be a document, not a blank calendar invite
- Minimum pre-read: one paragraph with context and a clear ask

**DRI named in every invite:**
- Format: "Topic — DRI: [Name]"
- If you can't name a DRI, the meeting shouldn't happen yet

**Decisions documented within 1 hour:**
- DRI sends a written summary to all participants and relevant stakeholders
- Format: "We decided X because Y. DRI is Z. Next step is W by [date]."
- Stored in Decision Log

---

### Weekly All-Hands Template (45 min)

```
WEEKLY ALL-HANDS
Every [Day] at [Time] | Facilitator: [CEO or rotating leader]

00:00 — Wins (10 min)
  - CEO shares 1-2 company wins from the past week
  - One team is spotlighted (rotating) to share their win

00:10 — Metrics dashboard (5 min)
  - One slide: revenue, growth, key product metric, NPS or equivalent
  - Trend line visible (up/flat/down with context)
  - No spin: if a metric is down, say why and what's being done

00:15 — Priority update (10 min)
  - Status of each company priority: Green / Yellow / Red
  - Red = explanation of what happened and what's changing

00:25 — New information (5 min)
  - Anything the team needs to know: new hires, departures, partnerships, product launches

00:30 — Q&A (12 min)
  - Questions submitted async before the call (anyone can ask anything)
  - CEO answers. Honest answers. "I don't know" is acceptable. "I can't share that yet" is acceptable. Deflecting is not.
  - 2 minutes for live questions

00:42 — One thing (3 min)
  - CEO or rotating leader leaves the team with one idea, challenge, or reflection

00:45 — Hard stop
```

---

### Async-First Protocol

**These things NEVER need a meeting:**
- Status updates (use Slack or a shared doc)
- FYI announcements (use email or Slack)
- Sharing a document for review (use Notion or Drive with comments)
- Collecting feedback with no urgency (use async comment threads)
- Simple decisions where one person has clear authority (DRI just decides)
- Brainstorming where participants don't need each other's real-time reactions (use a shared doc for 48 hours, then synthesize)

**Async tools and their uses:**
| Tool | Use For |
|---|---|
| Slack | Quick questions, urgent alerts, social, short discussions |
| Email | External communication, formal notices, large group FYI |
| Notion / Wiki | Documents, SOPs, decisions, knowledge base |
| Loom / video | Walkthroughs, demos, async presentations |
| Shared doc | Collaborative editing, feedback collection |
| Meetings | Decisions requiring live discussion, complex conflict resolution, relationship-building |

**30% Meeting Reduction Protocol (30 days):**
1. Week 1: Each manager audits their calendar. Flag every recurring meeting.
2. Week 2: Cancel all recurring meetings. Replace with async updates for 2 weeks.
3. Week 3: Restart only the ones where something broke without the meeting.
4. Week 4: For every meeting restarted, document exactly why it must be synchronous.
Result: Typically 30-40% of meetings don't come back.

---

## PART 2: PROJECT EXECUTION FRAMEWORK

### Project Intake Form

Every project above 1 week of work requires a completed intake form before resources are allocated.

```
PROJECT INTAKE FORM
Submitted by: [Name] | Date: [Date] | Status: Pending Approval

PROJECT BASICS
Name: [One memorable name]
DRI: [One person responsible for the outcome]
Department: [Primary owning department]
Estimated start: [Date]
Estimated end: [Date]
Priority: [1-Critical / 2-High / 3-Medium / 4-Low]

PROBLEM STATEMENT
What problem are we solving? (2-3 sentences)

Who is affected if we don't solve it?

PROPOSED SOLUTION
What are we building/doing? (2-3 sentences)

What are we explicitly NOT doing? (scope boundary)

SUCCESS CRITERIA
How will we know this project succeeded?
Metric 1: [Measurable]
Metric 2: [Measurable]

RESOURCES REQUIRED
Headcount: [Who, for how long, % of time]
Budget: $[Amount]
Dependencies: [Teams or systems this depends on]

RISKS
Top risk: [What could go wrong]
Mitigation: [What we'll do about it]

APPROVER: [VP or C-Suite who approves this] | Approval date: [Date]
```

---

### Sprint Planning Protocol (2-Week Sprints)

**Sprint ceremonies:**
| Ceremony | When | Duration | Attendees | Output |
|---|---|---|---|---|
| Sprint Planning | Monday, Week 1 | 90 min | Full team | Sprint backlog committed |
| Mid-sprint check | Wednesday, Week 1 | 25 min | Full team | Blockers surfaced |
| Sprint Review | Friday, Week 2 | 50 min | Team + stakeholders | Demo of completed work |
| Retrospective | Friday, Week 2 | 50 min | Team only | 1-3 process improvements |

**Sprint backlog rules:**
- Only DRI assigns items to sprint. No self-assignment without DRI awareness.
- Each item has a clear definition of done before sprint starts
- Capacity: 80% of theoretical max. 20% buffer for unplanned work.
- If capacity is exceeded mid-sprint, cut scope — never crunch

**Definition of done (minimum standard for all sprint items):**
- Work complete and reviewed by at least one peer
- Documentation updated if needed
- DRI has verified the output meets success criteria
- Deployed or delivered to agreed destination

---

### 6-Week Shape Up Cycle (Alternative to Sprints)

Basecamp's Shape Up methodology — better for product teams with less defined work.

**Phases:**
1. **Shaping (2 weeks, leadership):** Define the problem, rough solution, appetite (how much time), risks. Output: a Pitch document.
2. **Betting (1 day):** Leadership reviews pitches. Bet on 2-3 for the next cycle. Unbet pitches go to "maybe later" (no graveyard — they can come back).
3. **Building (6 weeks, team):** Teams have full autonomy to solve the problem within their appetite. No interruptions. No scope creep.
4. **Cooldown (2 weeks):** No scheduled work. Fix bugs, explore ideas, process what was learned.

**Pitch document template:**
```
SHAPE UP PITCH
Title: [Name]
Author: [Name] | Date: [Date]
Appetite: [2 weeks / 6 weeks]

PROBLEM: [What are users struggling with? Real examples.]

SOLUTION: [Rough sketch of the solution — not a spec, but clear enough to bet on]

RABBIT HOLES: [What could go wrong if we're not careful?]

NO-GO: [What are we explicitly not doing in this cycle?]

SUCCESS: [How do we know this worked?]
```

---

### Risk Register Template

**Risk Score = Probability (1-5) × Impact (1-5) = 1-25**

| Score | Level | Action |
|---|---|---|
| 20-25 | Critical | Immediate escalation to VP/C-Suite. Mitigation plan within 24 hours. |
| 15-19 | High | VP notified. Mitigation plan within 1 week. Weekly monitoring. |
| 8-14 | Medium | DRI owns mitigation. Bi-weekly monitoring. |
| 4-7 | Low | Documented. Monthly review. |
| 1-3 | Minimal | Logged only. |

**Risk Register:**
```
PROJECT RISK REGISTER
Project: [Name] | DRI: [Name] | Last Updated: [Date]

Risk ID | Description | Category | P(1-5) | I(1-5) | Score | Owner | Mitigation | Status
R01 | [Description] | Technical | 3 | 4 | 12 | [Name] | [Plan] | Open
R02 | [Description] | Resource | 2 | 5 | 10 | [Name] | [Plan] | Mitigated
```

---

### Post-Mortem Template (Blameless)

```
POST-MORTEM REPORT
Incident/Project: [Name]
Date of Incident/Completion: [Date]
Post-Mortem Date: [Date] (within 1 week of incident)
Facilitator: [Name — NOT the DRI, to reduce defensiveness]
Attendees: [List]

WHAT HAPPENED (facts only, no blame)
Timeline: [Chronological list of events]
Impact: [Who was affected, what broke, for how long, what it cost]

ROOT CAUSE ANALYSIS (5 Whys)
Why did X happen? → Because Y
Why did Y happen? → Because Z
Why did Z happen? → Because W
Why did W happen? → Because V
Why did V happen? → [Root cause]

WHAT WENT WELL (even in failures, something worked)
1.
2.

WHAT CAN BE IMPROVED
1. [Specific system or process, not a person]
2.
3.

ACTION ITEMS
Action | DRI | Deadline | Status
[Description] | [Name] | [Date] | Open

LESSONS LEARNED (to be added to company lessons database)
One sentence: [The thing we'll do differently]
```

---

## PART 3: SUPPLY CHAIN THINKING

### Company Process Inventory Template

Every recurring process in the company should be documented here.

```
PROCESS INVENTORY
Last Updated: [Date] | Owner: COO

Process Name | Department | DRI | Frequency | Cycle Time | Defect Rate | Cost/Run | Score(1-10)
Weekly payroll | Finance | CFO | Weekly | 4 hours | 0.1% | $200 | 8
Customer onboarding | Customer Success | VP CS | Per customer | 3 days | 8% | $500 | 5
Sales proposal | Sales | VP Sales | Per opportunity | 2 days | 15% | $1,200 | 4
```

**Efficiency Score Methodology:**
- 1-3: Broken. High defect rate, high cost, inconsistent output. Fix immediately.
- 4-6: Functional but improvable. Document, then optimize.
- 7-9: Good. Minor improvements possible.
- 10: World-class. Benchmark for other processes.

**Process improvement trigger:** Any process scoring <5 gets a 30-day improvement project with a DRI.

---

### Vendor/Partner Tier System

| Tier | Relationship | Examples | Management Level | Review Cadence |
|---|---|---|---|---|
| Tier 1: Strategic | Mission-critical, long-term, exec relationship | Cloud provider, key technology platform, major distributor | C-Suite owns | Quarterly executive review |
| Tier 2: Preferred | Important, preferred vendor, VP relationship | Marketing agency, HR software, key consultants | VP owns | Monthly review |
| Tier 3: Approved | Vetted and approved, manager-level | Office supplies, minor SaaS tools, project vendors | Manager owns | Quarterly check-in |
| Tier 4: One-time | Transactional, no ongoing relationship | Ad hoc contractors, one-time services | IC manages | Post-project review |

**Tier 1 Vendor Management Protocol:**
- Quarterly business review with exec from both sides
- Shared success metrics documented
- Escalation path documented (who calls whom when something breaks)
- Annual contract review 90 days before renewal
- Backup vendor identified for all Tier 1 relationships

---

### Internal SLA Framework

Internal teams serve each other. Unclear expectations create friction. Define them.

**SLA Template:**
```
INTERNAL SLA: [Service Provider Team] → [Service Consumer Team]
Effective Date: [Date] | Review Date: [Quarterly]

SERVICE: [What the provider delivers]
REQUESTOR: [Who can request it]
TURNAROUND TIME: [Standard] / [Urgent]
QUALITY STANDARD: [What "done" looks like]
ESCALATION PATH: [Who to contact if SLA is missed]
MEASUREMENT: [How we track compliance]
CURRENT SLA SCORE: [%]

EXAMPLES:
- Finance → All teams: Expense reimbursement within 5 business days of approved submission
- Legal → All teams: Standard contract review within 3 business days; complex within 7
- IT → All teams: P1 (system down) response in 30 min; P2 (degraded) in 4 hours
- HR → Managers: Offer letter generation within 24 hours of verbal approval
```

---

### Company Operating Calendar

| Month | Key Events |
|---|---|
| January | Q4 QBR, Annual OKRs finalized, Year kickoff all-hands |
| February | Q1 planning confirmed, Annual budget approved |
| March | Mid-Q1 OKR check-in, Performance review season begins |
| April | Q1 QBR, Q2 OKRs set, Annual reviews completed |
| May | H1 talent calibration, Mid-year compensation review |
| June | Mid-Q2 OKR check-in |
| July | Q2 QBR, Q3 OKRs set, Mid-year board meeting |
| August | Company offsite / planning summit |
| September | Mid-Q3 OKR check-in |
| October | Q3 QBR, Q4 OKRs set |
| November | Annual planning begins (next year), Budget season opens |
| December | Q4 close, Annual OKRs for next year drafted, End-of-year all-hands |
