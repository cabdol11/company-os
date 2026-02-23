#!/usr/bin/env python3
"""
company_os.py
-------------
Master Command Center — Super Saiyan Jarvis Brain
Unified dashboard that synthesizes all Company OS subsystems into a single
health score, CEO brief, anomaly detection, and board report.

Usage:
    python company_os.py health-score      # Company health 0-100
    python company_os.py ceo-brief         # Weekly CEO 1-page brief
    python company_os.py anomaly-detect    # Flag 2+ std dev anomalies
    python company_os.py trend             # 90-day rolling trends
    python company_os.py board-report      # Monthly board compilation
    python company_os.py init              # Initialize with sample data
    python company_os.py status            # Quick system status
"""

import argparse
import json
import os
import math
import sys
from datetime import datetime, timedelta
from pathlib import Path

# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------

DATA_DIR = Path(__file__).parent / "data"
FINANCIALS_FILE = DATA_DIR / "financials_dashboard.json"
TALENT_FILE = DATA_DIR / "talent.json"
PROJECTS_FILE = DATA_DIR / "projects.json"
HEALTH_HISTORY_FILE = DATA_DIR / "health_history.json"
METRICS_HISTORY_FILE = DATA_DIR / "metrics_history.json"

VERSION = "1.0.0"
SYSTEM_NAME = "Super Saiyan Jarvis — Company OS"

# ---------------------------------------------------------------------------
# Data helpers
# ---------------------------------------------------------------------------

def ensure_data_dir():
    DATA_DIR.mkdir(parents=True, exist_ok=True)


def load_json(path, default):
    if not path.exists():
        return default
    with open(path) as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return default


def save_json(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=2, default=str)


def load_financials():
    return load_json(FINANCIALS_FILE, {})


def load_talent():
    return load_json(TALENT_FILE, {})


def load_projects():
    return load_json(PROJECTS_FILE, {})


def load_health_history():
    return load_json(HEALTH_HISTORY_FILE, [])


def load_metrics_history():
    return load_json(METRICS_HISTORY_FILE, [])

# ---------------------------------------------------------------------------
# Display helpers
# ---------------------------------------------------------------------------

def bar(value, max_val=100, width=20, fill="█", empty="░"):
    filled = int((value / max_val) * width)
    return fill * filled + empty * (width - filled)


def color_score(score):
    if score >= 75:
        return f"[STRONG] {score:.1f}"
    elif score >= 50:
        return f"[OK]     {score:.1f}"
    elif score >= 25:
        return f"[WEAK]   {score:.1f}"
    else:
        return f"[CRIT]   {score:.1f}"


def traffic_light(value, green_threshold, yellow_threshold):
    if value >= green_threshold:
        return "🟢 GREEN"
    elif value >= yellow_threshold:
        return "🟡 YELLOW"
    else:
        return "🔴 RED"


def sparkline(values, width=20):
    """Generate ASCII sparkline from a list of values."""
    if not values:
        return "─" * width
    chars = "▁▂▃▄▅▆▇█"
    min_v = min(values)
    max_v = max(values)
    if max_v == min_v:
        return "─" * width
    normalized = [(v - min_v) / (max_v - min_v) for v in values]
    # Sample to width
    if len(normalized) > width:
        step = len(normalized) / width
        normalized = [normalized[int(i * step)] for i in range(width)]
    return "".join(chars[int(v * (len(chars) - 1))] for v in normalized)


def divider(char="═", width=70):
    return char * width

# ---------------------------------------------------------------------------
# Financial Health Score (30% of total)
# ---------------------------------------------------------------------------

