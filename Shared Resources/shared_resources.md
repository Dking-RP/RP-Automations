# Shared Resources

> Department: Shared Resources | Status: Draft | Last Updated: 2026-03-09

## Objective

Document and manage all global tools, API configurations, database connections, and shared utilities used across multiple departments. This is the central reference for infrastructure that doesn't belong to any single department.

## Core Infrastructure

### 1. Supabase (Central Database & Storage)

**Purpose:** Single source of truth for all data -- leads, clients, scan results, reports, content, engagement tracking.

**Status:** Not yet created. Database schema needs to be set up.

**Configuration:**
```
SUPABASE_URL=<project-url>
SUPABASE_ANON_KEY=<anon-key>
SUPABASE_SERVICE_ROLE_KEY=<service-role-key>
```

**Python client:** `supabase-py`
```bash
pip install supabase
```

**Tables (defined across department workflows):**

| Table | Department | Purpose |
|-------|-----------|---------|
| `leads` | Lead Gen | Prospect pipeline and CRM |
| `probe_findings` | Security Ops | Raw vulnerability findings from probes |
| `osint_profiles` | Security Ops | OSINT intelligence on target companies |
| `audits` | Security Ops | Completed audit records |
| `monitoring_clients` | Website & Dashboard | Retainer client configurations |
| `system_status` | Website & Dashboard | Current G/A/R status per client system |
| `scan_history` | Website & Dashboard | Historical scan results |
| `scan_results` | Website & Dashboard | Detailed scan finding records |
| `reports` | Website & Dashboard | Report metadata and download links |
| `alerts` | Website & Dashboard | Active vulnerability alerts |
| `outreach_log` | Email Outreach | Email send/tracking records |
| `follow_ups` | Email Outreach | Scheduled follow-up emails |
| `content_queue` | LinkedIn Marketing | Drafted posts awaiting publish |
| `content_metrics` | LinkedIn Marketing | Post performance data |
| `engagement_log` | LinkedIn Marketing | Comment/engagement tracking |

**Key setup requirements:**
- Row Level Security (RLS) policies for client-facing tables
- Supabase Storage buckets for reports and screenshots
- Signed URL generation for secure report downloads

### 2. Microsoft Outlook API (Email)

**Purpose:** Send outreach emails, follow-ups, intake questionnaires, alerts, and report deliveries.

**API:** Microsoft Graph API v1.0

**Configuration:**
```
OUTLOOK_CLIENT_ID=<azure-ad-app-client-id>
OUTLOOK_CLIENT_SECRET=<azure-ad-app-client-secret>
OUTLOOK_TENANT_ID=<azure-ad-tenant-id>
OUTLOOK_REDIRECT_URI=http://localhost:3000/auth/callback
```

**Setup required:**
1. Register an app in Azure Active Directory
2. Grant permissions: `Mail.Send`, `Mail.ReadWrite`
3. Configure OAuth 2.0 authentication flow
4. Store tokens securely (refresh token rotation)

**Python client:** `msal` + `requests` or `O365`
```bash
pip install msal requests
```

### 3. LinkedIn (Scraping & Research)

**Purpose:** Scrape prospect profiles, company pages, job listings for lead research and engagement.

**Approach options (in order of preference):**

1. **Playwright browser automation** -- Navigate LinkedIn as logged-in user
   - Low volume: 10-15 profiles/day to avoid detection
   - Requires founder's LinkedIn session cookie
   - Risk: account restrictions if overused

2. **Third-party scraping services** -- Phantombuster, Apify
   - Higher volume, handles anti-scraping measures
   - Monthly cost involved
   - More reliable for bulk research

3. **LinkedIn API (official)** -- Very limited access
   - Basic profile data only
   - Requires LinkedIn developer approval
   - Not suitable for deep research

**Configuration (for Playwright approach):**
```
LINKEDIN_SESSION_COOKIE=<li_at-cookie-value>
```

**Configuration (for third-party):**
```
PHANTOMBUSTER_API_KEY=<api-key>
```

### 4. Web Scraping (General)

**Purpose:** Scrape company websites, job boards, engineering blogs, news articles for OSINT and prospect research.

**Tools:**
- **Playwright** -- For JavaScript-heavy sites that need rendering
- **httpx + BeautifulSoup** -- For simpler HTML scraping
- **Web search API** -- For structured web searches

