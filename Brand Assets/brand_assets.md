# Brand Assets

> Department: Brand Assets | Status: Draft | Last Updated: 2026-03-09

## Objective

Manage and document all Regent Protocol brand assets -- logo, colours, fonts, email templates, report templates, and visual guidelines. These assets are referenced by multiple departments for consistent branding across all client-facing materials.

## Brand Identity

**Company:** Regent Protocol
**Positioning:** AI-native security consultancy
**Tagline:** Securing AI systems before attackers find the gaps
**Tone:** Professional, direct, technically credible, approachable (not corporate)

## Visual Assets (Pending)

The founder will create brand assets. Once available, document them here:

### Logo
- Primary logo: `[filename pending]`
- Icon/mark: `[filename pending]`
- Light background variant: `[filename pending]`
- Dark background variant: `[filename pending]`

### Colour Palette
- Primary: `[pending]`
- Secondary: `[pending]`
- Accent: `[pending]`
- Background: `[pending]`
- Text: `[pending]`

*Note: The RP website currently uses a space/dark theme with particle animations. Brand colours should be derived from or aligned with the website design.*

### Typography
- Heading font: `[pending]`
- Body font: `[pending]`
- Code/monospace: `[pending]`

## Templates (To Be Created)

### 1. Vulnerability Preview Template
- **Used by:** `Security Ops/vulnerability_preview_workflow.md`
- **Format:** PDF, 1 page
- **Contents:** RP branding, 2-3 findings, severity indicators, CTA
- **Status:** Not yet created

### 2. Full Audit Report Template
- **Used by:** `Security Ops/full_audit_workflow.md`
- **Format:** PDF, 10-15 pages
- **Contents:** Cover page, executive summary, findings (with severity/evidence/remediation), threat model diagram, remediation checklist
- **Status:** Not yet created

### 3. Agent Audit Report Template
- **Used by:** `Security Ops/agent_audit_workflow.md`
- **Format:** PDF, 15-20 pages
- **Contents:** Everything from audit report + agent capability map, permission analysis, architecture remediation
- **Status:** Not yet created

### 4. Monthly Security Brief Template
- **Used by:** `Security Ops/ongoing_monitoring_workflow.md`
- **Format:** PDF, 1-2 pages
- **Contents:** Scan summary, new findings, threat landscape, recommendations
- **Status:** Not yet created

### 5. Email Templates (Branded HTML)
- **Used by:** `Email Outreach/email_outreach_workflow.md`
- **Format:** HTML email templates
- **Variants:** Trojan Horse, Compliance Play, OSINT Risk Brief, Follow-up series
- **Status:** Not yet created (using plain text until brand assets are ready)

### 6. Client Intake Questionnaire
- **Used by:** `Lead Gen/lead_processing_workflow.md`
- **Format:** Web form (on RP website) or PDF
- **Contents:** AI systems, data access, security measures, compliance needs, budget/timeline
- **Status:** Basic version exists on website, needs significant improvement

### 7. Risk Brief Template
- **Used by:** `Security Ops/osint_risk_profile_workflow.md`
- **Format:** PDF, 1-2 pages
- **Contents:** Company overview, identified AI usage, top vulnerabilities, attack scenarios, CTA
- **Status:** Not yet created

## Directory Structure

```
Brand Assets/
├── brand_assets.md          -- This file
├── logos/                   -- Logo files (pending)
├── templates/
│   ├── vulnerability_preview/
│   ├── audit_report/
│   ├── agent_audit_report/
│   ├── monthly_brief/
│   ├── risk_brief/
│   ├── email/
│   └── intake_questionnaire/
└── guidelines/              -- Brand usage guidelines (pending)
```

## Continuous Improvement

This workflow follows the self-improvement loop defined in `CLAUDE.md`. When something breaks:
1. Read the full error trace
2. Fix the tool and verify it works
3. Update this workflow with what you learned
4. If it uses paid API credits, ask before retrying

**What to document here as you learn:**
- Template rendering issues across email clients (Outlook, Gmail, Apple Mail)
- PDF generation quirks with reportlab (fonts, layout, image handling)
- Brand consistency problems spotted across outputs

Never overwrite this workflow without asking. Refine it as you go.

---

**Learnings log:**
*(Add entries here as you encounter issues and solve them)*

## Current Tools

| Tool | Filename | Purpose | Status |
|------|----------|---------|--------|
| -- | -- | No tools built yet | Pending |

## Notes

- Brand assets are a dependency for: email outreach, report generation, and the Vulnerability Preview pipeline
- Until brand assets are created, workflows should use clean plain-text formatting
- The website's existing design (`regent-protocol-site`) should inform the brand palette
- Report templates will likely use `reportlab` (Python) for PDF generation
- Email templates should be responsive HTML that works across Outlook, Gmail, and Apple Mail
