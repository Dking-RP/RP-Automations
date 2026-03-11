# Prospect Research & Scraping Workflow

> Department: LinkedIn Marketing | Status: Draft | Last Updated: 2026-03-09

## Objective

Research and profile target prospects by scraping LinkedIn (company pages, individual profiles, job listings) and the wider web to understand how each company uses AI. Build comprehensive prospect profiles in Supabase that feed into all other workflows: probing, outreach, engagement, and content creation.

## Required Inputs

| Input | Source | Description |
|-------|--------|-------------|
| Company name | Manual entry or lead list | Target company to research |
| Company website | Manual or auto-detected | Company URL |
| LinkedIn company URL | Manual or auto-detected | Company LinkedIn page |
| Industry/sector | Manual or auto-detected | For ICP matching |

## ICP Alignment (MIAT Framework)

This workflow's research targets are defined by the MIAT ICP (see `content_creation_workflow.md`):
- **Who:** CTOs, VP Engineering, technical founders at UK companies shipping AI in production
- **The principle:** Target yourself TWO major milestones back -- people who've built AI features but haven't thought seriously about security yet
- **Their struggle:** "We launched AI but we don't know if it's actually secure"

Use this lens when scoring ICP match and prioritising prospects.

## What We're Looking For

Not every company will have open AI roles or public AI features. The goal is to figure out **how** they're using AI, even when it's not obvious.

### Signals of AI Usage (Strongest → Weakest)

1. **Public AI features** -- chatbot on their website, AI-powered search, AI product
2. **AI-specific job listings** -- "AI engineer", "prompt engineer", "ML ops"
3. **Engineering blog posts** -- articles about their AI implementation
4. **Tech stack mentions** -- LangChain, OpenAI, Anthropic in job descriptions
5. **AI in job descriptions** -- non-AI roles mentioning "working with AI tools"
6. **Press/news** -- funding for AI, AI product launches, AI partnerships
7. **Conference talks** -- engineers speaking about AI at events
8. **LinkedIn posts** -- company or employee posts about AI adoption
9. **General tech adoption** -- using modern SaaS stack, likely using AI copilots internally
10. **Industry trends** -- competitors are using AI, so they probably are too

## Workflow Steps

### Step 1: LinkedIn Company Scraping
- Scrape the company's LinkedIn page:
  - Company size, industry, headquarters
  - Recent company posts (last 30 days)
  - Key employees (CTO, VP Engineering, Head of AI, founders)
  - "About" section for AI-related keywords

### Step 2: Job Listing Scraping
- Search LinkedIn Jobs, Indeed, and the company's careers page
- Keywords: "AI", "ML", "LLM", "NLP", "prompt engineer", "AI agent", "machine learning", "data scientist", "AI ops", "AI security"
- Also search for general engineering roles that mention AI in the description
- Extract:
  - Job titles and descriptions
  - Mentioned tools/frameworks
  - Mentioned use cases
  - Team size indicators

### Step 3: Company Website Analysis
- Scan the company's website for:
  - AI-powered features (chatbots, search, recommendations)
  - Product pages mentioning AI/ML
  - About/team pages with AI-related roles
  - Blog posts about AI implementation
  - Press releases about AI

### Step 4: Web Intelligence
- General web search for "[company] AI", "[company] machine learning", "[company] chatbot"
- Check:
  - News articles and press releases
  - Product Hunt, G2, Capterra listings
  - Crunchbase for funding rounds
  - GitHub for public repositories
  - Conference speaker lists
  - Podcast appearances by their engineers

### Step 5: Key Person Identification
- Identify the decision-maker(s) to target:
  - CTO / VP of Engineering (primary)
  - Head of AI / ML Lead (secondary)
  - CISO / Head of Security (for compliance angle)
  - Founder / CEO (for smaller companies)
- Scrape their LinkedIn profiles:
  - Headline, current role, background
  - Recent posts and activity
  - Mutual connections
  - Content they engage with

### Step 6: Profile Compilation
Compile all findings into a structured prospect profile:

