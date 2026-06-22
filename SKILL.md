---
name: facebook-post-generator
description: Generates on-brand Facebook captions and, when the page's post-type calls for one, a finished Canva graphic, for a page manager running multiple Facebook pages across different industries. Use this whenever the user asks to draft, write, or create a Facebook post or caption for one of their pages, asks to "onboard" or "set up" a new Facebook page for posting, or mentions generating content for a Facebook page by name. Also use when the user supplies a photo and a topic and wants a ready-to-post caption + hashtags, or wants a recurring graphic (e.g. a review-milestone or project-showcase graphic) built from a page's brand template.
argument-hint: "[page-name] [topic, or 'onboard' + website/FB links]"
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

## Onboarding a New Page

Run this once per page, before ever generating a post for it. Needs: the page's Facebook URL, its website URL, and optionally a written instructions doc or sample posts the user already has.

1. **Fetch the website.** Use WebFetch on the website URL (and its About/Gallery/Reviews pages if linked) to extract:
   - Brand colors and fonts (check CSS, logo, hero sections)
   - Logo image URL
   - Work-sample / gallery images
   - Testimonials or review text
   - Voice cues from existing copy (About page, taglines)

   If the site is JS-heavy or the fetch returns nothing usable, say so explicitly and ask the user to paste or upload brand assets and photos manually. Do not guess colors or fonts from a blank result.

2. **Fetch the Facebook page** best-effort. FB pages are frequently login-walled — treat anything you get as a bonus signal for voice/post-history, not a requirement. Don't block onboarding on this step failing.

3. **Draft `pages/<slug>/config.md`** following `references/config-schema.md`, filled with what was actually found in steps 1-2 plus anything the user supplied. Show the draft to the user for review/edit before treating it as final — do not silently save unreviewed guesses about voice or CTA.

4. **Build Canva brand template(s)** for each post-type identified in the config that needs a graphic. Use the Canva MCP tools: search existing brand templates first (`search-brand-templates`); only create a new draft (`create-brand-template-draft`) if nothing fits. Use the brand colors/fonts/logo extracted in step 1. Record the resulting template ID(s) back into `config.md`.

5. **Cache usable website images** into `pages/<slug>/assets/` (download the gallery/work-sample/logo images found in step 1) so generate-post can reuse them later without re-fetching the site every time.

## Generating a Post

Needs: which page, a topic, and optionally a photo. The page must already be onboarded (has a `pages/<slug>/config.md`) — if not, run onboarding first.

1. **Load `pages/<slug>/config.md`** for voice, cadence, CTA, hashtag bank, and post-type list.

2. **Determine the post-type.** Use what the user stated explicitly, or infer from the topic against the page's post-type list (e.g. "kitchen reno done" → `project-showcase`). If nothing matches well, ask which post-type this is rather than forcing a guess.

3. **Resolve the image:**
   - Use a supplied photo if the user gave one.
   - Otherwise check `pages/<slug>/assets/` (cached from onboarding) for a matching image.
   - Otherwise ask the user for one. Never substitute a generic or mismatched image to avoid asking.

4. **Draft the caption** matching the page's voice and structure rules from `config.md` (length, CTA, tone). Hashtags are drafted separately — pick 10-12 from the page's hashtag bank — and are never embedded in the caption body unless the page's voice section says otherwise.

5. **Build the graphic, if this post-type needs one.** Use the Canva MCP tools to fill the page's template for this post-type (logo, caption text or headline, photo) and export the result. If `config.md` shows no template ID for this post-type yet, tell the user and offer to create one now (repeat onboarding step 4 for just this post-type) rather than skipping the graphic silently.

6. **Validate before output.** Call `validate_caption()` and `validate_hashtags()` from `scripts/validate_caption.py` against the drafted caption and hashtag list — `validate_caption` checks hashtags aren't in the caption body and that the required CTA is present (if `config.md` requires one); `validate_hashtags` checks the hashtag count is 10-12. Fix the caption if either returns `passed=False` rather than presenting a known-bad draft.

7. **Output:**
   - Caption text
   - 10-12 hashtags, labeled for the first comment
   - The image file (if one was built or selected)
   - Any amplification reminders from `config.md`'s Amplification Steps (e.g. "share to owner's personal profile")

8. **Do not publish.** Hand the output to the user — they post it manually.
