# Financial Control System
## Budget Architecture, Reporting Stack, Cost Discipline

---

## PART 1: BUDGET ARCHITECTURE

### Zero-Based Budgeting Framework

Zero-based budgeting (ZBB) starts from $0 every year. Every dollar must be justified against current-year business goals — not "what we spent last year."

**ZBB Process (runs October-November for next fiscal year):**

**Step 1: Strategic alignment (October, Week 1)**
- CEO publishes next-year priorities (from strategic planning cycle)
- CFO sets company-wide revenue target and overall expense envelope
- Each VP receives their division's revenue and headcount targets

**Step 2: Activity-based budgeting (October, Weeks 2-4)**
Each department builds their budget from scratch:
- List every recurring activity (software, headcount, programs, vendors)
- For each: "If we didn't have this, what would break?"
- Rank activities by business impact: Critical / High / Medium / Nice-to-Have
- Cost each activity fully-loaded

**Step 3: Budget submission (November, Week 1)**
Each VP submits:
- Base case (funds Critical + High activities only)
- Target case (Base + Medium activities)
- Stretch case (Target + Nice-to-Have activities)
- The target case is the starting point for negotiation

**Step 4: CFO review (November, Week 2)**
- CFO challenges every line >$50K: "What breaks without this?"
- Identifies duplications across departments
- Maps requests against revenue model: does the cost generate revenue?

**Step 5: Leadership review (November, Week 3)**
- C-Suite reviews cross-department allocations
- Trade-off decisions: which Medium activities get funded?
- Final budget approved by CEO + Board

**ZBB Department Budget Template:**
```
DEPARTMENT BUDGET — [Year]
Department: [Name] | VP: [Name] | Submitted: [Date]

HEADCOUNT
Role | Level | FTE | Annual Fully-Loaded Cost | Justification
[Title] | IC3 | 1.0 | $180,000 | [Why this role is critical]

PROGRAMS & SPEND
Item | Category | Monthly | Annual | Priority | Justification
[Software] | Tools | $2,000 | $24,000 | Critical | [Why]
[Vendor] | Services | $10,000 | $120,000 | High | [Why]

TOTAL BASE CASE: $[X]
TOTAL TARGET CASE: $[X + medium activities]
TOTAL STRETCH CASE: $[X + all activities]
```

---

### CapEx vs. OpEx Governance

**CapEx (Capital Expenditure):**
- Assets with useful life >1 year: servers, equipment, leasehold improvements, capitalized software development
- Depreciated over useful life (3-7 years typical)
- Requires separate CapEx budget approval
- Approval: C-Suite for >$100K, Board for >$1M

**OpEx (Operating Expenditure):**
- Day-to-day costs: SaaS subscriptions, salaries, marketing spend, office supplies
- Expensed in the period incurred
- Governed by standard budget approval tiers

**Decision tree:**
- Will this asset last more than 1 year? → Yes = Likely CapEx
- Is this a subscription or service? → Yes = OpEx
- Is this software you're building internally? → Consult your accounting team (may be partially capitalized)

---

### Fully-Loaded Headcount Cost Model

Never budget salary alone. True cost per seat:

| Cost Component | % of Base Salary |
|---|---|
| Base salary | 100% |
| Payroll taxes (FICA, FUTA, SUTA) | 8-12% |
| Benefits (health, dental, vision) | 12-18% |
| 401k match | 3-5% |
| Equipment (laptop, monitor, peripherals) | Amortized: ~5% |
| Software licenses | 3-5% |
| Office space (if applicable) | 5-10% |
| HR/recruiting overhead | 5-8% |
| Management overhead | 15-20% |
| **Total fully-loaded cost** | **~155-180% of base salary** |

**Rule of thumb:** Budget 1.65× base salary for fully-loaded cost.

**Example:** $100K base salary → ~$165K fully-loaded annual cost

---

### Vendor Spend Approval Tiers

| Amount | Approver | Process | Timeline |
|---|---|---|---|
| $0 - $10K | Manager | Manager self-approval, submit receipt | Same day |
| $10K - $100K | VP + Finance | VP approves, Finance reviews, PO issued | 3-5 business days |
| $100K - $1M | C-Suite (relevant + CFO) | Written business case required, CFO approval | 1-2 weeks |
| $1M+ | CEO + Board notification | Full business case, ROI analysis, Board notified | 2-4 weeks |