```json
{
  "company": {
    "name": "",
    "website": "",
    "linkedin_url": "",
    "industry": "",
    "size": "",
    "location": "",
    "ai_usage_confirmed": true/false,
    "ai_usage_confidence": "high/medium/low",
    "ai_use_cases": [],
    "ai_tech_stack": [],
    "regulatory_exposure": [],
    "public_ai_features": [],
    "icp_match_score": 0-100
  },
  "contacts": [
    {
      "name": "",
      "role": "",
      "linkedin_url": "",
      "email": "",
      "recent_posts": [],
      "engagement_notes": ""
    }
  ],
  "approach_recommendation": "trojan_horse/paywalled/osint/compliance",
  "osint_sources": [],
  "last_updated": ""
}
```

### Step 7: Supabase Storage
- Insert or update the prospect profile in Supabase `leads` table
- Set the recommended approach type
- Set lead status to `researched`
- Flag for the appropriate next workflow:
  - `trojan_horse` → Security Ops probing
  - `paywalled` → Flag for manual signup
  - `osint` → OSINT Risk Profile workflow
  - `compliance` → Email outreach with compliance template

## Expected Outputs

| Output | Format | Destination |
|--------|--------|-------------|
| Prospect profile | JSON | Supabase `leads` table |
| Contact details | JSON | Supabase `leads` table |
| Approach recommendation | String | Supabase `leads` table |
| Research sources | URL list | Supabase `leads` table |

## Edge Cases & Error Handling

| Scenario | Action |
|----------|--------|
| LinkedIn profile is private | Use alternative sources (website, news, job listings) |
| No AI usage signals found | Score as low confidence, still add to pipeline (many companies use AI internally without public signals) |
| Company is too small for AI | Log but deprioritise -- focus on companies where AI is embedded in operations |
| Company is too large (enterprise) | Focus on specific divisions/products, identify the right business unit |
| Multiple decision-makers found | Rank by relevance, target CTO first |
| Contact email not found on LinkedIn | Try company email pattern ([first]@[company].com), check website |
| LinkedIn blocks scraping | Rotate approach, use cached data, reduce frequency |

## LinkedIn Scraping Approach

**Important:** LinkedIn has strict anti-scraping measures. Options to consider:

1. **LinkedIn API (official)** -- Limited access, requires partnership approval for most endpoints
2. **Browser automation (Playwright)** -- Navigate LinkedIn as a logged-in user, extract data from rendered pages. Risk of account restrictions if overused
3. **Third-party tools** -- Phantombuster, Apify LinkedIn scrapers, etc. Paid services that handle anti-scraping measures
4. **Manual + AI assist** -- Founder browses LinkedIn manually, feeds key data points for profile compilation

**Recommended approach:** Start with browser automation (Playwright) at low volume (10-15 profiles/day), supplement with web search. Escalate to third-party tools if LinkedIn blocks access.

## Continuous Improvement

This workflow follows the self-improvement loop defined in `CLAUDE.md`. When something breaks:
1. Read the full error trace
2. Fix the tool and verify it works
3. Update this workflow with what you learned
4. If it uses paid API credits, ask before retrying

**What to document here as you learn:**
- Scraping sources that change structure or block access (and workarounds found)
- AI usage signals that are reliable indicators vs. misleading false positives
- LinkedIn rate limits and anti-bot detection thresholds
- ICP score calibration -- which scoring criteria actually predict conversion

Never overwrite this workflow without asking. Refine it as you go.

---

**Learnings log:**
*(Add entries here as you encounter issues and solve them)*

## Current Tools

| Tool | Filename | Purpose | Status |
|------|----------|---------|--------|
| -- | -- | No tools built yet | Pending |

## Notes

- Prospect research feeds ALL other workflows -- this is the intelligence foundation
- Always keep profiles updated -- re-research if data is >30 days old
- The ICP match score should be calibrated over time based on which leads actually convert
- Not every company will have obvious AI signals -- many use AI internally without advertising it
- Job listings are the strongest signal after public AI features -- a company hiring "prompt engineers" is definitely using LLMs
- This workflow also supports `LinkedIn Marketing/engagement_workflow.md` by providing the context needed for personalised comments