def score_financial_health(financials):
    """
    Score financial health 0-100 based on available data.
    Components:
      - Gross margin (20%)
      - Revenue growth (20%)
      - Burn multiple (20%)
      - LTV:CAC (20%)
      - Headcount efficiency (20%)
    Returns: (score, details_dict)
    """
    details = {}
    scores = []

    # Gross margin
    gm = financials.get("gross_margin_pct", None)
    if gm is not None:
        if gm >= 70:
            gm_score = 100
        elif gm >= 50:
            gm_score = 75
        elif gm >= 30:
            gm_score = 50
        else:
            gm_score = 25
        details["gross_margin"] = {"value": f"{gm:.1f}%", "score": gm_score}
        scores.append(("gross_margin", gm_score, 0.20))

    # Revenue growth (MoM)
    revenue_growth = financials.get("revenue_growth_mom_pct", None)
    if revenue_growth is not None:
        if revenue_growth >= 20:
            rg_score = 100
        elif revenue_growth >= 10:
            rg_score = 75
        elif revenue_growth >= 5:
            rg_score = 50
        elif revenue_growth >= 0:
            rg_score = 30
        else:
            rg_score = 0
        details["revenue_growth"] = {"value": f"{revenue_growth:.1f}%", "score": rg_score}
        scores.append(("revenue_growth", rg_score, 0.20))

    # Burn multiple (burn / net new ARR — lower is better)
    burn_multiple = financials.get("burn_multiple", None)
    if burn_multiple is not None:
        if burn_multiple <= 1.0:
            bm_score = 100
        elif burn_multiple <= 1.5:
            bm_score = 75
        elif burn_multiple <= 2.0:
            bm_score = 50
        elif burn_multiple <= 3.0:
            bm_score = 25
        else:
            bm_score = 0
        details["burn_multiple"] = {"value": f"{burn_multiple:.2f}x", "score": bm_score}
        scores.append(("burn_multiple", bm_score, 0.20))

    # LTV:CAC ratio
    ltv_cac = financials.get("ltv_cac_ratio", None)
    if ltv_cac is not None:
        if ltv_cac >= 5:
            lc_score = 100
        elif ltv_cac >= 3:
            lc_score = 75
        elif ltv_cac >= 2:
            lc_score = 50
        elif ltv_cac >= 1:
            lc_score = 25
        else:
            lc_score = 0
        details["ltv_cac"] = {"value": f"{ltv_cac:.1f}x", "score": lc_score}
        scores.append(("ltv_cac", lc_score, 0.20))

    # Headcount efficiency (revenue per employee)
    rev_per_employee = financials.get("revenue_per_employee_annual", None)
    if rev_per_employee is not None:
        if rev_per_employee >= 300000:
            he_score = 100
        elif rev_per_employee >= 150000:
            he_score = 75
        elif rev_per_employee >= 75000:
            he_score = 50
        else:
            he_score = 25
        details["headcount_efficiency"] = {"value": f"${rev_per_employee:,.0f}/employee", "score": he_score}
        scores.append(("headcount_efficiency", he_score, 0.20))

    if not scores:
        return None, {"note": "No financial data available"}

    # Weighted average (equal weights if all present)
    total_weight = sum(w for _, _, w in scores)
    weighted_sum = sum(s * w for _, s, w in scores)
    final_score = (weighted_sum / total_weight) if total_weight > 0 else 0

    return round(final_score, 1), details

# ---------------------------------------------------------------------------
# Talent Health Score (25% of total)
# ---------------------------------------------------------------------------