**Exception process for urgent unplanned spend:**
1. Submit written request to CFO with: amount, reason, business impact of delay
2. CFO can approve up to one tier above normal in 24 hours for genuine urgency
3. Documented in monthly budget variance report

**Annual contract renewal protocol:**
- All contracts >$25K flagged for renewal review 90 days before expiration
- CFO reviews against alternatives: is this still best value?
- VP confirms still needed
- Approval follows standard tier process

---

### P&L Ownership Matrix

| Metric | Primary Owner | Secondary Owner |
|---|---|---|
| Revenue | CRO / VP Sales | CEO |
| Cost of Goods Sold | CPO / VP Engineering | CFO |
| Gross Profit | CPO + CFO | CEO |
| Sales & Marketing | CMO + CRO | CFO |
| R&D | CTO | CFO |
| G&A | COO + CFO | CEO |
| Operating Income | CFO | CEO |
| Net Income | CFO | CEO |
| Free Cash Flow | CFO | CEO |

**Rule:** Every line on the P&L has one DRI. "The company" owns nothing. A person owns it.

---

## PART 2: FINANCIAL REPORTING STACK

### Weekly Flash Report Template

Distributed every Monday morning. One page. CEO reads in 5 minutes.

```
WEEKLY FINANCIAL FLASH
Week of: [Date] | Prepared by: CFO | Distribution: C-Suite

REVENUE
  This week:        $[X]
  Week-over-week:   [+/- X%]
  Quarter-to-date:  $[X] vs. plan $[X] ([+/- X%])
  Full-quarter forecast: $[X] (was $[X] last week)

KEY METRICS
  New customers:    [X] (plan: [X])
  Churn this week:  [X] customers / $[X] ARR
  CAC this week:    $[X]
  Burn rate (7-day avg): $[X]/day | Runway: [X] months

TOP 3 FINANCIAL RISKS THIS WEEK
  1. [Risk] — [Action being taken]
  2. [Risk] — [Action being taken]
  3. [Risk] — [Action being taken]

DECISIONS NEEDED
  • [Any financial decision requiring C-Suite input this week]

NOTES
  [Any context the numbers don't tell]
```

---

### Monthly Board Financial Package

**Structure (10 pages max, narrative format):**

```
Page 1: Executive Summary (half page)
  - Revenue vs. plan, key wins, key misses, one-line outlook

Page 2: P&L Statement
  - Month actuals vs. budget vs. prior month vs. prior year
  - Full year forecast updated

Page 3: Revenue Deep Dive
  - By product line, by channel, by region
  - Cohort analysis if applicable (MRR, ARR movements)

Page 4: Unit Economics
  - CAC by channel (month + 3-month rolling)
  - LTV by cohort
  - LTV:CAC ratio trend
  - Payback period

Page 5: Cash Flow & Runway
  - Cash balance
  - Burn rate (30-day and 90-day rolling)
  - Runway at current burn
  - Any capital needs identified

Page 6: Headcount & Costs
  - Headcount by department (actual vs. plan)
  - Fully-loaded cost vs. plan
  - Top 5 spend categories with trend

Page 7: Budget Variance Analysis
  - All items >5% variance with explanation
  - Favorable variances flagged (are they good or are they things we failed to execute?)

Page 8: Key Business Metrics (non-financial)
  - NPS, product metrics, operational metrics
  - Trend lines

Page 9: Risks and Opportunities
  - Top 3 financial risks with probability, impact, mitigation
  - Top 3 upside opportunities

Page 10: Forward Look
  - Next 90 days: what to expect financially
  - Any decisions the board needs to make
```

---

## PART 3: COST DISCIPLINE RULES

### Budget Variance Alert System

**>5% variance triggers a written explanation within 48 hours:**
```
BUDGET VARIANCE REPORT
Department: [Name] | Period: [Month/Quarter] | Submitted by: [VP]

Variance: $[X] ([+/-X%]) [Favorable/Unfavorable]

ROOT CAUSE:
[What happened that caused the variance?]

ONE-TIME OR RECURRING?
[ ] One-time event — will not recur
[ ] Recurring — full-year forecast updated to $[X]

ACTION TAKEN:
[What we've done or will do to address]

FORECAST UPDATE:
Full-year budget: $[Original]
Revised full-year forecast: $[Updated]
```

