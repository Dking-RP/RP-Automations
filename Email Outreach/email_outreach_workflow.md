# Email Outreach Workflow

> Department: Email Outreach | Status: Draft | Last Updated: 2026-03-09

## Objective

Send targeted outreach emails to prospects via Outlook based on how the lead was acquired and what AI systems they use. Track opens, replies, and manage follow-up sequences. The outreach method is determined by the lead source: Trojan Horse (with Vulnerability Preview), Compliance Play (regulatory angle), or OSINT Risk Brief (internal AI targets).

## Email Platform

**Microsoft Outlook** via Microsoft Graph API. All emails are sent from the founder's Outlook account to maintain personal authenticity -- this is not mass email, it's targeted 1-to-1 outreach.

## Required Inputs

| Input | Source | Description |
|-------|--------|-------------|
| Lead details | Supabase `leads` table | Name, email, company, role, AI stack |
| Lead source / approach | Supabase `leads` table | `trojan_horse`, `compliance`, `osint`, `sign_up` |
| Vulnerability Preview | Supabase storage (if applicable) | PDF attachment for Trojan Horse leads |
| Risk Brief | Supabase storage (if applicable) | PDF attachment for OSINT leads |
| Contact person | Supabase `leads` table | CTO / Head of Engineering / Founder |
| Brand templates | `Brand Assets/` | Branded email HTML templates |

## Email Templates

### Template 1: Trojan Horse (Post-Probe)
**Trigger:** Vulnerability Preview is ready (lead status: `preview_ready`)

```
Subject: [Company] AI security -- 3 findings from a quick test

Hi [First Name],

I tested your [AI feature name] against the OWASP LLM Top 10 and found
[X] vulnerabilities -- including [most alarming finding in plain English].

I've attached a brief with the details.

Would be happy to walk you through it and discuss what a full security
audit would look like. Free 15-minute call?

[Booking link]

Best,
[Founder name]
Regent Protocol
```

### Template 2: Sign-Up / Paywalled (Post-Probe)
**Trigger:** Paywalled probe complete (lead status: `preview_ready`, probe_type: `paywalled`)

```
Subject: Security gaps in [Product Name]'s AI assistant

Hi [First Name],

I recently signed up for [Product Name] and noticed some concerning
security gaps in your AI assistant. I found [X] vulnerabilities just
through normal use -- here's a quick summary.

[Inline summary or attached Vulnerability Preview]

I specialise in LLM security audits mapped to the OWASP LLM Top 10.
Would a quick call to discuss be helpful?

[Booking link]

Best,
[Founder name]
Regent Protocol
```

### Template 3: Compliance Play (Regulated Industries)
**Trigger:** Lead is in a regulated sector (fintech, healthtech, legal tech)

```
Subject: EU AI Act compliance -- is [Company] ready?

Hi [First Name],

I noticed your team is using AI [internally/in your product] for
[specific use case]. Under the EU AI Act (enforcement begins August
2026), companies using AI in high-risk decision-making need to
demonstrate they've assessed and mitigated AI-specific security risks.

Most companies haven't started -- have you?

We offer a 14-day AI security audit mapped to OWASP and EU AI Act
standards. Happy to chat about what compliance looks like for
[Company].

[Booking link]

Best,
[Founder name]
Regent Protocol
```

### Template 4: OSINT Risk Brief (Internal AI)
**Trigger:** OSINT Risk Brief is ready (lead status: `risk_brief_ready`)

```
Subject: AI security risks at [Company] -- based on your tech stack

Hi [First Name],

I noticed from [source -- job listings/blog/conference talk] that your
team recently deployed [AI use case] using [framework/model].

I built a replica of the kind of system your team is likely using and
found [X] critical vulnerabilities. I've attached a risk brief with
the details and a short video demo.

Happy to do a quick call to discuss what a full assessment would
look like for [Company].

[Booking link]

Best,
[Founder name]
Regent Protocol
```

## Follow-Up Sequence

If no reply to the initial email:

