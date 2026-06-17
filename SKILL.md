---
name: facebook-post-generator
description: Generates on-brand Facebook captions and, when the page's post-type calls for one, a finished Canva graphic, for a page manager running multiple Facebook pages across different industries. Use this whenever the user asks to draft, write, or create a Facebook post or caption for one of their pages, asks to "onboard" or "set up" a new Facebook page for posting, or mentions generating content for a Facebook page by name. Also use when the user supplies a photo and a topic and wants a ready-to-post caption + hashtags, or wants a recurring graphic (e.g. a review-milestone or project-showcase graphic) built from a page's brand template.
---

# Facebook Post Generator

Helps a Facebook page manager generate ready-to-post content for multiple pages, each with its own brand voice, visual style, and posting rules. Every page gets onboarded once (its config, brand assets, and Canva templates are set up from its website), then posts are generated against that config on demand.

This skill never publishes to Facebook directly — it produces a caption, hashtags for the first comment, and (when needed) an image file. The user posts manually.

## Page Directory

Each page has its own folder under `pages/<slug>/`:

- `config.md` — voice/tone, posting cadence, CTA, hashtag bank, post-type rotation, Canva brand-kit and template IDs. Schema documented in `references/config-schema.md`.
- `assets/` — images cached from the page's website (gallery/work-sample shots, logo, testimonial screenshots).
- `examples/` — sample past posts, present only for pages that already have some posting history.

Two workflows follow: **Onboarding** (first time setting up a page) and **Generate Post** (day-to-day use). Jump to whichever applies.