---

### Quarterly Cost Audit Protocol

**Run in month 3 of each quarter:**

**What to audit:**
1. All SaaS subscriptions: Is this still being used? By how many people? Could we negotiate a lower price?
2. All vendor contracts expiring in next 180 days: renewal, renegotiate, or replace?
3. Headcount vs. productivity: any roles that have shifted below their fully-loaded cost in value created?
4. One-time costs that recurred: anything budgeted as one-time that appeared again?
5. Budget vs. actual by line item: anything consistently underspent? (Release the budget or re-allocate.)

**Output:** Cost audit report with 3 categories:
- **Cut:** Costs to eliminate entirely
- **Optimize:** Costs to reduce or renegotiate
- **Invest:** Areas where spending more would generate returns

---

## PART 4: UNIT ECONOMICS FRAMEWORK

### CAC Calculation Methodology

**Blended CAC (company-wide):**
```
CAC = Total Sales & Marketing Spend ÷ New Customers Acquired
(Use same period: spend in month X, customers acquired from month X spend)
```

**Channel-level CAC:**
```
Channel CAC = Channel-specific spend ÷ Customers acquired via that channel
```
Track separately: Paid search CAC, Organic CAC, Referral CAC, Event CAC, etc.

**Warning:** Blended CAC hides problems. A $500 blended CAC with organic = $50 and paid = $2,000 is a paid channel problem, not a company problem.

---

### LTV Calculation

**Simple LTV (use for early stage):**
```
LTV = ARPU × Gross Margin % × Average Customer Lifespan
     = ARPU × Gross Margin % × (1 ÷ Monthly Churn Rate)
```

**Cohort-based LTV (use for established businesses):**
- Pull all customers who started in Month X
- Track their cumulative revenue over 24-36 months
- Apply gross margin
- Plot retention curve — this is your true LTV

---

### LTV:CAC Targets by Business Model

| Business Model | Healthy LTV:CAC | World-Class |
|---|---|---|
| B2B SaaS | 3:1 | 5:1+ |
| B2C Subscription | 3:1 | 4:1+ |
| E-commerce (no subscription) | 2:1 | 3:1+ |
| Marketplace | 4:1 | 6:1+ |
| Enterprise Software | 5:1 | 8:1+ |

**Payback period targets:**
- Consumer: <12 months
- SMB: <18 months
- Enterprise: <24 months

**If LTV:CAC < 1:** You are destroying value with every customer acquired. Stop acquiring until this is fixed.

---

## PART 5: FINANCIAL CONTROLS

### Month-End Close Checklist

```
MONTH-END CLOSE CHECKLIST
Month: [Month Year] | Controller: [Name] | Target close date: [5th business day]

REVENUE
[ ] All invoices issued and recorded
[ ] Deferred revenue updated
[ ] Revenue recognition entries reviewed by CFO
[ ] ARR/MRR report updated

EXPENSES
[ ] All vendor invoices processed
[ ] Expense reports approved and recorded
[ ] Payroll verified against HR headcount report
[ ] Accruals reviewed and posted

BALANCE SHEET
[ ] Bank accounts reconciled
[ ] Credit card statements reconciled
[ ] AR aging reviewed — any items >60 days?
[ ] AP aging reviewed — any items overdue?

CLOSE
[ ] P&L vs. budget variance reviewed
[ ] CFO signs off on financials
[ ] Flash report distributed by [date]
[ ] Board package due date confirmed
```

---

### Fraud Prevention Controls

1. **Separation of duties:** Person who approves purchase orders cannot also approve payments
2. **Dual authorization:** All payments >$50K require two signatories
3. **Vendor vetting:** New vendors >$10K require W-9/W-8 and basic due diligence before first payment
4. **Expense audit:** 10% of expense reports audited randomly each month
5. **Credit card limits:** Individual corporate card limits set by level (M1: $2K/month, M2: $5K, M3: $10K, VP: $25K)
6. **Annual SOC 2 audit (if applicable):** Financial controls tested by external auditor
