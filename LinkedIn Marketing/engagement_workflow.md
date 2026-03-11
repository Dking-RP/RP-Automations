# LinkedIn Engagement Workflow

> Department: LinkedIn Marketing | Status: Draft | Last Updated: 2026-03-09

## Objective

Generate personalised, value-adding comments for target prospects on LinkedIn. The founder reviews and posts comments manually. Comments are informed by deep research on each lead -- their company, AI usage, recent activity, and industry context. This supports the 20/20/20 daily engagement strategy.

## The 20/20/20 Rule

Each day, the founder engages with:
- **20 prospects' posts** -- thoughtful comments on target leads' content
- **20 peers' posts** -- engage with other AI/security professionals' content
- **20 minutes of DM conversations** -- respond to and initiate direct messages

This workflow automates the **research and comment drafting** for the first two categories. The founder handles DMs manually.

## Required Inputs

| Input | Source | Description |
|-------|--------|-------------|
| Lead list | Supabase `leads` table | Target prospects to engage with |
| Lead profiles | LinkedIn scraping | Recent posts, activity, company info |
| Company research | Prospect research workflow | AI usage, tech stack, industry |
| Lead's recent posts | LinkedIn scraping | Last 5-10 posts from each target lead |

## Workflow Steps

### Step 1: Daily Lead Selection
- Pull active leads from Supabase (status: `prospecting` or `engaged`)
- Prioritise leads who:
  - Have posted recently (within last 48 hours)
  - Are in the target ICP (shipping AI in production, regulated sectors)
  - Haven't been engaged with in the last 7 days
- Select 20 prospect accounts and 20 peer accounts for today

### Step 2: Profile Research (Per Lead)
For each selected lead, gather context by:
- Scraping their LinkedIn profile (role, headline, recent activity)
- Reviewing their company's AI usage (from Supabase `osint_profiles` or prospect research)
- Checking their recent posts for topics, tone, and engagement patterns
- Searching the web for recent news about their company

### Step 3: Comment Generation
For each lead's recent post, draft a comment that:
- **Adds value** -- shares an insight, asks a smart question, or offers a relevant perspective
- **Shows expertise** -- subtly demonstrates AI security knowledge without being salesy
- **Is authentic** -- matches the founder's natural voice and style
- **Is concise** -- 2-4 sentences maximum
- **Avoids selling** -- never pitch in comments, just build familiarity and trust
- **Reinforces MIAT associations** -- comments should make the founder feel Trusted, Honest, and Technical (see `content_creation_workflow.md` for the MIAT foundation)

**Aligning with the 4 content categories:** Comments should mirror the same positioning as posts. When commenting on a prospect's post, lean into the category that fits:
- **Authority:** Share a specific insight or quick framework relevant to their topic
- **Thought Leadership:** Respectfully offer a different angle or challenge an assumption
- **Trust:** Be genuine, share a personal experience or admit what you don't know
- **Results:** Reference a relevant outcome or pattern you've seen (anonymised)

**Comment types by post topic:**
| Post Topic | Comment Approach |
|------------|-----------------|
| AI product launch | Congratulate + ask a thoughtful question about their approach |
| AI challenges/failures | Empathise + share a relevant insight from your experience |
| Industry trends | Add a perspective they might not have considered |
| Hiring AI roles | Acknowledge the challenge + comment on the skill set needed |
| Security/compliance | Share relevant data or a personal experience |
| General tech | Find the AI security angle, or just engage genuinely |

### Step 4: Queue for Review
- Present all drafted comments to the founder with context:
  - Lead name and company
  - Link to their post
  - Drafted comment
  - Why this lead is worth engaging with
- Founder reviews, edits, approves, or skips each comment
- Founder posts manually on LinkedIn

### Step 5: Engagement Logging
- Log each engagement in Supabase:
  - Lead ID, post topic, comment posted (yes/no), date
  - Track engagement frequency per lead
  - Note any replies or DM conversations that result
- Update lead status if engagement leads to a conversation

## Expected Outputs

| Output | Format | Destination |
|--------|--------|-------------|
| Drafted comments | Text with context | Presented to founder |
| Engagement log | Structured data | Supabase `engagement_log` table |
| Lead activity updates | Status changes | Supabase `leads` table |

## Edge Cases & Error Handling

| Scenario | Action |
|----------|--------|
| Lead hasn't posted in 30+ days | Skip for now, re-check next week |
| Lead's post is in a language other than English | Skip or translate if possible |
| Lead has blocked or restricted their profile | Remove from engagement list, note in Supabase |
| Founder rejects most drafted comments | Review comment style, adjust tone/approach |
| LinkedIn rate-limits scraping | Reduce scraping frequency, use cached data |
| Lead replies to a comment | Notify founder immediately for manual follow-up |

## Comment Quality Standards

- **Never** pitch or sell in comments -- this is relationship building
- **Never** copy-paste the same comment on multiple posts
- **Always** reference something specific from their post (prove you read it)
- **Never** use generic phrases like "Great post!" or "Totally agree!"
- **Always** add value -- if you can't add value, don't comment
- **Match** the founder's voice -- direct, knowledgeable, approachable

## Continuous Improvement

This workflow follows the self-improvement loop defined in `CLAUDE.md`. When something breaks:
1. Read the full error trace
2. Fix the tool and verify it works
3. Update this workflow with what you learned
4. If it uses paid API credits, ask before retrying

**What to document here as you learn:**
- Comment styles that actually get replies vs. ones that get ignored
- LinkedIn scraping anti-detection patterns and rate limits
- Best engagement timing (time of day, day of week)
- Tone adjustments based on founder feedback on generated comments

Never overwrite this workflow without asking. Refine it as you go.

---

**Learnings log:**
*(Add entries here as you encounter issues and solve them)*

## Current Tools

| Tool | Filename | Purpose | Status |
|------|----------|---------|--------|
| -- | -- | No tools built yet | Pending |

## Notes

- The founder will manually post comments until confident in the AI-generated quality
- A LinkedIn scraping tool is needed to pull lead profiles and recent posts -- this is a dependency
- Comment quality > comment quantity -- 10 great comments beat 20 generic ones
- Track which comment styles lead to replies and DM conversations -- optimise over time
- This workflow pairs with `prospect_research_workflow.md` for lead intelligence
