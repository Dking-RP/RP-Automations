# Client Dashboard Workflow

> Department: Website and Dashboard | Status: Draft | Last Updated: 2026-03-09

## Objective

Manage the backend data pipeline for the retainer client dashboard. Custom Python tools write scan results, status updates, reports, and alerts to Supabase. The client-facing frontend (Retool or lightweight custom UI) reads directly from Supabase.

This workflow covers the **backend logic only** -- the frontend is a separate concern.

## Architecture

```
┌──────────────────────┐     ┌──────────────────┐     ┌──────────────────┐
│   Security Ops       │     │     Supabase      │     │   Retool / UI    │
│   Scanning Tools     │────▶│   (Backend DB)    │────▶│  (Client-Facing) │
│                      │     │                   │     │                  │
│ - Weekly scans       │     │ - system_status   │     │ - G/A/R status   │
│ - Monthly briefs     │     │ - scan_history    │     │ - Scan history   │
│ - Quarterly reports  │     │ - reports         │     │ - Report DLs     │
│ - Critical alerts    │     │ - alerts          │     │ - Active alerts  │
└──────────────────────┘     └──────────────────┘     └──────────────────┘
```

## Dashboard Contents

The dashboard is for **Ongoing AI Security Monitoring retainer clients** (Service 3). It must display:

### 1. Status Indicators
- High-level **Green / Amber / Red** health status per monitored AI system
- Green: No new vulnerabilities above Informational
- Amber: New Low or Medium findings detected
- Red: New High or Critical vulnerability detected
- Status updates automatically after each scan

### 2. Scan History
- Dates and high-level outcomes of weekly/bi-weekly scans
- Filterable by system, date range, and status
- Shows: scan date, systems tested, findings count, overall status

### 3. Report Downloads
- Secure area for clients to download:
  - **Monthly Briefs** (1-2 page PDF)
  - **Quarterly Deep-Dive Reports** (full audit PDF)
- Reports stored in Supabase Storage with signed URLs (time-limited access)

### 4. Active Alerts
- Critical vulnerability alerts from weekly scans
- Each alert shows: severity, system affected, description, date detected
- Alerts can be acknowledged by the client
- Unacknowledged critical alerts are highlighted

## Supabase Schema

```sql
-- Client monitoring configuration
CREATE TABLE monitoring_clients (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  company_name TEXT NOT NULL,
  contact_name TEXT,
  contact_email TEXT,
  contract_start DATE,
  contract_end DATE,
  plan_tier TEXT, -- 'basic', 'standard', 'premium'
  systems_monitored INTEGER,
  scan_frequency TEXT DEFAULT 'weekly', -- 'weekly', 'biweekly'
  active BOOLEAN DEFAULT TRUE
);

-- Current status per system
CREATE TABLE system_status (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  client_id UUID REFERENCES monitoring_clients(id),
  system_name TEXT NOT NULL,
  system_type TEXT, -- 'chatbot', 'rag_app', 'agent', 'copilot'
  current_status TEXT DEFAULT 'green', -- 'green', 'amber', 'red'
  last_scan_date TIMESTAMPTZ,
  last_status_change TIMESTAMPTZ,
  findings_count INTEGER DEFAULT 0,
  notes TEXT
);

-- Historical scan results
CREATE TABLE scan_history (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  client_id UUID REFERENCES monitoring_clients(id),
  system_name TEXT NOT NULL,
  scan_date TIMESTAMPTZ DEFAULT NOW(),
  findings_count INTEGER DEFAULT 0,
  critical_count INTEGER DEFAULT 0,
  high_count INTEGER DEFAULT 0,
  medium_count INTEGER DEFAULT 0,
  low_count INTEGER DEFAULT 0,
  info_count INTEGER DEFAULT 0,
  status TEXT, -- 'green', 'amber', 'red'
  scan_type TEXT DEFAULT 'automated', -- 'automated', 'manual', 'quarterly'
  details JSONB
);

-- Downloadable reports
CREATE TABLE reports (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  client_id UUID REFERENCES monitoring_clients(id),
  report_type TEXT NOT NULL, -- 'monthly_brief', 'quarterly_deep_dive'
  report_date DATE NOT NULL,
  file_url TEXT NOT NULL, -- Supabase Storage signed URL
  file_name TEXT,
  status TEXT DEFAULT 'published', -- 'draft', 'published'
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Active vulnerability alerts
CREATE TABLE alerts (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  client_id UUID REFERENCES monitoring_clients(id),
  system_name TEXT NOT NULL,
  severity TEXT NOT NULL, -- 'critical', 'high'
  title TEXT NOT NULL,
  description TEXT,
  owasp_category TEXT,
  detected_date TIMESTAMPTZ DEFAULT NOW(),
  acknowledged BOOLEAN DEFAULT FALSE,
  acknowledged_date TIMESTAMPTZ,
  resolved BOOLEAN DEFAULT FALSE,
  resolved_date TIMESTAMPTZ
);
```

