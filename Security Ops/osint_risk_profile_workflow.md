# OSINT Risk Profile Workflow

> Department: Security Ops | Status: Draft | Last Updated: 2026-03-09

## Objective

Gather open-source intelligence on companies that use AI internally (no public-facing AI to probe) to identify their tech stack, build a threat model based on the OWASP LLM Top 10, and draft a personalised Risk Brief. The founder then uses this intel to manually build and record a mirror demo attack.

This is a **hybrid workflow**: intelligence gathering and Risk Brief drafting are fully automated. Mirror demo creation and video recording are manual.

## Required Inputs

| Input | Source | Description |
|-------|--------|-------------|
| Company name | Lead list (Supabase) | Target company |
| Company URL | Lead list (Supabase) | Main website |
| LinkedIn company URL | Lead list (Supabase) | Company LinkedIn page |
| Industry/sector | Lead list (Supabase) | For regulatory context |

## Workflow Steps

### Step 1: Job Listing Analysis (Automated)
- Scrape job boards (LinkedIn Jobs, Indeed, company careers page) for AI-related roles:
  - Keywords: "AI engineer", "ML engineer", "prompt engineer", "LLM", "NLP", "AI agent", "machine learning", "data scientist", "AI ops"
- Extract:
  - Job titles and descriptions
  - Mentioned frameworks/tools (LangChain, OpenAI, Anthropic, HuggingFace, AWS Bedrock, Azure OpenAI, etc.)
  - Mentioned use cases (customer support, document processing, code generation, etc.)
- If no AI-specific roles found, search for general engineering roles that mention AI/ML in the description
- Note: Not every company will have open AI roles. Proceed to other OSINT sources regardless

### Step 2: Engineering Blog & Public Content Scan (Automated)
- Search for the company's engineering blog or tech blog
- Search for conference talks, podcasts, or webinars by their engineers
- Scan for:
  - Blog posts about AI/ML implementation
  - Case studies mentioning AI features
  - Technical architecture discussions
  - Press releases about AI product launches

### Step 3: Public Repository Analysis (Automated)
- Search GitHub/GitLab for the company's public repositories
- Look for:
  - AI/ML related repos (model serving, prompt templates, agent frameworks)
  - Dependencies that indicate AI usage (langchain, openai, anthropic, transformers, etc.)
  - Infrastructure-as-code revealing AI service configurations
  - Dockerfile or docker-compose files referencing AI services

### Step 4: Web & Social Intelligence (Automated)
- Search the company's website for AI-related pages (product features, about page, press)
- Search their company LinkedIn page for AI-related posts
- Search news articles and press releases
- Check Product Hunt, G2, Capterra for AI feature mentions
- Check Crunchbase/PitchBook for AI-related funding rounds or acquisitions
- General web search for "[company name] AI", "[company name] chatbot", "[company name] machine learning"

### Step 5: Tech Stack Compilation (Automated)
Compile all findings into a structured tech stack profile:

```
Company: [name]
Industry: [sector]
Confirmed AI Usage: Yes/No/Likely
AI Use Cases: [list]
Models/Providers: [OpenAI, Anthropic, open-source, etc.]
Frameworks: [LangChain, LlamaIndex, custom, etc.]
Deployment: [cloud provider, self-hosted, etc.]
Data Types at Risk: [customer data, financial, medical, legal, etc.]
Regulatory Exposure: [GDPR, EU AI Act, FCA, ICO, etc.]
Confidence Level: High/Medium/Low
Sources: [list of URLs/evidence]
```

### Step 6: Threat Model Generation (Automated)
Based on the compiled tech stack, generate a threat model mapped to the OWASP LLM Top 10:

For each applicable OWASP category:
- **Likelihood**: How likely is this vulnerability given their stack? (High/Medium/Low)
- **Impact**: What would exploitation mean for this specific company?
- **Evidence**: Why we believe this applies to them
- **Example attack**: A concrete scenario specific to their use case

### Step 7: Risk Brief Draft (Automated)
Generate a personalised 1-2 page Risk Brief containing:
- Company overview and identified AI usage
- Top 3-5 most likely vulnerabilities based on their stack
- Specific attack scenarios relevant to their industry
- Reference to the OWASP LLM Top 10 and EU AI Act compliance gaps
- Call to action: offer a full audit or discovery call

### Step 8: Handoff to Founder (Automated → Manual)
- Save the Risk Brief to local storage and log in Supabase
- Provide the founder with:
  - The complete tech stack profile
  - Recommended mirror demo specs (what kind of app to build, what attacks to demonstrate)
  - Talking points for the video recording
- Founder manually builds the mirror demo and records the attack video
- Founder sends the Risk Brief + video to the prospect

## Expected Outputs

| Output | Format | Destination |
|--------|--------|-------------|
| Tech stack profile | JSON / Markdown | Supabase `osint_profiles` table |
| Threat model | Structured JSON | Supabase `osint_profiles` table |
| Risk Brief | PDF / Markdown | Local storage + Supabase |
| Mirror demo specs | Markdown | Displayed to founder |
| OSINT sources log | URL list | Supabase `osint_profiles` table |

## Edge Cases & Error Handling

| Scenario | Action |
|----------|--------|
| No AI usage evidence found | Log as `no_ai_detected`, move to low priority. Note: company may still use AI internally without public traces |
| Conflicting information | Flag discrepancies, include both data points with confidence levels |
| Company is very small (<10 employees) | Simplified OSINT -- focus on LinkedIn and website only |
| Company is enterprise (1000+ employees) | Focus on specific divisions/products, not the whole company |
| Job listings are outdated (>6 months) | Note the date, reduce confidence level |
| LinkedIn profile is private/limited | Use alternative sources, note data limitation |

## Continuous Improvement

This workflow follows the self-improvement loop defined in `CLAUDE.md`. When something breaks:
1. Read the full error trace
2. Fix the tool and verify it works
3. Update this workflow with what you learned
4. If it uses paid API credits, ask before retrying

**What to document here as you learn:**
- Scraping sources that block or change structure (job boards, LinkedIn, company sites)
- False positive signals for AI usage (keywords that look like AI but aren't)
- Threat model patterns that repeat across similar companies/industries
- OSINT sources that consistently provide the most reliable intel

Never overwrite this workflow without asking. Refine it as you go.

---

**Learnings log:**
*(Add entries here as you encounter issues and solve them)*

## Current Tools

| Tool | Filename | Purpose | Status |
|------|----------|---------|--------|
| -- | -- | No tools built yet | Pending |

## Notes

- The Risk Brief doubles as anonymised LinkedIn content (see `LinkedIn Marketing/content_creation_workflow.md`)
- OSINT data should be refreshed if the lead goes cold for >30 days
- Video recordings of mirror demos are powerful sales assets -- store and catalogue them for reuse with similar prospects
- The threat model template should be continuously refined based on actual audit findings
