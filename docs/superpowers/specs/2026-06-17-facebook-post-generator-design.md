# Facebook Post Generator — Design

Date: 2026-06-17

## Purpose

User manages 8 Facebook pages across varied industries (all new pages; 3-4 have only 1-2 posts so far). Needs to generate 2-3 posts/day per page: on-brand captions plus, for pages that need it, a designed graphic. All 8 businesses have websites with brand assets (colors, fonts, logo), work-sample images, and reviews/testimonials that can be mined during setup.

## Scope

- Produces caption text + (when needed) a finished graphic image + suggested hashtags for the first comment.
- Does **not** auto-publish to Facebook — user posts manually. No Graph API/token integration.
- Image generation for graphics uses Canva via the existing Canva MCP tools (brand templates), not a general text-to-image model.

## Architecture

Single skill: `facebook-post-generator`.

Per-page data lives under `pages/<page-slug>/`:
- `config.md` — voice/tone, posting cadence, CTA, hashtag bank, post-type rotation, Canva brand-kit ID + template IDs per post-type
- `assets/` — images cached from the page's website (gallery/work-sample shots, logo, testimonial screenshots)
- `examples/` — sample past posts, only present for the handful of pages that already have some

Two entry workflows documented in `SKILL.md`:
- **Onboard page** (run once per page)
- **Generate post** (day-to-day use)

Canva integration reuses the MCP tools already available in this environment: `search-brand-templates`, `create-brand-template-draft`, `create-design-from-brand-template`, `perform-editing-operations`, `export-design`.

## Onboarding Workflow

Input: Facebook page link + website link + optional written instructions doc + optional existing sample posts.

1. Fetch the website. Extract brand colors, fonts, logo, gallery/work-sample images, testimonials/review text.
2. Fetch the Facebook page best-effort for any existing post voice cues — treat as a bonus signal, not a requirement, since FB pages are frequently login-walled and unreadable.
3. Draft `config.md` (voice, cadence, CTA, post-type rotation, hashtag bank) and show it to the user for review/edit before saving.
4. Build Canva brand template(s) per recurring post-type (e.g. review-highlight, project-showcase, tip) using the extracted brand kit — search existing brand templates first, create a new draft only if nothing fits.
5. Download and cache usable website images into `assets/`.

If the website is JS-heavy or paywalled and brand colors/images can't be extracted cleanly, the skill says so explicitly and asks the user to paste/upload assets manually rather than guessing.

## Generate-Post Workflow

Input: page name + topic + optional photo.

1. Load the page's `config.md` for voice/rules/cadence.
2. Determine post-type — explicit if the user states it, else inferred from the topic (e.g. "kitchen reno done" → project-showcase).
3. Resolve the image: use a supplied photo if given; else check `assets/` (website-scraped gallery) for a match; else ask the user for one rather than guessing.
4. Draft caption text matching the page's voice and structure rules (length, CTA, tone). Hashtags are generated separately, not embedded in the caption body.
5. If the post-type needs a graphic, fill the page's Canva template (logo/text/photo) via the Canva MCP tools and export the image.
6. Output: caption text, 10-12 hashtags for the first comment (drawn from the page's hashtag bank), the image file, and any amplification reminders the page's instructions call for (e.g. "share to owner's personal profile").
7. No auto-publish — output is handed to the user to post manually.

## Error Handling / Edge Cases

- Website scrape fails or yields nothing usable → flag explicitly, ask user to supply brand assets/photos manually instead of guessing colors/fonts.
- No photo supplied and no match found in `assets/` → ask the user for one rather than picking a generic or mismatched image.
- Page has no Canva template yet for a needed post-type → tell the user, offer to create one on the spot (mini onboarding step) rather than silently skipping the graphic.
- New page's hashtag bank is empty/thin → draft a starter bank during onboarding from the website's niche/location, flagged for the user to review.

## Testing Approach

Content generation here is subjective (voice, design taste), not a deterministic transform, so testing is primarily qualitative:

- Run a few realistic test prompts via subagent (e.g. "onboard hksconstruction.ca + its FB link", "generate post for HKS, kitchen reno done, no photo attached").
- Review caption/image quality in the eval viewer; gather free-text feedback.
- A small number of objective assertions where they're genuinely checkable: hashtags not embedded in caption body, CTA/phone number present when the page's config requires it.
