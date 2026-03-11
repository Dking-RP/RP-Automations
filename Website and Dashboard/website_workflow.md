# Website Management Workflow

> Department: Website and Dashboard | Status: Draft | Last Updated: 2026-03-09

## Objective

Manage updates, content changes, and maintenance for the Regent Protocol website. The site is a Next.js application with TypeScript, Tailwind CSS, and Firebase hosting.

## Website Location

```
Path: C:\Users\denai\Documents\Agentic workflows\Anti-gravity\regent-protocol-site
Framework: Next.js (TypeScript)
Styling: Tailwind CSS
Hosting: Firebase
Last Updated: March 7-8, 2026
```

## Site Structure

```
regent-protocol-site/
├── app/
│   ├── layout.tsx          -- Root layout
│   ├── page.tsx            -- Homepage
│   ├── about/              -- About page
│   ├── services/           -- Services page
│   ├── contact/            -- Contact page
│   ├── privacy/            -- Privacy policy
│   ├── terms/              -- Terms of service
│   ├── sitemap/            -- Sitemap
│   └── api/                -- API routes
├── components/
│   ├── Hero.tsx            -- Hero section
│   ├── Navigation.tsx      -- Nav bar
│   ├── Features.tsx        -- Features section
│   ├── Process.tsx         -- Process section
│   ├── ServicesContent.tsx  -- Services content
│   ├── AboutContent.tsx    -- About content
│   ├── ContactContent.tsx  -- Contact content
│   ├── Footer.tsx          -- Footer
│   ├── SpaceParticles.tsx  -- Background animation
│   ├── LeadForm.tsx        -- Lead capture form
│   └── [14 other components]
├── lib/                    -- Utility libraries
├── public/                 -- Static assets
├── .env / .env.local       -- Environment variables
├── firebase.json           -- Firebase config
├── next.config.js          -- Next.js config
└── tailwind.config.ts      -- Tailwind config
```

## Key Website Tasks

### Contact Form → Lead Gen Pipeline
- The website contact form (`LeadForm.tsx`) should feed directly into the Lead Gen pipeline
- Form submissions should be sent to Supabase via an API route
- This connects to `Lead Gen/lead_processing_workflow.md`

### Client Intake Questionnaire
- Currently basic -- needs significant improvement
- Should collect: AI systems, data access, security measures, compliance needs, budget/timeline
- Lives as a page on the website or as a hosted form
- Completed forms feed into Supabase

### Content Updates
- Services page must accurately reflect current offerings (see Services document)
- Pricing should be updated as rates evolve
- Testimonials and case studies added as they're collected
- Blog/content section for repurposing LinkedIn posts (future)

### SEO & Performance
- Maintain meta tags, Open Graph data, and structured data
- Keep the sitemap updated
- Monitor Core Web Vitals

## Workflow Steps

### For Content Updates
1. Identify what needs updating (copy, pricing, new section)
2. Read the relevant component file
3. Make the edit
4. Test locally (`npm run dev`)
5. Build (`npm run build`) to verify no errors
6. Deploy to Firebase

### For Form Integration
1. Ensure the contact form sends data to a Next.js API route
2. API route validates input and inserts into Supabase `leads` table
3. Confirmation email sent to the prospect
4. Lead appears in Supabase for processing

## Edge Cases & Error Handling

| Scenario | Action |
|----------|--------|
| Form submission fails | Show user-friendly error, retry logic, log the failure |
| Firebase deploy fails | Check build logs, fix errors, redeploy |
| Outdated content detected | Flag for update, check against Services document |

## Continuous Improvement

This workflow follows the self-improvement loop defined in `CLAUDE.md`. When something breaks:
1. Read the full error trace
2. Fix the tool and verify it works
3. Update this workflow with what you learned
4. If it uses paid API credits, ask before retrying

**What to document here as you learn:**
- Firebase deploy issues and fixes
- Form submission edge cases (validation failures, Supabase insert errors)
- SEO or performance changes that impact traffic

Never overwrite this workflow without asking. Refine it as you go.

---

**Learnings log:**
*(Add entries here as you encounter issues and solve them)*

## Current Tools

| Tool | Filename | Purpose | Status |
|------|----------|---------|--------|
| -- | -- | No tools built yet | Pending |

## Notes

- The website was previously based on a Framer template (fusionai-site) and adapted for Regent Protocol
- Other template references exist at `C:\Users\denai\Documents\Website code\Framer Templates\`
- Firebase hosting is already configured (`.firebaserc` and `firebase.json` exist)
- Priority: get the contact form feeding into Supabase as that's the inbound lead capture mechanism