def score_talent_health(talent_data):
    """
    Score talent health 0-100.
    Components:
      - Regrettable attrition rate (30%)
      - Performance distribution (25%)
      - Manager effectiveness proxy (20%)
      - Tenure stability (25%)
    """
    employees = talent_data.get("employees", {})
    attrition_log = talent_data.get("attrition_log", [])

    if not employees:
        return None, {"note": "No talent data available"}

    details = {}
    scores = []

    # Regrettable attrition rate
    active_count = sum(1 for e in employees.values() if e.get("status") == "active")
    regrettable_departures = sum(
        1 for a in attrition_log
        if a.get("regrettable") and
        datetime.fromisoformat(a.get("date", "2020-01-01")) > datetime.now() - timedelta(days=365)
    )
    if active_count > 0:
        attrition_rate = (regrettable_departures / (active_count + regrettable_departures)) * 100
        if attrition_rate <= 5:
            attr_score = 100
        elif attrition_rate <= 10:
            attr_score = 75
        elif attrition_rate <= 15:
            attr_score = 50
        elif attrition_rate <= 20:
            attr_score = 25
        else:
            attr_score = 0
        details["regrettable_attrition"] = {"value": f"{attrition_rate:.1f}%", "score": attr_score}
        scores.append(attr_score * 0.30)

    # Performance distribution health
    perf_ratings = [e.get("latest_rating", 3) for e in employees.values() if e.get("latest_rating")]
    if perf_ratings:
        avg_rating = sum(perf_ratings) / len(perf_ratings)
        below_bar = sum(1 for r in perf_ratings if r <= 2) / len(perf_ratings) * 100
        if 3.3 <= avg_rating <= 3.8 and below_bar <= 10:
            perf_score = 100
        elif 3.0 <= avg_rating <= 4.0 and below_bar <= 15:
            perf_score = 75
        elif avg_rating >= 2.5 and below_bar <= 20:
            perf_score = 50
        else:
            perf_score = 25
        details["performance_distribution"] = {"value": f"avg {avg_rating:.1f}/5, {below_bar:.0f}% below bar", "score": perf_score}
        scores.append(perf_score * 0.25)

    # Tenure stability
    tenures = []
    for e in employees.values():
        if e.get("status") == "active" and e.get("start_date"):
            try:
                start = datetime.fromisoformat(e["start_date"])
                tenure_months = (datetime.now() - start).days / 30
                tenures.append(tenure_months)
            except Exception:
                pass
    if tenures:
        avg_tenure_months = sum(tenures) / len(tenures)
        if avg_tenure_months >= 24:
            tenure_score = 100
        elif avg_tenure_months >= 12:
            tenure_score = 75
        elif avg_tenure_months >= 6:
            tenure_score = 50
        else:
            tenure_score = 25
        details["tenure_stability"] = {"value": f"avg {avg_tenure_months:.0f} months", "score": tenure_score}
        scores.append(tenure_score * 0.25)

    # Flight risks
    flight_risks = [e for e in employees.values() if e.get("flight_risk")]
    if active_count > 0:
        risk_pct = len(flight_risks) / active_count * 100
        if risk_pct <= 5:
            risk_score = 100
        elif risk_pct <= 10:
            risk_score = 75
        elif risk_pct <= 20:
            risk_score = 50
        else:
            risk_score = 25
        details["flight_risk"] = {"value": f"{len(flight_risks)} flagged ({risk_pct:.0f}%)", "score": risk_score}
        scores.append(risk_score * 0.20)

    if not scores:
        return None, details

    final_score = sum(scores) / (sum([0.30, 0.25, 0.25, 0.20][:len(scores)]))
    return round(min(100, final_score), 1), details

# ---------------------------------------------------------------------------
# Operational Health Score (25% of total)
# ---------------------------------------------------------------------------

def score_operational_health(projects_data):
    """
    Score operational execution 0-100.
    Components:
      - Projects on track % (40%)
      - Blocker resolution rate (30%)
      - Milestone completion rate (30%)
    """
    projects = projects_data.get("projects", {})

    if not projects:
        return None, {"note": "No project data available"}

    details = {}
    scores = []

    active_projects = [p for p in projects.values() if p.get("status") not in ["Complete", "Cancelled"]]

    if active_projects:
        on_track = sum(1 for p in active_projects if p.get("status") == "On Track")
        on_track_pct = on_track / len(active_projects) * 100
        if on_track_pct >= 80:
            ot_score = 100
        elif on_track_pct >= 60:
            ot_score = 75
        elif on_track_pct >= 40:
            ot_score = 50
        else:
            ot_score = 25
        details["projects_on_track"] = {"value": f"{on_track_pct:.0f}% ({on_track}/{len(active_projects)})", "score": ot_score}
        scores.append(ot_score * 0.40)

    # Blocker resolution
    all_blockers = []
    for p in projects.values():
        all_blockers.extend(p.get("blockers", []))
    resolved = sum(1 for b in all_blockers if b.get("resolved"))
    if all_blockers:
        resolution_rate = resolved / len(all_blockers) * 100
        if resolution_rate >= 80:
            bl_score = 100
        elif resolution_rate >= 60:
            bl_score = 75
        elif resolution_rate >= 40:
            bl_score = 50
        else:
            bl_score = 25
        details["blocker_resolution"] = {"value": f"{resolution_rate:.0f}% resolved", "score": bl_score}
        scores.append(bl_score * 0.30)

    # Milestone completion
    all_milestones = []
    for p in projects.values():
        all_milestones.extend(p.get("milestones", []))
    completed_ms = sum(1 for m in all_milestones if m.get("completed"))
    if all_milestones:
        ms_rate = completed_ms / len(all_milestones) * 100
        if ms_rate >= 75:
            ms_score = 100
        elif ms_rate >= 50:
            ms_score = 75
        elif ms_rate >= 25:
            ms_score = 50
        else:
            ms_score = 25
        details["milestone_completion"] = {"value": f"{ms_rate:.0f}% ({completed_ms}/{len(all_milestones)})", "score": ms_score}
        scores.append(ms_score * 0.30)

    if not scores:
        return None, details

    total_w = sum([0.40, 0.30, 0.30][:len(scores)])
    final_score = sum(scores) / total_w
    return round(min(100, final_score), 1), details

