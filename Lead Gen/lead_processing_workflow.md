# Lead Processing Workflow

> Department: Lead Gen | Status: Draft | Last Updated: 2026-03-09

## Objective

Capture, qualify, and advance inbound leads through the sales pipeline using Supabase as the central CRM. This is a deterministic Python script workflow -- it takes lead data, validates it, inserts into Supabase, qualifies based on AI tech stack, and triggers follow-up actions (intake questionnaire + discovery call booking).

## Lead Sources

| Source | Entry Point | How Lead Arrives |
|--------|-------------|-----------------|
| Email outreach reply | Outlook inbox | Prospect replies to outreach email |
| LinkedIn DM | LinkedIn messages | Prospect DMs after seeing content or comments |
| LinkedIn comment | LinkedIn posts | Prospect engages, conversation moves to DM |
| Website contact form | RP website | Prospect fills out contact form |
| Social media content | LinkedIn / other | Prospect reaches out after seeing content |
| Referral | Email / DM | Existing client or contact refers a prospect |

## Pipeline Stages

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   CAPTURED   │───▶│  QUALIFIED  │───▶│   ENGAGED   │───▶│  PROPOSAL   │───▶│    CLIENT   │
│              │    │             │    │             │    │    SENT      │    │             │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
       │                  │                  │                  │                  │
   Lead logged      AI stack          Intake form        Proposal/quote       Contract
   in Supabase      confirmed,        completed,         sent after           signed,
                    ICP match         discovery call      discovery call       onboarding
                    scored            scheduled                                begins
