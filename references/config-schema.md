# Page Config Schema

Each page's `pages/<slug>/config.md` follows this structure. Every field should hold real, page-specific values gathered during onboarding — never leave a field as a placeholder.

## Frontmatter

```yaml
---
page_name: Full business name as it appears on Facebook
slug: url-safe-slug, matches the pages/<slug>/ folder name
website: https://example.com
facebook_url: https://www.facebook.com/example
location: City, Province/State
---
```

## Body sections

### Voice
2-4 sentences describing how this page's owner/brand talks. Note whether posts are first-person from a named owner, plural "we," formal, casual, etc. Pull this from the website's About page and any existing posts — never invent a generic "friendly and professional" voice; capture what's actually distinctive about this business.

### Posting Cadence
- Frequency (e.g. "1 post every 2 days," "2-3 posts/day")
- Optimal posting windows, if known (time of day, timezone)

### Call to Action
The exact CTA this page uses — phone number, booking link, "DM us," etc. Include the literal text/number to use, not a description of one.

### Hashtag Bank
A list of 10-20 hashtags this page draws from (location-specific and service-specific). Generate-post workflow picks 10-12 per post from this bank. Hashtags go in the first comment, never in the caption body, unless this page's voice section says otherwise.

### Post Types
A list of this page's recurring post formats. For each:
- **Name** (e.g. `project-showcase`, `review-highlight`, `tip`)
- **Description** — what triggers this type, what it contains
- **Needs graphic** — yes/no
- **Canva template ID** — if it needs a graphic; `none` if not yet created

### Visual Standards
Rules for what imagery is acceptable (e.g. "authentic job-site photos only, no stock images") and brand colors/fonts extracted from the website.

### Amplification Steps
Any post-publish steps this page's instructions call for (e.g. "share to owner's personal profile, like and comment from personal account"). Empty list if none.