**Python packages:**
```bash
pip install playwright httpx beautifulsoup4
playwright install chromium
```

## Shared Utility Scripts

These are Python modules used by tools across multiple departments.

| Utility | Purpose | Used By |
|---------|---------|---------|
| `supabase_client.py` | Initialise and manage Supabase connection | All departments |
| `outlook_client.py` | Send emails via Microsoft Graph API | Email Outreach, Lead Gen, Dashboard |
| `browser_automation.py` | Playwright browser setup and helpers | Security Ops, LinkedIn Marketing |
| `report_generator.py` | PDF report generation utilities | Security Ops, Dashboard |
| `config.py` | Load environment variables from `.env` | All departments |

**Status:** `config.py` and `supabase_client.py` are built and tested. Others pending.

## Environment Variables (.env)

All credentials are loaded from the `.env` file in the project root. **Never hardcode credentials. Never commit `.env` to git.**

```env
# Supabase
SUPABASE_URL=
SUPABASE_ANON_KEY=
SUPABASE_SERVICE_ROLE_KEY=

# Microsoft Outlook (Azure AD)
OUTLOOK_CLIENT_ID=
OUTLOOK_CLIENT_SECRET=
OUTLOOK_TENANT_ID=

# LinkedIn
LINKEDIN_SESSION_COOKIE=

# Third-party (if used)
PHANTOMBUSTER_API_KEY=

# General
ENVIRONMENT=development  # development | production
LOG_LEVEL=INFO
```

## Python Dependencies

Core packages needed across the project:

```
supabase>=2.0.0
msal>=1.24.0
requests>=2.31.0
playwright>=1.40.0
httpx>=0.25.0
beautifulsoup4>=4.12.0
python-dotenv>=1.0.0
reportlab>=4.0.0      # PDF generation
Pillow>=10.0.0        # Image processing (screenshots)
```

## Security Practices

1. **Credentials:** Always load from `.env` via `python-dotenv`. Never log, print, or commit credentials.
2. **API keys:** Rotate regularly. Use minimum-privilege scopes.
3. **Data handling:** Client data stays in Supabase. No local caches of sensitive data.
4. **Rate limiting:** Respect API rate limits. Implement backoff strategies.
5. **Logging:** Log actions but never log credentials, tokens, or sensitive client data.

## Continuous Improvement

This workflow follows the self-improvement loop defined in `CLAUDE.md`. When something breaks:
1. Read the full error trace
2. Fix the tool and verify it works
3. Update this workflow with what you learned
4. If it uses paid API credits, ask before retrying

**What to document here as you learn:**
- API version changes that break existing integrations
- Dependency conflicts between packages
- Auth token refresh patterns and expiry behaviour per service
- Rate limit thresholds discovered for each API

Never overwrite this workflow without asking. Refine it as you go.

---

**Learnings log:**
- **2026-03-11:** `supabase-py` fails to install on Python 3.14 due to `storage3` → `pyiceberg` → `pyroaring` C extension build failures. Workaround: built a lightweight REST client using `httpx` directly against the PostgREST API. All CRUD operations work. If Python 3.14 support improves for `supabase-py`, can switch back, but the httpx approach is simpler anyway.

## Current Tools

| Tool | Filename | Purpose | Status |
|------|----------|---------|--------|
| Config loader | `config.py` | Loads environment variables from `.env` | Built |
| Supabase client | `supabase_client.py` | REST client for Supabase (select, insert, update, delete, rpc) | Built |
| `__init__.py` | `__init__.py` | Makes Shared Resources importable as a Python package | Built |

**Note:** `supabase_client.py` uses httpx directly against the PostgREST API rather than the `supabase-py` package, which has dependency chain issues with Python 3.14. This approach is simpler and more reliable.

## Setup Checklist

- [x] Create Supabase project and configure tables (project created, tables pending)
- [ ] Register Azure AD app for Outlook API
- [x] Install Python dependencies (core deps installed)
- [ ] Install Playwright and Chromium
- [x] Populate `.env` with credentials (Supabase keys configured)
- [x] Build `supabase_client.py` shared utility
- [ ] Build `outlook_client.py` shared utility
- [x] Build `config.py` environment loader
- [x] Test all API connections (Supabase: OK)