# ---------------------------------------------------------------------------
# Strategic Health Score (20% of total)
# ---------------------------------------------------------------------------

def score_strategic_health(financials, projects_data):
    """
    Score strategic progress 0-100.
    Uses OKR data if available, otherwise falls back on project milestone data.
    """
    okr_score = financials.get("okr_achievement_rate", None)
    if okr_score is not None:
        return round(okr_score * 100, 1), {"okr_achievement": {"value": f"{okr_score:.0%}", "score": round(okr_score * 100, 1)}}

    # Fallback: use project completion rate for strategic projects
    projects = projects_data.get("projects", {})
    strategic = [p for p in projects.values() if p.get("priority", 5) <= 2]
    if strategic:
        avg_complete = sum(p.get("pct_complete", 0) for p in strategic) / len(strategic)
        return round(avg_complete, 1), {"strategic_project_progress": {"value": f"{avg_complete:.0f}%", "score": avg_complete}}

    return None, {"note": "No strategic data available"}

# ---------------------------------------------------------------------------
# Master health score
# ---------------------------------------------------------------------------

def compute_health_score():
    financials = load_financials()
    talent = load_talent()
    projects = load_projects()

    fin_score, fin_details = score_financial_health(financials)
    tal_score, tal_details = score_talent_health(talent)
    ops_score, ops_details = score_operational_health(projects)
    str_score, str_details = score_strategic_health(financials, projects)

    components = []
    total_weight = 0
    weighted_sum = 0

    if fin_score is not None:
        components.append(("Financial Health",    fin_score, 0.30, fin_details))
        weighted_sum += fin_score * 0.30
        total_weight += 0.30
    if tal_score is not None:
        components.append(("Talent Health",       tal_score, 0.25, tal_details))
        weighted_sum += tal_score * 0.25
        total_weight += 0.25
    if ops_score is not None:
        components.append(("Operational Health",  ops_score, 0.25, ops_details))
        weighted_sum += ops_score * 0.25
        total_weight += 0.25
    if str_score is not None:
        components.append(("Strategic Progress",  str_score, 0.20, str_details))
        weighted_sum += str_score * 0.20
        total_weight += 0.20

    if total_weight == 0:
        overall = 0
    else:
        overall = weighted_sum / total_weight

    return round(overall, 1), components

# ---------------------------------------------------------------------------
# Commands
# ---------------------------------------------------------------------------

