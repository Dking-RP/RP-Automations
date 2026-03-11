# Ongoing AI Security Monitoring -- Retainer Service

> Department: Security Ops | Status: Draft | Last Updated: 2026-03-09

## Objective

Provide continuous automated monitoring of a client's AI systems after an initial audit. This is the recurring revenue engine -- automated weekly scans, dashboard updates, monthly briefs, and quarterly manual deep-dives. Target effort: ~4-6 hours/month per client.

## Pricing

- GBP 1,000-2,000/month depending on number of AI systems monitored
- 5 retainer clients at GBP 1,500/month = GBP 7,500/month baseline revenue
- Clients typically convert from a completed Full Audit or Agent Audit

## Required Inputs

| Input | Source | Description |
|-------|--------|-------------|
| Client details | Supabase `clients` table | Company, contacts, contract terms |
| System access | Client-provided | Persistent API keys / test accounts for monitored systems |
| Baseline audit | Supabase `audits` table | Initial audit findings (the benchmark) |
| Monitoring scope | Contract | Which systems, scan frequency, alert thresholds |

## Service Deliverables

### Weekly: Automated Scans
- Run automated vulnerability scans against all monitored AI systems
- Compare results against the baseline audit
- Update the client dashboard in Supabase:
  - **Green**: No new vulnerabilities detected
  - **Amber**: New low/medium findings or configuration changes detected
  - **Red**: New high/critical vulnerability detected
- If Red: trigger immediate alert to client and founder

### Monthly: Security Brief (1-2 Pages)
- Summary of scan results for the month
- Any new vulnerabilities detected and their status
- Changes in the AI threat landscape relevant to their stack
- Recommendations for the coming month
- Delivered via email and uploaded to dashboard for download

### Quarterly: Manual Deep-Dive (Full Re-Test)
- Full manual re-test of all monitored systems
- Test against updated OWASP LLM Top 10 attack techniques
- Check if previously remediated vulnerabilities have regressed
- Test any new AI features added since last review
- Deliver a full report (same format as initial audit)

## Workflow Steps

### Setup (One-Time, After Contract Signed)

**Step 1: Monitoring Onboarding**
- Create client record in Supabase `monitoring_clients` table
- Configure persistent access to their AI systems
- Set baseline scan results from the initial audit
- Configure dashboard data in Supabase (consumed by Retool frontend)
- Set scan schedule (default: weekly)

**Step 2: Automated Scan Configuration**
- Create a dedicated scanning script per client
- Configure the scan to run on schedule (cron job or scheduled task)
- Define alert thresholds:
  - Green: 0 new findings above Informational
  - Amber: New Low or Medium findings
  - Red: New High or Critical findings
- Set up email notifications for Red alerts

### Ongoing Operations

**Step 3: Weekly Automated Scan (Automated)**
- Execute the configured scan against all client systems
- Compare results against previous scan and baseline
- Calculate status (Green/Amber/Red) per system
- Update Supabase tables:
  - `scan_results`: Raw scan data
  - `system_status`: Current G/A/R status
  - `scan_history`: Date and outcome log
- If Red status: send immediate alert via email

**Step 4: Monthly Brief Generation (Automated)**
- Pull all scan data for the month from Supabase
- Generate the 1-2 page Monthly Security Brief:
  - Scan summary (dates, outcomes)
  - New findings (if any)
  - Threat landscape updates
  - Recommendations
- Export as PDF
- Upload to Supabase storage (accessible via dashboard)
- Send to client via email

**Step 5: Quarterly Deep-Dive (Manual + Automated)**
- Run the full automated scan suite
- Founder performs manual testing (same methodology as initial audit)
- Generate full audit report with:
  - Comparison to baseline
  - New findings
  - Regression check on fixed vulnerabilities
  - Assessment of new AI features
- Upload to Supabase storage
- Schedule walkthrough call with client
- Update baseline with new findings

### Dashboard Data Model (Supabase)

The following tables feed the client dashboard (Retool frontend):

```
monitoring_clients:
  - client_id, company_name, contract_start, systems_monitored, plan_tier

system_status:
  - client_id, system_name, current_status (G/A/R), last_scan_date, last_status_change

scan_history:
  - client_id, system_name, scan_date, findings_count, severity_breakdown, status

scan_results:
  - scan_id, client_id, system_name, finding_title, severity, owasp_category, details

reports:
  - client_id, report_type (monthly/quarterly), date, file_url, status

alerts:
  - client_id, system_name, alert_type, severity, description, date, acknowledged
```

## Expected Outputs

| Output | Format | Destination |
|--------|--------|-------------|
| Weekly scan results | JSON | Supabase tables |
| Dashboard status updates | G/A/R status | Supabase → Retool |
| Monthly Security Brief | PDF (1-2 pages) | Supabase storage + email |
| Quarterly Deep-Dive Report | PDF (full report) | Supabase storage + email |
| Critical alerts | Email notification | Client + founder |

## Edge Cases & Error Handling

| Scenario | Action |
|----------|--------|
| Client's system is down during scan | Retry after 1 hour, then log `scan_failed` and notify |
| Client changes AI systems without notifying | Detect via scan anomalies, flag for scope review |
| Client's API keys expire | Alert founder immediately, contact client for refresh |
| False positive in scan | Investigate before alerting client, mark as false positive if confirmed |
| Client requests off-cycle scan | Run ad-hoc scan, log as out-of-scope (billable if frequent) |
| Client cancels retainer | Archive their data, retain for 90 days, then purge |

## Continuous Improvement

This workflow follows the self-improvement loop defined in `CLAUDE.md`. When something breaks:
1. Read the full error trace
2. Fix the tool and verify it works
3. Update this workflow with what you learned
4. If it uses paid API credits, ask before retrying

**What to document here as you learn:**
- Scan scheduling issues (timing conflicts, resource contention)
- False positive patterns that waste time and erode client trust
- Dashboard data that clients find most useful vs. noise they ignore
- Optimal scan frequency per client size and system complexity

Never overwrite this workflow without asking. Refine it as you go.

---

**Learnings log:**
*(Add entries here as you encounter issues and solve them)*

## Current Tools

| Tool | Filename | Purpose | Status |
|------|----------|---------|--------|
| -- | -- | No tools built yet | Pending |

## Notes

- The monitoring retainer is the key to predictable recurring revenue
- Effort target: ~4-6 hours/month per client (mostly automated scanning, brief generation)
- The dashboard is the client-facing proof of value -- it should always be up to date
- Quarterly deep-dives are the upsell opportunity: "We found 3 new issues in your latest AI feature..."
- Dashboard backend logic lives in `Website and Dashboard/` -- this workflow covers the security operations side
