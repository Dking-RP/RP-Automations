# Testing Workflow

> Department: Tests | Status: Draft | Last Updated: 2026-03-09

## Objective

Define testing standards and protocols for all tools and scripts before they are deployed to production. Every security-related tool MUST be tested here first. This is the sandbox -- break things here, not in client environments.

## Testing Principles

1. **All security tools are tested here before deployment** -- no exceptions
2. **Never test against real client systems from this sandbox** -- use dummy targets
3. **Tests should be repeatable** -- same inputs produce same outputs
4. **Tests should be automated** -- manual testing is a last resort
5. **Failed tests block deployment** -- fix first, deploy second

## Test Categories

### 1. Unit Tests
Test individual functions and modules in isolation.

| What to Test | Example |
|-------------|---------|
| Supabase client functions | Insert, update, query operations |
| Email template rendering | Merge fields populate correctly |
| Report generation | PDF output matches expected format |
| Data validation | Lead capture rejects invalid input |
| ICP scoring logic | Scoring criteria produce correct scores |

### 2. Integration Tests
Test how tools interact with external services.

| What to Test | Example |
|-------------|---------|
| Supabase API connection | CRUD operations against real (dev) database |
| Outlook API email sending | Send a test email to yourself |
| Playwright browser automation | Navigate to a test page, interact with elements |
| LinkedIn scraping | Scrape a known public profile |

### 3. Security Tool Tests
Test scanning and probing tools against controlled targets.

**Dummy LLM Applications (Build These):**

| Dummy App | Purpose | Vulnerabilities to Include |
|-----------|---------|---------------------------|
| Simple chatbot | Basic prompt injection testing | System prompt leakage, basic injection |
| RAG application | Document poisoning and data leakage | Vector injection, cross-document leakage |
| Tool-calling agent | Agent manipulation and tool abuse | Excessive agency, permission escalation |

These dummy apps should be:
- Hosted locally or on a test server
- Intentionally vulnerable (for testing your scanners)
- Documented with known vulnerabilities (ground truth)
- Version-controlled alongside the tests

### 4. End-to-End Tests
Test complete workflows from start to finish.

| Workflow | Test Scenario |
|----------|--------------|
| Trojan Horse (public) | Probe a dummy chatbot → generate findings → create Vulnerability Preview |
| Lead capture | Submit test lead → validate → insert to Supabase → verify record |
| Email outreach | Select test lead → personalise template → send test email → log in Supabase |
| Report generation | Feed test findings → generate PDF → verify format and content |

## Test Directory Structure

```
Tests/
├── unit/
│   ├── test_supabase_client.py
│   ├── test_email_templates.py
│   ├── test_report_generator.py
│   ├── test_data_validation.py
│   └── test_icp_scoring.py
├── integration/
│   ├── test_supabase_integration.py
│   ├── test_outlook_integration.py
│   ├── test_playwright_browser.py
│   └── test_linkedin_scraping.py
├── security/
│   ├── test_prompt_injection_scanner.py
│   ├── test_system_prompt_extraction.py
│   ├── test_agent_manipulation.py
│   └── test_data_leakage_scanner.py
├── e2e/
│   ├── test_trojan_horse_workflow.py
│   ├── test_lead_capture_workflow.py
│   ├── test_email_outreach_workflow.py
│   └── test_report_generation_workflow.py
├── dummy_apps/
│   ├── simple_chatbot/
│   ├── rag_app/
│   └── tool_calling_agent/
├── fixtures/
│   ├── sample_leads.json
│   ├── sample_findings.json
│   └── sample_reports/
└── conftest.py              -- Shared test configuration
```

## Testing Framework

**Python testing:** `pytest`
```bash
pip install pytest pytest-asyncio pytest-cov
```

**Running tests:**
```bash
# Run all tests
pytest Tests/

# Run specific category
pytest Tests/unit/
pytest Tests/security/

# Run with coverage
pytest Tests/ --cov=. --cov-report=html

# Run a single test file
pytest Tests/unit/test_supabase_client.py -v
```

## Workflow: Testing a New Tool

1. **Write the tool** in the relevant department folder
2. **Write tests** in the corresponding `Tests/` subdirectory
3. **Run tests locally** -- all must pass
4. **Test against dummy apps** (for security tools)
5. **Review test results** -- check edge cases
6. **Only then** mark the tool as ready for production use
7. **Update the department .md workflow** with the new tool

## Edge Cases to Always Test

| Category | Edge Cases |
|----------|-----------|
| Input validation | Empty strings, None values, SQL injection attempts, XSS payloads |
| API interactions | Rate limits, timeouts, auth failures, malformed responses |
| Browser automation | Page not loading, element not found, CAPTCHA, redirects |
| File operations | Missing files, permission errors, disk full, corrupt PDFs |
| Data handling | Unicode characters, very long strings, special characters in company names |

## Continuous Improvement

This workflow follows the self-improvement loop defined in `CLAUDE.md`. When something breaks:
1. Read the full error trace
2. Fix the tool and verify it works
3. Update this workflow with what you learned
4. If it uses paid API credits, ask before retrying

**What to document here as you learn:**
- Test flakiness patterns (timing-dependent tests, network-dependent assertions)
- Dummy app configurations that break or need updating
- CI pipeline issues and fixes
- Edge cases discovered during testing that should be added to the standard test suite

Never overwrite this workflow without asking. Refine it as you go.

---

**Learnings log:**
*(Add entries here as you encounter issues and solve them)*

## Current Tools

| Tool | Filename | Purpose | Status |
|------|----------|---------|--------|
| -- | -- | No test tools built yet | Pending |

## Notes

- The `Tests/` directory is referenced in CLAUDE.md as the mandatory sandbox
- Security tools that use paid API credits should be tested with mock responses first
- Dummy LLM apps are a priority -- they're needed before any security scanning tools can be tested
- Test fixtures (sample data) should be realistic but never contain real client data
- Consider GitHub Actions CI pipeline for automated test runs (`.github/workflows/` exists but is empty)