def cmd_health_score(_args):
    overall, components = compute_health_score()

    print()
    print(divider())
    print(f"  {SYSTEM_NAME}")
    print(f"  COMPANY HEALTH SCORE — {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print(divider())

    if not components:
        print("\n  No data available. Run: python company_os.py init")
        return

    print(f"\n  OVERALL SCORE: {overall:.1f}/100  {bar(overall)}")
    print()

    for name, score, weight, details in components:
        status = "🟢" if score >= 75 else "🟡" if score >= 50 else "🔴"
        print(f"  {status} {name:<25} {score:>5.1f}/100  {bar(score, width=15)}  ({int(weight*100)}% weight)")
        for k, v in details.items():
            if isinstance(v, dict):
                print(f"       └─ {k:<25} {v.get('value','')}")
        print()

    # Grade
    if overall >= 85:
        grade = "A  — World-class execution"
    elif overall >= 75:
        grade = "B+ — Strong foundation, minor gaps"
    elif overall >= 65:
        grade = "B  — Solid but room to improve"
    elif overall >= 50:
        grade = "C  — Functional, needs attention"
    else:
        grade = "D  — Critical issues requiring immediate action"

    print(f"  GRADE: {grade}")

    # Save to history
    history = load_health_history()
    history.append({
        "date": datetime.now().isoformat(),
        "overall": overall,
        "components": {name: score for name, score, _, _ in components}
    })
    save_json(HEALTH_HISTORY_FILE, history[-90:])  # Keep 90 data points
    print(f"\n  Saved to health history. Run 'trend' to see trajectory.")
    print(divider())


def cmd_ceo_brief(_args):
    financials = load_financials()
    talent = load_talent()
    projects = load_projects()
    overall, components = compute_health_score()

    print()
    print(divider())
    print(f"  CEO BRIEF — Week of {datetime.now().strftime('%B %d, %Y')}")
    print(f"  Prepared by: {SYSTEM_NAME}")
    print(divider())
    print()

    print(f"  COMPANY HEALTH: {overall:.1f}/100")
    print()

    # Financial summary
    print("  ─── FINANCE ──────────────────────────────────────────────────")
    rev = financials.get("current_revenue", "N/A")
    burn = financials.get("monthly_burn", "N/A")
    runway = financials.get("runway_months", "N/A")
    growth = financials.get("revenue_growth_mom_pct", "N/A")
    status = "🟢 GREEN" if financials.get("gross_margin_pct", 0) >= 50 else "🟡 YELLOW"
    print(f"  Status: {status}")
    print(f"  Revenue: ${rev:,}" if isinstance(rev, (int, float)) else f"  Revenue: {rev}")
    print(f"  MoM Growth: {growth}%" if isinstance(growth, (int, float)) else f"  MoM Growth: {growth}")
    print(f"  Burn: ${burn:,}/mo | Runway: {runway} months" if isinstance(burn, (int, float)) else f"  Burn/Runway: {burn} / {runway}")
    print()

    # Talent summary
    print("  ─── PEOPLE ───────────────────────────────────────────────────")
    employees = talent.get("employees", {})
    active = sum(1 for e in employees.values() if e.get("status") == "active")
    flight_risks = sum(1 for e in employees.values() if e.get("flight_risk"))
    pip_count = sum(1 for e in employees.values() if e.get("status") == "pip")
    tal_score = next((s for n, s, _, _ in components if "Talent" in n), None)
    tal_status = "🟢 GREEN" if tal_score and tal_score >= 75 else "🟡 YELLOW" if tal_score and tal_score >= 50 else "🔴 RED"
    print(f"  Status: {tal_status}")
    print(f"  Headcount: {active} active | Flight risks: {flight_risks} | On PIP: {pip_count}")
    print()

    # Ops summary
    print("  ─── OPERATIONS ───────────────────────────────────────────────")
    all_projects = projects.get("projects", {})
    active_proj = [p for p in all_projects.values() if p.get("status") not in ["Complete", "Cancelled"]]
    at_risk = [p for p in active_proj if p.get("status") in ["At Risk", "Off Track", "Blocked"]]
    ops_score = next((s for n, s, _, _ in components if "Operational" in n), None)
    ops_status = "🟢 GREEN" if ops_score and ops_score >= 75 else "🟡 YELLOW" if ops_score and ops_score >= 50 else "🔴 RED"
    print(f"  Status: {ops_status}")
    print(f"  Active projects: {len(active_proj)} | At risk: {len(at_risk)}")
    if at_risk:
        for p in at_risk[:3]:
            print(f"    ⚠️  {p.get('name','Unknown')} — {p.get('status')} — DRI: {p.get('dri','?')}")
    print()

    print(divider())
    print("  TOP 3 ACTIONS THIS WEEK")
    print()

    # Auto-generate top actions based on data
    actions = []
    if flight_risks > 0:
        actions.append(f"1. Retain talent: {flight_risks} flight risk(s) flagged — have retention conversations this week")
    if at_risk:
        actions.append(f"{'2' if actions else '1'}. Unblock operations: {len(at_risk)} project(s) at risk need executive attention")
    if financials.get("runway_months", 999) < 12:
        actions.append(f"{'3' if len(actions)>=2 else len(actions)+1}. Capital: Runway <12 months — review fundraising timeline")

    for i, action in enumerate(actions[:3], 1):
        print(f"  {action}")
    if not actions:
        print("  No critical actions. System healthy.")

    print()
    print(divider())


def cmd_anomaly_detect(_args):
    history = load_metrics_history()

    print()
    print(divider())
    print(f"  ANOMALY DETECTION — {datetime.now().strftime('%Y-%m-%d')}")
    print(f"  Flagging metrics 2+ standard deviations from 4-week baseline")
    print(divider())

    if len(history) < 5:
        print("\n  Insufficient history for anomaly detection (need 5+ data points)")
        print("  Log metrics weekly to build the baseline.")
        return

    # Analyze each metric in history
    all_metrics = set()
    for entry in history:
        all_metrics.update(entry.get("metrics", {}).keys())

    anomalies_found = 0
    for metric in sorted(all_metrics):
        values = [
            entry["metrics"][metric]
            for entry in history[-8:]  # Last 8 weeks
            if metric in entry.get("metrics", {})
        ]
        if len(values) < 5:
            continue

        baseline = values[:-1]
        current = values[-1]
        mean = sum(baseline) / len(baseline)
        variance = sum((v - mean) ** 2 for v in baseline) / len(baseline)
        std_dev = math.sqrt(variance) if variance > 0 else 0

        if std_dev == 0:
            continue

        z_score = (current - mean) / std_dev

        if abs(z_score) >= 2:
            direction = "▲ UP" if z_score > 0 else "▼ DOWN"
            severity = "🔴 CRITICAL" if abs(z_score) >= 3 else "🟡 WARNING"
            print(f"\n  {severity} {metric}")
            print(f"    Current: {current:.2f} | Baseline avg: {mean:.2f} | Std dev: {std_dev:.2f}")
            print(f"    Z-score: {z_score:.1f} ({direction} {abs(z_score):.1f}σ from baseline)")
            anomalies_found += 1

    if anomalies_found == 0:
        print("\n  ✓ No anomalies detected. All metrics within 2 standard deviations of baseline.")

    print()
    print(divider())


def cmd_trend(_args):
    history = load_health_history()

    print()
    print(divider())
    print(f"  90-DAY TREND LINES — {datetime.now().strftime('%Y-%m-%d')}")
    print(divider())

    if len(history) < 2:
        print("\n  Insufficient history for trend analysis.")
        print("  Run 'health-score' weekly to build trend data.")
        return

    recent = history[-13:]  # Up to 13 weeks

    # Overall score trend
    overall_values = [h["overall"] for h in recent]
    print(f"\n  Overall Health  {sparkline(overall_values, 30)}")
    print(f"  {recent[0]['overall']:.0f} → {recent[-1]['overall']:.0f}  ({'+' if overall_values[-1] >= overall_values[0] else ''}{overall_values[-1]-overall_values[0]:.1f} pts)")

    # Per-component trends
    component_keys = ["Financial Health", "Talent Health", "Operational Health", "Strategic Progress"]
    for comp in component_keys:
        values = [h.get("components", {}).get(comp) for h in recent if h.get("components", {}).get(comp) is not None]
        if len(values) >= 2:
            print(f"\n  {comp:<25} {sparkline(values, 30)}")
            print(f"  {values[0]:.0f} → {values[-1]:.0f}  ({'+' if values[-1] >= values[0] else ''}{values[-1]-values[0]:.1f} pts)")

    print()
    print(divider())


def cmd_board_report(_args):
    financials = load_financials()
    talent = load_talent()
    projects = load_projects()
    overall, components = compute_health_score()

    print()
    print(divider("═", 70))
    print(f"  MONTHLY BOARD REPORT")
    print(f"  {datetime.now().strftime('%B %Y')} | Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print(f"  Prepared by: {SYSTEM_NAME}")
    print(divider("═", 70))

    # Executive summary
    print("\n  1. EXECUTIVE SUMMARY")
    print(f"     Company Health Score: {overall:.1f}/100")
    for name, score, weight, _ in components:
        status = "✓" if score >= 75 else "⚠" if score >= 50 else "✗"
        print(f"     {status} {name}: {score:.1f}/100")

    # Financial
    print("\n  2. FINANCIAL PERFORMANCE")
    fin_fields = {
        "Revenue (Current Month)": "current_revenue",
        "MoM Growth": "revenue_growth_mom_pct",
        "Gross Margin": "gross_margin_pct",
        "Monthly Burn": "monthly_burn",
        "Cash Runway": "runway_months",
        "LTV:CAC Ratio": "ltv_cac_ratio",
    }
    for label, key in fin_fields.items():
        val = financials.get(key, "N/A")
        if isinstance(val, float):
            val = f"{val:.1f}"
        elif isinstance(val, int):
            val = f"{val:,}"
        print(f"     {label:<30} {val}")

    # Talent
    print("\n  3. TALENT & ORGANIZATION")
    employees = talent.get("employees", {})
    active = sum(1 for e in employees.values() if e.get("status") == "active")
    by_dept = {}
    for e in employees.values():
        dept = e.get("department", "Unknown")
        by_dept[dept] = by_dept.get(dept, 0) + 1
    print(f"     Total headcount: {active} active")
    for dept, count in sorted(by_dept.items()):
        print(f"     {dept:<30} {count}")

    # Operations
    print("\n  4. OPERATIONAL EXECUTION")
    all_p = projects.get("projects", {})
    status_counts = {}
    for p in all_p.values():
        s = p.get("status", "Unknown")
        status_counts[s] = status_counts.get(s, 0) + 1
    for status, count in sorted(status_counts.items()):
        print(f"     {status:<30} {count}")

    # Risks
    print("\n  5. TOP RISKS")
    at_risk_proj = [p for p in all_p.values() if p.get("status") in ["At Risk", "Off Track", "Blocked"]]
    flight_risks = [e for e in employees.values() if e.get("flight_risk")]
    runway = financials.get("runway_months", 999)

    risks = []
    if at_risk_proj:
        risks.append(f"Operational: {len(at_risk_proj)} project(s) off-track")
    if flight_risks:
        risks.append(f"Talent: {len(flight_risks)} flight risk(s) identified")
    if isinstance(runway, (int, float)) and runway < 12:
        risks.append(f"Financial: Runway at {runway} months")
    if not risks:
        risks.append("No critical risks identified this period")
    for i, risk in enumerate(risks, 1):
        print(f"     {i}. {risk}")

    print()
    print(divider("═", 70))
    print(f"  END OF BOARD REPORT — {datetime.now().strftime('%Y-%m-%d')}")
    print(divider("═", 70))


def cmd_init(_args):
    """Initialize all data files with realistic sample data."""
    ensure_data_dir()

    # Financials
    financials = {
        "current_revenue": 125000,
        "revenue_growth_mom_pct": 12.5,
        "gross_margin_pct": 68.0,
        "monthly_burn": 85000,
        "runway_months": 14,
        "ltv_cac_ratio": 3.2,
        "burn_multiple": 1.4,
        "revenue_per_employee_annual": 180000,
        "okr_achievement_rate": 0.72,
        "last_updated": datetime.now().isoformat()
    }
    save_json(FINANCIALS_FILE, financials)

    # Talent
    talent = {
        "employees": {
            "emp_001": {"name": "Alex Rivera", "department": "Engineering", "level": "IC3",
                        "status": "active", "start_date": "2023-03-01", "manager": "CTO",
                        "latest_rating": 4, "flight_risk": False},
            "emp_002": {"name": "Jordan Kim", "department": "Product", "level": "IC4",
                        "status": "active", "start_date": "2022-08-15", "manager": "CPO",
                        "latest_rating": 5, "flight_risk": False},
            "emp_003": {"name": "Sam Patel", "department": "Sales", "level": "IC2",
                        "status": "active", "start_date": "2024-01-10", "manager": "VP Sales",
                        "latest_rating": 3, "flight_risk": True},
            "emp_004": {"name": "Morgan Chen", "department": "Marketing", "level": "IC3",
                        "status": "active", "start_date": "2023-06-20", "manager": "CMO",
                        "latest_rating": 4, "flight_risk": False},
            "emp_005": {"name": "Taylor Brooks", "department": "Engineering", "level": "IC2",
                        "status": "pip", "start_date": "2024-03-01", "manager": "CTO",
                        "latest_rating": 2, "flight_risk": False},
        },
        "attrition_log": [
            {"name": "Former Employee 1", "date": "2025-11-15", "type": "voluntary",
             "regrettable": True, "reason": "Compensation"},
            {"name": "Former Employee 2", "date": "2025-08-01", "type": "voluntary",
             "regrettable": False, "reason": "Career change"},
        ]
    }
    save_json(TALENT_FILE, talent)

    # Projects
    projects_data = {
        "projects": {
            "proj_001": {
                "name": "Creator Onboarding Revamp",
                "dri": "Jordan Kim",
                "department": "Product",
                "status": "On Track",
                "priority": 1,
                "pct_complete": 65,
                "start_date": "2026-01-15",
                "deadline": "2026-03-31",
                "budget": 50000,
                "actual_spend": 28000,
                "blockers": [],
                "milestones": [
                    {"name": "Design complete", "due": "2026-02-01", "completed": True},
                    {"name": "Dev complete", "due": "2026-03-15", "completed": False},
                    {"name": "Launch", "due": "2026-03-31", "completed": False},
                ]
            },
            "proj_002": {
                "name": "Q1 Creator Recruitment Drive",
                "dri": "Morgan Chen",
                "department": "Marketing",
                "status": "At Risk",
                "priority": 1,
                "pct_complete": 30,
                "start_date": "2026-01-01",
                "deadline": "2026-03-31",
                "budget": 30000,
                "actual_spend": 18000,
                "blockers": [
                    {"description": "Affiliate link tracking not ready", "owner": "CTO", "resolved": False}
                ],
                "milestones": [
                    {"name": "Outreach system live", "due": "2026-01-31", "completed": False},
                    {"name": "50 creators onboarded", "due": "2026-02-28", "completed": False},
                ]
            },
            "proj_003": {
                "name": "Financial Dashboard v1",
                "dri": "Alex Rivera",
                "department": "Engineering",
                "status": "Complete",
                "priority": 2,
                "pct_complete": 100,
                "start_date": "2026-01-01",
                "deadline": "2026-02-15",
                "budget": 10000,
                "actual_spend": 9500,
                "blockers": [],
                "milestones": [
                    {"name": "Build complete", "due": "2026-02-10", "completed": True},
                    {"name": "Deployed", "due": "2026-02-15", "completed": True},
                ]
            }
        }
    }
    save_json(PROJECTS_FILE, projects_data)

    # Seed health history with sample data
    history = []
    base_score = 55
    for i in range(12):
        week_date = datetime.now() - timedelta(weeks=11-i)
        trajectory = i * 2.5
        history.append({
            "date": week_date.isoformat(),
            "overall": min(100, base_score + trajectory),
            "components": {
                "Financial Health": min(100, 50 + trajectory * 1.2),
                "Talent Health": min(100, 60 + trajectory * 0.8),
                "Operational Health": min(100, 55 + trajectory * 1.0),
                "Strategic Progress": min(100, 45 + trajectory * 1.5),
            }
        })
    save_json(HEALTH_HISTORY_FILE, history)

    print(f"\n  ✓ Company OS initialized with sample data")
    print(f"  ✓ Files created in: {DATA_DIR}")
    print(f"\n  Run: python company_os.py health-score")
    print(f"  Run: python company_os.py ceo-brief")
    print(f"  Run: python company_os.py board-report\n")


def cmd_status(_args):
    """Quick system status — what data is available."""
    print()
    print(divider())
    print(f"  {SYSTEM_NAME} v{VERSION}")
    print(f"  {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print(divider())
    print()

    files = {
        "Financials": FINANCIALS_FILE,
        "Talent": TALENT_FILE,
        "Projects": PROJECTS_FILE,
        "Health History": HEALTH_HISTORY_FILE,
    }
    for name, path in files.items():
        exists = "✓ LOADED" if path.exists() else "✗ MISSING — run init"
        print(f"  {name:<20} {exists}")

    print()
    overall, components = compute_health_score()
    if components:
        print(f"  Current Health Score: {overall:.1f}/100")
    else:
        print("  Health score unavailable — run: python company_os.py init")
    print()
    print(divider())

# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    ensure_data_dir()
    parser = argparse.ArgumentParser(
        description="Super Saiyan Jarvis — Company OS Master Command Center"
    )
    subparsers = parser.add_subparsers(dest="command")
    subparsers.add_parser("health-score", help="Company health score 0-100")
    subparsers.add_parser("ceo-brief",    help="Weekly CEO one-page brief")
    subparsers.add_parser("anomaly-detect", help="Flag 2+ std dev anomalies")
    subparsers.add_parser("trend",        help="90-day rolling trend lines")
    subparsers.add_parser("board-report", help="Monthly board compilation")
    subparsers.add_parser("init",         help="Initialize with sample data")
    subparsers.add_parser("status",       help="Quick system status")

    args = parser.parse_args()
    commands = {
        "health-score":   cmd_health_score,
        "ceo-brief":      cmd_ceo_brief,
        "anomaly-detect": cmd_anomaly_detect,
        "trend":          cmd_trend,
        "board-report":   cmd_board_report,
        "init":           cmd_init,
        "status":         cmd_status,
    }
    if args.command in commands:
        commands[args.command](args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
