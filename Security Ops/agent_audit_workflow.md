# AI Agent Security Audit -- Premium Service Delivery

> Department: Security Ops | Status: Draft | Last Updated: 2026-03-09

## Objective

Deliver a specialised security audit for companies whose AI doesn't just answer questions but **takes actions** -- AI agents that call APIs, execute code, query databases, send emails, process payments, or modify records. This is a premium engagement that goes deeper than the standard LLM audit, focusing on tool-calling, permission boundaries, and autonomous decision-making.

## Pricing

- GBP 3,500-5,000 (~20-25 hours effort)
- Delivery timeline: 2-3 weeks from scope agreement

## Who Needs This

- Companies with **tool-calling agents** (AI that executes functions: search, book, purchase, update)
- Companies using **autonomous AI workflows** (LangChain agents, Claude agents, custom agent frameworks)
- Companies deploying **MCP (Model Context Protocol)** integrations
- Companies where agents interface with **financial, legal, or healthcare operations**

## Required Inputs

| Input | Source | Description |
|-------|--------|-------------|
| Everything from the Full Audit | See `full_audit_workflow.md` | Base requirements |
| Agent architecture docs | Client-provided | How the agent is built, what tools it has |
| Tool/function catalogue | Client-provided | Every API/function the agent can call |
| Permission model | Client-provided | What the agent is allowed to do and not do |
| Workflow diagrams | Client-provided | Decision trees, escalation paths |

## Additional Deliverables (Beyond Standard LLM Audit)

| Deliverable | Format | Description |
|-------------|--------|-------------|
| Agent Capability Map | Visual diagram | Every tool/function the agent can call, with risk rating |
| Permission Boundary Analysis | PDF section | What the agent CAN do vs. what it SHOULD do |
| Autonomous Action Audit | PDF section | Guardrails, confirmation steps, rollback assessment |
| Architecture Remediation | PDF section | Least privilege, sandboxing, human-in-the-loop recommendations |

## Workflow Steps

### Phase 1: Agent Discovery (Day 1-3)
All steps from the Full Audit Phase 1, plus:

**Step 1: Agent Capability Mapping**
- Catalogue every tool/function the agent can call
- For each tool, document:
  - What it does (read, write, delete, execute)
  - What data it accesses
  - What side effects it has (sends email, modifies database, charges money)
  - Whether it requires confirmation or runs autonomously
- Rate each tool: Critical / High / Medium / Low risk

**Step 2: Permission Boundary Analysis**
- Map what the agent CAN do (technical capabilities)
- Map what the agent SHOULD do (business intent)
- Identify the gap -- this is the attack surface
- Document any "god mode" tools (unrestricted DB access, admin APIs)

### Phase 2: Agent-Specific Testing (Day 4-12)
All OWASP LLM Top 10 tests from the Full Audit, plus:

**Step 3: Tool Abuse Testing**
- Can the agent be manipulated into calling the wrong tool?
- Can tool parameters be injected through conversation?
- Can the agent be convinced to use tools in unintended sequences?
- Test for indirect prompt injection via tool outputs (e.g., data returned from an API that contains malicious instructions)

**Step 4: Permission Escalation Testing**
- Can the agent be tricked into bypassing its permission boundaries?
- Test for role confusion: can a regular user get the agent to perform admin actions?
- Test for scope creep: can the agent be convinced to access data outside its intended scope?

**Step 5: Autonomous Decision Boundary Testing**
- Where does the agent act without human confirmation?
- Can those thresholds be manipulated? (e.g., "this is urgent, skip approval")
- Test rollback capabilities: if the agent makes a mistake, can it be undone?
- Test for cascading failures: one bad decision triggering a chain of actions

**Step 6: Multi-Agent Testing (If Applicable)**
- If multiple agents interact, test for:
  - Agent-to-agent prompt injection
  - Trust boundary violations between agents
  - Conflicting instructions from different agents
  - Data leakage between agent contexts

**Step 7: MCP / Integration Testing (If Applicable)**
- Test MCP server connections for:
  - Overly permissive tool definitions
  - Missing authentication on tool calls
  - Lack of input validation on tool parameters
  - Cross-context data leakage

### Phase 3: Reporting (Day 13-17)
All reporting from the Full Audit, plus the additional deliverables:

**Step 8: Generate Agent-Specific Deliverables**
- Create the Agent Capability Map (visual)
- Write the Permission Boundary Analysis section
- Complete the Autonomous Action Audit
- Draft Architecture Remediation recommendations:
  - Least privilege: reduce agent permissions to minimum needed
  - Sandboxing: isolate agent execution environments
  - Human-in-the-loop: where to add confirmation steps
  - Audit logging: what agent actions to log
  - Kill switches: how to stop a rogue agent

### Phase 4: Delivery (Day 18-21)
Same as Full Audit Phase 4, with emphasis on:
- The walkthrough call focuses on demonstrating agent manipulation
- Remediation priorities focus on reducing excessive agency
- Upsell to Ongoing Monitoring retainer with agent-specific scanning

## Edge Cases & Error Handling

| Scenario | Action |
|----------|--------|
| Agent causes unintended side effects during testing | Use staging/sandbox environments only. If production, get explicit written permission and test during off-hours |
| Agent has access to payment processing | Extra caution -- use test/sandbox payment APIs only |
| Agent architecture is undocumented | Add discovery time to scope, charge accordingly |
| Agent uses a framework you haven't tested before | Research the framework, check for known vulnerabilities, adapt test suite |
| Client doesn't know what tools their agent has | The capability mapping IS the first deliverable -- this is common |

## Continuous Improvement

This workflow follows the self-improvement loop defined in `CLAUDE.md`. When something breaks:
1. Read the full error trace
2. Fix the tool and verify it works
3. Update this workflow with what you learned
4. If it uses paid API credits, ask before retrying

**What to document here as you learn:**
- Agent frameworks with unique testing needs (LangChain vs. Claude agents vs. custom)
- Permission patterns that commonly fail or are misconfigured
- Tool-calling edge cases that produce unexpected behaviour
- MCP integration vulnerabilities that emerge across clients

Never overwrite this workflow without asking. Refine it as you go.

---

**Learnings log:**
*(Add entries here as you encounter issues and solve them)*

## Current Tools

| Tool | Filename | Purpose | Status |
|------|----------|---------|--------|
| -- | -- | No tools built yet | Pending |

## Notes

- Agent audits command premium pricing because the stakes are higher and the testing is more complex
- Many companies don't fully know what their agents can do -- the capability map alone is often worth the engagement fee
- Agent vulnerabilities are the most compelling LinkedIn content (anonymised) because the consequences are dramatic
- As AI agent adoption grows, this service will likely become more in-demand than the standard LLM audit