| Day | Action | Content |
|-----|--------|---------|
| Day 0 | Initial email | Template based on approach type |
| Day 3 | Follow-up 1 | Short nudge: "Just making sure this landed in your inbox..." |
| Day 7 | Follow-up 2 | Add value: share a relevant LinkedIn post or article about AI security |
| Day 14 | Follow-up 3 | Final: "No worries if the timing isn't right. Happy to revisit when it makes sense." |
| Day 14+ | Close | Mark lead as `outreach_complete_no_reply` in Supabase |

If reply received at any stage: mark as `engaged`, stop the sequence, handle manually.

## Workflow Steps

### Step 1: Lead Selection
- Pull leads with status `preview_ready`, `risk_brief_ready`, or `qualified` from Supabase
- Determine the correct template based on lead source and approach type
- Check that the contact email is valid

### Step 2: Email Personalisation
- Populate the template with lead-specific data (name, company, AI feature, findings)
- Attach the Vulnerability Preview or Risk Brief PDF if applicable
- Apply branded HTML template from `Brand Assets/`

### Step 3: Send via Outlook API
- Send the email using Microsoft Graph API
- Log in Supabase:
  - `outreach_log`: email sent, template used, date, lead_id
  - Update lead status to `outreach_sent`

### Step 4: Follow-Up Management
- Track days since initial send
- At each follow-up milestone (Day 3, 7, 14), check for replies
- If no reply: send the next follow-up in the sequence
- If reply received: update status to `engaged`, stop sequence, notify founder

### Step 5: Tracking & Reporting
- Log all outreach activity in Supabase
- Track metrics:
  - Emails sent per approach type
  - Reply rate per template
  - Conversion rate (reply → discovery call → paid client)
- Monthly review: which templates/approaches convert best

## Expected Outputs

| Output | Format | Destination |
|--------|--------|-------------|
| Sent emails | Via Outlook | Prospect inbox |
| Outreach log | Structured data | Supabase `outreach_log` table |
| Lead status updates | Status change | Supabase `leads` table |
| Follow-up schedule | Scheduled tasks | Supabase `follow_ups` table |
| Performance metrics | Aggregated data | Supabase (for reporting) |

## Edge Cases & Error Handling

| Scenario | Action |
|----------|--------|
| Email bounces | Log `email_bounced`, mark lead for email verification |
| Out-of-office reply | Pause follow-ups, resume after their return date |
| "Not interested" reply | Mark `not_interested`, stop sequence, respect their decision |
| "Forward to colleague" reply | Add new contact, restart sequence with them |
| Outlook API rate limit | Queue emails, send with delays between batches |
| Missing contact email | Flag for LinkedIn DM approach instead |
| Brand templates not yet created | Use plain text versions of templates |

## API Configuration

```
Microsoft Graph API:
  Endpoint: https://graph.microsoft.com/v1.0/me/sendMail
  Auth: OAuth 2.0 (Azure AD app registration required)
  Scopes: Mail.Send, Mail.ReadWrite
  Credentials: Stored in .env (OUTLOOK_CLIENT_ID, OUTLOOK_CLIENT_SECRET, OUTLOOK_TENANT_ID)
```

## Continuous Improvement

This workflow follows the self-improvement loop defined in `CLAUDE.md`. When something breaks:
1. Read the full error trace
2. Fix the tool and verify it works
3. Update this workflow with what you learned
4. If it uses paid API credits, ask before retrying

**What to document here as you learn:**
- Outlook API quirks (token refresh timing, rate limit behaviour, formatting issues)
- Subject lines that get opened vs. ignored -- track open rates per template
- Follow-up timing that produces the best reply rates
- Email deliverability issues (spam folder, blocked domains)

Never overwrite this workflow without asking. Refine it as you go.

---

**Learnings log:**
*(Add entries here as you encounter issues and solve them)*

## Current Tools

| Tool | Filename | Purpose | Status |
|------|----------|---------|--------|
| -- | -- | No tools built yet | Pending |

## Notes

- This is NOT mass email -- it's targeted, personalised 1-to-1 outreach
- Keep volume low: 5-10 outreach emails per day maximum to avoid spam flags
- Every outreach email should feel like it was written specifically for that person
- The Vulnerability Preview / Risk Brief attachment is what makes this approach work -- it's proof, not a pitch
- Outreach tracking data feeds into the monthly review process (see Lead Gen)
- An Azure AD app registration is needed for Outlook API access -- this goes in `Shared Resources/`