## Workflow Steps

### Step 1: Post-Scan Status Update (Automated)
After each weekly scan (triggered by `Security Ops/ongoing_monitoring_workflow.md`):

1. Receive scan results (findings array with severity levels)
2. Calculate system status:
   - Any Critical or High findings → **Red**
   - Any Medium or Low findings (no Critical/High) → **Amber**
   - No new findings above Informational → **Green**
3. Update `system_status` table in Supabase
4. Insert scan record into `scan_history` table
5. If status is Red: create an alert in the `alerts` table

### Step 2: Alert Management (Automated)
When a Red status is triggered:
1. Insert alert into `alerts` table with severity, description, and OWASP category
2. Send immediate email notification to client contact via Outlook API
3. Send notification to founder
4. Alert remains active until acknowledged and resolved

### Step 3: Monthly Brief Upload (Automated)
At the end of each month:
1. Generate the Monthly Security Brief (see `Security Ops/ongoing_monitoring_workflow.md`)
2. Upload PDF to Supabase Storage
3. Generate a signed URL (time-limited, e.g., 90 days)
4. Insert record into `reports` table with file URL
5. Send email to client with the brief attached

### Step 4: Quarterly Report Upload (Automated)
At the end of each quarter:
1. Upload the Quarterly Deep-Dive Report to Supabase Storage
2. Generate signed URL
3. Insert record into `reports` table
4. Send email to client

## Expected Outputs

| Output | Format | Destination |
|--------|--------|-------------|
| Status updates | G/A/R per system | Supabase `system_status` |
| Scan history | Timestamped records | Supabase `scan_history` |
| Reports | PDF files | Supabase Storage + `reports` table |
| Alerts | Alert records | Supabase `alerts` table |
| Email notifications | Emails | Client + founder (via Outlook) |

## Edge Cases & Error Handling

| Scenario | Action |
|----------|--------|
| Supabase API is down | Queue updates locally, retry when available |
| Report upload fails | Retry, alert founder if persistent |
| Client's contract expires | Set `active = FALSE`, stop scans, retain data for 90 days |
| Multiple Red alerts in one scan | Create separate alert for each critical finding |
| Client acknowledges alert but doesn't fix it | Keep alert visible, flag in monthly brief |

## Continuous Improvement

This workflow follows the self-improvement loop defined in `CLAUDE.md`. When something breaks:
1. Read the full error trace
2. Fix the tool and verify it works
3. Update this workflow with what you learned
4. If it uses paid API credits, ask before retrying

**What to document here as you learn:**
- Supabase RLS issues (policy misconfigurations, permission errors)
- Signed URL expiry problems and optimal expiry duration
- Status calculation edge cases (e.g., simultaneous Green and Red across systems)
- Client feedback on what dashboard data is useful vs. noise

Never overwrite this workflow without asking. Refine it as you go.

---

**Learnings log:**
*(Add entries here as you encounter issues and solve them)*

## Current Tools

| Tool | Filename | Purpose | Status |
|------|----------|---------|--------|
| -- | -- | No tools built yet | Pending |

## Notes

- All backend logic is custom Python scripts using the Supabase Python client (`supabase-py`)
- The Retool frontend is a separate setup that reads from these Supabase tables
- Row Level Security (RLS) must be configured in Supabase so clients can only see their own data
- Signed URLs for report downloads should expire after 90 days
- The dashboard is a key retention tool -- clients who see green status feel protected, clients who see amber/red feel the value
