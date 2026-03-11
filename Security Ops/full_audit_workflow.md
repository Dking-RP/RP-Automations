# Full LLM Security Audit -- Service Delivery

> Department: Security Ops | Status: Draft | Last Updated: 2026-03-09

## Objective

Deliver a comprehensive LLM Security Audit (Service 1 -- Flagship). This is the paid engagement triggered after a prospect converts from the Trojan Horse outreach. Systematically test all of the client's LLM-powered systems against the full OWASP LLM Top 10 and deliver a professional audit report with remediation guidance.

## Pricing

- GBP 2,000 introductory (first 3-5 design partners)
- GBP 2,500-3,000 standard (once case studies are established)
- Delivery timeline: 14 days from scope agreement

## Required Inputs

| Input | Source | Description |
|-------|--------|-------------|
| Client details | Supabase `clients` table | Company name, contacts, industry |
| Scope agreement | Email / signed doc | Which systems to test, boundaries, exclusions |
| System access | Client-provided | API keys, test accounts, staging environments |
| Intake questionnaire | Completed form | Tech stack, architecture, data flows |
| Baseline findings | Supabase `probe_findings` | Trojan Horse findings (if applicable) |

## Deliverables

| Deliverable | Format | Description |
|-------------|--------|-------------|
| Security Report | PDF (10-15 pages) | Full findings with severity, evidence, and fixes |
| Executive Summary | PDF (1 page) | Non-technical overview for stakeholders |
| Threat Model Diagram | Visual (PNG/PDF) | Map of all attack surfaces |
| Remediation Checklist | PDF / Markdown | Prioritised fixes with code examples and effort estimates |
| Walkthrough Call | 30-min video call | Live demo of the most critical findings |

## Workflow Steps

### Phase 1: Client Onboarding (Day 1-2)

**Step 1: Intake Questionnaire Review**
- Send the client intake questionnaire (see `Lead Gen/` for template)
- Review responses to understand:
  - What LLM-powered features they have (chatbots, RAG, copilots, agents)
  - Which models/providers they use (OpenAI, Anthropic, open-source, fine-tuned)
  - What data the LLM has access to (customer data, internal docs, APIs)
  - Current security measures (input filtering, output sanitisation, rate limiting)
  - Deployment architecture (cloud, self-hosted, hybrid)

**Step 2: Scope Definition**
- Define which systems are in scope
- Agree on testing boundaries (production vs. staging, data access limits)
- Confirm timeline and communication channels
- Document any systems explicitly excluded from testing

**Step 3: Access Setup**
- Receive test credentials / API keys from client
- Store securely in `.env` (never commit, never log)
- Verify access to all in-scope systems
- Set up logging for all test interactions (audit trail)

### Phase 2: Testing (Day 3-10)

**Step 4: Automated Scanning**
Run automated vulnerability scans against each in-scope system:
- Deploy Garak / PromptFoo / custom scanning tools
- Execute the full OWASP LLM Top 10 test suite
- Log all results with timestamps and evidence

**Step 5: Manual Testing**
Go deeper on areas where automated tools have limitations:
- Context-specific prompt injection crafted for their use case
- Business logic abuse scenarios
- Multi-step attack chains
- Social engineering vectors specific to their AI's persona/role
- Edge cases in their specific domain (financial, medical, legal)

**Step 6: Architecture Review**
Assess the security of their LLM architecture:
- Input validation and sanitisation pipeline
- Output filtering and content moderation
- Model access controls and API key management
- Data flow analysis (what data enters/leaves the LLM)
- Logging and monitoring capabilities
- Guardrails and safety mechanisms

### Phase 3: Reporting (Day 11-13)

**Step 7: Finding Classification**
For each vulnerability found:
- **Title**: Clear, descriptive name
- **OWASP Category**: LLM01-LLM10 mapping
- **Severity**: Critical / High / Medium / Low / Informational
- **Description**: What the vulnerability is
- **Evidence**: Screenshots, prompt/response pairs, logs
- **Impact**: Real-world consequences if exploited
- **Remediation**: Specific fix with code examples where applicable
- **Effort Estimate**: How long the fix would take (hours/days)

**Step 8: Report Generation**
- Compile findings into the 10-15 page report template
- Generate the 1-page executive summary
- Create the threat model diagram
- Build the prioritised remediation checklist
- Apply Regent Protocol branding

**Step 9: Quality Assurance**
- Review all findings for accuracy
- Verify evidence is clear and reproducible
- Confirm remediation advice is practical and specific
- Check for any client-sensitive data that should be redacted
- Proofread for professionalism and clarity

### Phase 4: Delivery (Day 14)

**Step 10: Report Delivery**
- Upload report to secure location (Supabase storage or encrypted link)
- Send to primary client contact
- Log delivery in Supabase `audits` table

**Step 11: Walkthrough Call**
- Schedule 30-minute video call with client
- Walk through the most critical findings live
- Demo the top 2-3 vulnerabilities in real-time
- Answer technical questions
- Discuss remediation priorities

**Step 12: Follow-Up & Upsell**
- After the call, send:
  - Recording of the walkthrough (if permitted)
  - Updated remediation checklist with any discussed changes
- Plant seeds for:
  - **Ongoing Monitoring retainer** (`ongoing_monitoring_workflow.md`)
  - **AI Security Training Workshop** for their dev team
  - **AI Agent Audit** if they have agent capabilities (`agent_audit_workflow.md`)
- Update client status in Supabase

## Expected Outputs

| Output | Format | Destination |
|--------|--------|-------------|
| Full audit report | PDF (10-15 pages) | Client + Supabase storage |
| Executive summary | PDF (1 page) | Client + Supabase storage |
| Threat model diagram | PNG/PDF | Client + Supabase storage |
| Remediation checklist | PDF/Markdown | Client + Supabase storage |
| Walkthrough recording | Video | Client (if permitted) |
| Audit log | Structured data | Supabase `audits` table |

## Edge Cases & Error Handling

| Scenario | Action |
|----------|--------|
| Client's system goes down during testing | Pause, notify client, resume when restored |
| Critical vulnerability found mid-audit | Notify client immediately (don't wait for final report) |
| Client requests scope change mid-audit | Document change, adjust timeline/pricing if needed |
| Access credentials stop working | Contact client for refresh, document downtime |
| No significant findings | Report honestly, focus on architecture recommendations and hardening advice |
| Client wants to test production (not staging) | Extra caution, agree on acceptable risk, test during low-traffic hours |

## Continuous Improvement

This workflow follows the self-improvement loop defined in `CLAUDE.md`. When something breaks:
1. Read the full error trace
2. Fix the tool and verify it works
3. Update this workflow with what you learned
4. If it uses paid API credits, ask before retrying

**What to document here as you learn:**
- Client-specific testing quirks (unusual architectures, custom guardrails)
- Tools that work better for certain model providers or frameworks
- Reporting feedback from clients (what they found useful vs. confusing)
- Common vulnerability patterns per industry (fintech vs. healthtech vs. legal tech)

Never overwrite this workflow without asking. Refine it as you go.

---

**Learnings log:**
*(Add entries here as you encounter issues and solve them)*

## Current Tools

| Tool | Filename | Purpose | Status |
|------|----------|---------|--------|
| -- | -- | No tools built yet | Pending |

## Notes

- Every audit generates content: anonymised findings become LinkedIn posts, case studies (with permission), and portfolio pieces
- The audit report template needs to be created (see General task list)
- The intake questionnaire needs improvement (currently basic, lives on the website)
- For design partner audits (first 3-5), offer at the introductory GBP 2,000 rate and request a testimonial/case study in return
