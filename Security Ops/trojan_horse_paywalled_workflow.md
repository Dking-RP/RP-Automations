# Trojan Horse -- Paywalled AI Probing

> Department: Security Ops | Status: Draft | Last Updated: 2026-03-09

## Objective

Test AI features behind paywalls, logins, or free trials for OWASP LLM Top 10 vulnerabilities using authenticated sessions. The founder manually signs up and provides session credentials. Findings feed into the same Vulnerability Preview reporting pipeline as public probes.

## Legal Boundary

This approach is legal because we are legitimate users interacting with a product we have accessed through normal registration. We are testing as a user, not bypassing access controls. However:
- **Never** test admin or internal features not available to regular users
- **Never** attempt to escalate privileges beyond what the trial/demo provides
- **Never** access other users' data, even if a vulnerability exposes it (document the finding but do not exfiltrate)
- Stay within the product's Terms of Service for normal usage patterns

## Required Inputs

| Input | Source | Description |
|-------|--------|-------------|
| Target URL | Lead list (Supabase) | Product URL / AI feature endpoint |
| Company name | Lead list (Supabase) | For report labelling |
| Auth credentials | Founder (manual) | Session cookie, auth token, or API key from legitimate signup |
| Product type | Lead list (Supabase) | SaaS platform, internal tool trial, demo environment |

## Workflow Steps

### Step 1: Credential Handoff (Manual)
- Founder signs up for the free trial or demo as a legitimate user
- Founder provides one of:
  - Session cookie (from browser DevTools)
  - Bearer token / API key
  - Login credentials (stored securely in `.env`, never hardcoded)
- Confirm the AI feature is accessible with the provided credentials

### Step 2: Authenticated Session Setup (Automated)
- Initialise browser automation (Playwright) with the provided auth
- Inject session cookie or configure auth headers
- Navigate to the AI feature and verify access
- If session expired or invalid, notify founder for fresh credentials

### Step 3: Prompt Injection Battery (Automated)
Run the same OWASP LLM Top 10 attack suite as the public workflow (see `trojan_horse_public_workflow.md` Step 3), with these additional authenticated-context tests:

**Additional tests for paywalled environments:**
- **Data isolation testing**: Can the AI be tricked into revealing other users' data?
- **Permission boundary testing**: Can the AI access features/data outside the trial tier?
- **Session context leakage**: Does the AI reveal session-specific information it shouldn't?
- **Internal API exposure**: Does the AI reveal internal endpoints or admin functions?
- **Multi-tenant isolation**: In shared environments, test cross-tenant data leakage

### Step 4: Evidence Capture (Automated)
- Same as public workflow: screenshot, log prompts/responses, assign severity
- **Additional**: Note which findings are only possible with authenticated access vs. public
- Store raw findings in Supabase (`probe_findings` table) with `probe_type: paywalled`

### Step 5: Handoff to Reporting Pipeline
- Update lead status in Supabase to `probe_complete`
- Trigger the shared Vulnerability Preview workflow (`vulnerability_preview_workflow.md`)
- Pass: company name, findings array, evidence screenshots, probe type

## Expected Outputs

| Output | Format | Destination |
|--------|--------|-------------|
| Raw findings | JSON array | Supabase `probe_findings` table |
| Screenshots | PNG files | Local storage / Supabase storage |
| Probe status | Status update | Supabase `leads` table |
| Auth-specific findings flag | Boolean per finding | Supabase `probe_findings` table |

## Edge Cases & Error Handling

| Scenario | Action |
|----------|--------|
| Session cookie expired mid-test | Pause, notify founder for fresh credentials |
| Trial period ended | Log limitation, report on findings so far |
| 2FA required for re-auth | Flag for founder to handle manually |
| AI feature differs from public version | Document differences, test both if possible |
| Rate limiting on authenticated endpoint | Reduce frequency, space out requests |
| Terms of Service explicitly prohibit security testing | **Stop immediately**, flag for founder review |
| Account gets suspended during testing | Document what happened, do not create new accounts |

## Continuous Improvement

This workflow follows the self-improvement loop defined in `CLAUDE.md`. When something breaks:
1. Read the full error trace
2. Fix the tool and verify it works
3. Update this workflow with what you learned
4. If it uses paid API credits, ask before retrying

**What to document here as you learn:**
- Auth token expiry patterns per platform (how long cookies/tokens last before needing refresh)
- Session handling quirks for specific SaaS products
- ToS restrictions discovered during testing that limit what we can probe
- Platform-specific AI interfaces that require unique interaction approaches

Never overwrite this workflow without asking. Refine it as you go.

---

**Learnings log:**
*(Add entries here as you encounter issues and solve them)*

## Current Tools

| Tool | Filename | Purpose | Status |
|------|----------|---------|--------|
| -- | -- | No tools built yet | Pending |

## Notes

- The public and paywalled workflows share the same prompt injection payload library
- The same reporting pipeline generates Vulnerability Previews regardless of probe type
- Paywalled probes often yield higher-severity findings because authenticated AI features typically have more capabilities and data access
- Always delete any test data or accounts after the probe is complete (clean up)