```

## Supabase Schema: `leads` Table

```sql
CREATE TABLE leads (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW(),

  -- Contact info
  first_name TEXT NOT NULL,
  last_name TEXT NOT NULL,
  email TEXT,
  linkedin_url TEXT,
  role TEXT,
  phone TEXT,

  -- Company info
  company_name TEXT NOT NULL,
  company_website TEXT,
  company_linkedin TEXT,
  industry TEXT,
  company_size TEXT,
  location TEXT,

  -- AI context
  ai_usage_confirmed BOOLEAN DEFAULT FALSE,
  ai_use_cases TEXT[],
  ai_tech_stack TEXT[],
  public_ai_features TEXT[],

  -- Pipeline
  source TEXT NOT NULL, -- 'email_reply', 'linkedin_dm', 'website_form', 'referral', 'social_media'
  approach_type TEXT, -- 'trojan_horse', 'paywalled', 'osint', 'compliance'
  status TEXT DEFAULT 'captured', -- 'captured', 'qualified', 'engaged', 'proposal_sent', 'client', 'not_interested', 'lost'
  icp_match_score INTEGER, -- 0-100
  priority TEXT DEFAULT 'medium', -- 'high', 'medium', 'low'

  -- Tracking
  probe_status TEXT, -- 'pending_probe', 'probe_complete', 'no_public_ai', 'paywalled'
  outreach_status TEXT, -- 'not_started', 'outreach_sent', 'follow_up_1', 'follow_up_2', 'engaged', 'no_reply'
  intake_form_sent BOOLEAN DEFAULT FALSE,
  intake_form_completed BOOLEAN DEFAULT FALSE,
  discovery_call_scheduled BOOLEAN DEFAULT FALSE,
  discovery_call_date TIMESTAMPTZ,

  -- Notes
  notes TEXT,
  osint_profile JSONB
);
```

## Workflow Steps

### Step 1: Lead Capture (Automated Script)

A Python script that accepts lead data and inserts it into Supabase.

**Input validation:**
- `first_name` -- required, non-empty string
- `last_name` -- required, non-empty string
- `company_name` -- required, non-empty string
- `source` -- required, must be one of: `email_reply`, `linkedin_dm`, `website_form`, `referral`, `social_media`
- `email` or `linkedin_url` -- at least one required (need a way to contact them)

**On success:**
- Insert lead into Supabase `leads` table with status `captured`
- Log the capture event
- Return the new lead ID

**On failure:**
- Return validation errors
- Do not insert partial data

### Step 2: Lead Qualification (Automated Script)

Score the lead against the ICP criteria and update their status.

**ICP Scoring Criteria (0-100):**

| Criteria | Points | Description |
|----------|--------|-------------|
| AI in production | +30 | Confirmed AI embedded in business operations |
| Regulated industry | +20 | Fintech, healthtech, legal tech |
| Company size 10-500 | +15 | Sweet spot: too small for security team, big enough to pay |
| AI-specific roles | +10 | Hiring AI/ML engineers |
| Customer-facing AI | +10 | Public chatbots, AI features |
| UK-based | +5 | Primary market |
| EU customers | +5 | EU AI Act applies |
| Decision-maker engaged | +5 | CTO/VP Eng is the contact |

**Qualification rules:**
- Score >= 60: `qualified`, priority `high`
- Score 40-59: `qualified`, priority `medium`
- Score 20-39: `qualified`, priority `low`
- Score < 20: Keep as `captured`, deprioritise

**On qualification:**
- Update `icp_match_score` and `priority` in Supabase
- Update status to `qualified`
- Trigger the appropriate approach workflow based on available info:
  - Has public AI feature → `trojan_horse` (probe first, then outreach)
  - Has paywalled AI → `paywalled` (flag for manual signup)
  - Internal AI only → `osint` (OSINT workflow)
  - Regulated industry + AI → `compliance` (compliance outreach)

### Step 3: Follow-Up Trigger (Automated)

When a lead reaches `engaged` status (they've replied to outreach or initiated contact):

1. **Send Client Intake Questionnaire**
   - Email the intake form via Outlook API
   - Update `intake_form_sent = TRUE` in Supabase
   - The questionnaire collects:
     - What AI systems they have
     - What data the AI accesses
     - Current security measures
     - Compliance requirements
     - Budget and timeline expectations

2. **Discovery Call Booking**
   - Include a booking link in the intake email
   - When they book, update `discovery_call_scheduled = TRUE` and `discovery_call_date`

3. **Status Update**
   - Once intake form is completed: advance to next pipeline stage
   - Log all interactions in Supabase

## Expected Outputs

| Output | Format | Destination |
|--------|--------|-------------|
| New lead record | Database row | Supabase `leads` table |
| ICP score | Integer (0-100) | Supabase `leads` table |
| Pipeline status | String | Supabase `leads` table |
| Approach recommendation | String | Supabase `leads` table |
| Intake questionnaire email | Email | Prospect inbox (via Outlook) |

## Edge Cases & Error Handling

| Scenario | Action |
|----------|--------|
| Duplicate lead (same email or LinkedIn) | Check for existing record, update instead of insert |
| Missing company info | Create with minimum fields, flag for manual enrichment |
| Lead from a competitor | Log but do not pursue, mark as `competitor` |
| Lead is outside ICP but interested | Still qualify, may be worth pursuing at lower priority |
| Website form submission is spam | Validate with basic checks (real email, real company name) |
| Lead goes cold after engagement | After 30 days with no response, mark as `stale` |

## Integration Points

This workflow connects to:
- `Email Outreach/email_outreach_workflow.md` -- triggers outreach based on approach type
- `LinkedIn Marketing/engagement_workflow.md` -- leads from LinkedIn engagement
- `LinkedIn Marketing/prospect_research_workflow.md` -- enriches lead data
- `Security Ops/trojan_horse_*.md` -- triggers probing for qualified leads
- `Security Ops/osint_risk_profile_workflow.md` -- triggers OSINT for internal AI targets

## Continuous Improvement

This workflow follows the self-improvement loop defined in `CLAUDE.md`. When something breaks:
1. Read the full error trace
2. Fix the tool and verify it works
3. Update this workflow with what you learned
4. If it uses paid API credits, ask before retrying

**What to document here as you learn:**
- Supabase API edge cases (connection timeouts, RLS policy conflicts, data type issues)
- Validation rules that need adjusting based on real lead data
- ICP qualification scoring calibration -- which criteria actually predict paying clients
- Lead sources that produce the highest quality vs. lowest quality prospects

Never overwrite this workflow without asking. Refine it as you go.

---

**Learnings log:**
*(Add entries here as you encounter issues and solve them)*

## Current Tools

| Tool | Filename | Purpose | Status |
|------|----------|---------|--------|
| -- | -- | No tools built yet | Pending |

## Notes

- All database interactions use the Supabase API (REST or Python client library `supabase-py`)
- The lead processing script should be a simple, deterministic Python script -- no AI reasoning needed here
- The intake questionnaire currently exists on the website but needs significant improvement
- Lead data should never be stored outside Supabase (single source of truth)
- Monthly review: conversion rates per source, per approach type, per industry
