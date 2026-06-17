# Facebook Post Generator Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a Claude Code skill, `facebook-post-generator`, that produces on-brand Facebook captions plus (when the page needs one) a Canva-built graphic, for a page manager running 8 new Facebook pages across varied industries.

**Architecture:** Single skill at repo root (`SKILL.md`) with per-page data under `pages/<slug>/` (config, cached website assets, examples). Two workflows documented in SKILL.md: onboarding (run once per page, scrapes the page's website for brand kit + images) and generate-post (daily use, drafts caption + optionally fills a Canva template). See `docs/superpowers/specs/2026-06-17-facebook-post-generator-design.md` for full rationale.

**Tech Stack:** Markdown skill instructions, Python for the one deterministic helper script (caption validation), Canva MCP tools for graphics, WebFetch for website scraping.

---

### Task 1: Scaffold the skill file and overview section

**Files:**
- Create: `SKILL.md`

- [ ] **Step 1: Write SKILL.md frontmatter and overview**

```markdown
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
```

- [ ] **Step 2: Verify the file was written correctly**

Run: `head -c 1 SKILL.md` followed by checking the file starts with `---` (YAML frontmatter delimiter).

Open the file and confirm:
- Frontmatter has `name:` and `description:` fields, no other fields.
- Body has a "Page Directory" section listing the three subfolders.

- [ ] **Step 3: Commit**

```bash
git add SKILL.md
git commit -m "Add facebook-post-generator skill skeleton"
```

(Skip this step if the repo has no `.git` directory — confirm with the user before running `git init`.)

---

### Task 2: Document the page config schema

**Files:**
- Create: `references/config-schema.md`

- [ ] **Step 1: Write the schema reference**

```markdown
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
```

- [ ] **Step 2: Verify the file**

Confirm `references/config-schema.md` exists and documents all 7 body sections (Voice, Posting Cadence, Call to Action, Hashtag Bank, Post Types, Visual Standards, Amplification Steps) plus the frontmatter block.

- [ ] **Step 3: Commit**

```bash
git add references/config-schema.md
git commit -m "Document page config schema"
```

---

### Task 3: Write the onboarding workflow into SKILL.md

**Files:**
- Modify: `SKILL.md` (append after the "Page Directory" section)

- [ ] **Step 1: Append the onboarding workflow section**

```markdown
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
```

- [ ] **Step 2: Verify the section**

Confirm the onboarding section has all 5 numbered steps and explicitly states the JS-heavy/blocked-site fallback (ask user, don't guess) and the FB-page-is-optional note.

- [ ] **Step 3: Commit**

```bash
git add SKILL.md
git commit -m "Add onboarding workflow to facebook-post-generator skill"
```

---

### Task 4: Write the generate-post workflow into SKILL.md

**Files:**
- Modify: `SKILL.md` (append after the "Onboarding a New Page" section)

- [ ] **Step 1: Append the generate-post workflow section**

```markdown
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

6. **Output:**
   - Caption text
   - 10-12 hashtags, labeled for the first comment
   - The image file (if one was built or selected)
   - Any amplification reminders from `config.md`'s Amplification Steps (e.g. "share to owner's personal profile")

7. **Do not publish.** Hand the output to the user — they post it manually.
```

- [ ] **Step 2: Verify the section**

Confirm all 7 numbered steps are present and that step 4 and step 6 both explicitly state hashtags are separate from the caption body.

- [ ] **Step 3: Commit**

```bash
git add SKILL.md
git commit -m "Add generate-post workflow to facebook-post-generator skill"
```

---

### Task 5: Build the caption validation script (TDD)

**Files:**
- Create: `scripts/validate_caption.py`
- Test: `tests/test_validate_caption.py`

This is the one part of the skill that's a deterministic check, so it gets real automated tests rather than human eval — used as a final pass during generate-post to catch two concrete mistakes: hashtags leaking into the caption body, and a missing CTA when the page's config requires one.

- [ ] **Step 1: Write the failing tests**

```python
# tests/test_validate_caption.py
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

from validate_caption import validate_caption


def test_passes_clean_caption_with_cta():
    caption = "Just wrapped a kitchen reno in Calgary. Call us at (587) 225-3419 for a free quote."
    result = validate_caption(caption, required_cta="(587) 225-3419")
    assert result.passed is True
    assert result.errors == []


def test_fails_when_hashtags_in_caption_body():
    caption = "Big day for the team! #yyc #construction #calgaryhomes"
    result = validate_caption(caption, required_cta=None)
    assert result.passed is False
    assert "hashtags in caption body" in result.errors[0]


def test_fails_when_required_cta_missing():
    caption = "Big day for the team, thanks for the support!"
    result = validate_caption(caption, required_cta="(587) 225-3419")
    assert result.passed is False
    assert "missing required CTA" in result.errors[0]


def test_hashtag_list_length_between_10_and_12():
    from validate_caption import validate_hashtags

    result = validate_hashtags(["#a", "#b", "#c", "#d", "#e", "#f", "#g", "#h", "#i", "#j"])
    assert result.passed is True

    result = validate_hashtags(["#a", "#b", "#c"])
    assert result.passed is False
    assert "expected 10-12 hashtags" in result.errors[0]
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `python -m pytest tests/test_validate_caption.py -v`
Expected: FAIL with `ModuleNotFoundError: No module named 'validate_caption'` (the module doesn't exist yet).

- [ ] **Step 3: Write the minimal implementation**

```python
# scripts/validate_caption.py
import re
from dataclasses import dataclass, field


@dataclass
class ValidationResult:
    passed: bool
    errors: list = field(default_factory=list)


def validate_caption(caption: str, required_cta: str | None) -> ValidationResult:
    errors = []

    if re.search(r"#\w+", caption):
        errors.append("hashtags in caption body: move them to the first comment")

    if required_cta and required_cta not in caption:
        errors.append(f"missing required CTA: expected '{required_cta}' in caption")

    return ValidationResult(passed=len(errors) == 0, errors=errors)


def validate_hashtags(hashtags: list[str]) -> ValidationResult:
    errors = []

    if not (10 <= len(hashtags) <= 12):
        errors.append(f"expected 10-12 hashtags, got {len(hashtags)}")

    return ValidationResult(passed=len(errors) == 0, errors=errors)
```

- [ ] **Step 4: Run the tests to verify they pass**

Run: `python -m pytest tests/test_validate_caption.py -v`
Expected: 4 passed

- [ ] **Step 5: Commit**

```bash
git add scripts/validate_caption.py tests/test_validate_caption.py
git commit -m "Add caption validation script with tests"
```

---

### Task 6: Reference the validation script from the generate-post workflow

**Files:**
- Modify: `SKILL.md` (step 6 of the "Generating a Post" section)

- [ ] **Step 1: Update step 6 of the Generating a Post section**

Replace:

```markdown
6. **Output:**
```

With:

```markdown
6. **Validate before output.** Run `python scripts/validate_caption.py` logic against the drafted caption and hashtag list (hashtags not in the caption body, CTA present if `config.md` requires one, hashtag count 10-12). Fix the caption if anything fails rather than presenting a known-bad draft.

7. **Output:**
```

(Renumber the remaining steps — old step 6 "Output" becomes step 7, old step 7 "Do not publish" becomes step 8.)

- [ ] **Step 2: Verify the renumbering**

Read through the full "Generating a Post" section and confirm steps are numbered 1-8 with no gaps or duplicates, and the validation step references `scripts/validate_caption.py` by name.

- [ ] **Step 3: Commit**

```bash
git add SKILL.md
git commit -m "Wire caption validation into generate-post workflow"
```

---

### Task 7: Onboard HKS Construction as the first real page

**Files:**
- Create: `pages/hks-construction/config.md`

This dogfoods the onboarding workflow written in Task 3, using the real instructions doc and sample image already gathered during brainstorming (HKS's artifact at the public Claude link, hksconstruction.ca, and the "50+ Google Reviews" sample graphic).

- [ ] **Step 1: Fetch hksconstruction.ca for brand details**

Run a WebFetch on `https://hksconstruction.ca` asking for: brand colors, fonts, logo, gallery/work-sample images, and any testimonials. Note the results (or note explicitly if the fetch comes back thin/unusable).

- [ ] **Step 2: Write the config using what's already known plus the fetch results**

```markdown
---
page_name: HKS Construction Ltd
slug: hks-construction
website: https://hksconstruction.ca
facebook_url: https://www.facebook.com/hks.construction.ltd/
location: Calgary, AB
---

### Voice
First-person from the owner, Klodian. Conversational and personal rather than corporate — emphasizes direct owner involvement, insurance-claims expertise, and transparency about the service process.

### Posting Cadence
1 post every 2 days. Optimal windows: 7:00-8:30 AM or 6:00-8:00 PM MST. Volume is intentionally low — the goal is proving the page is real and active, not maximizing reach.

### Call to Action
Phone: (587) 225-3419 — include directly in the caption on every post.

### Hashtag Bank
#yycconstruction #calgaryconstruction #calgaryhomes #calgaryrenovations #yychomes #albertaconstruction #calgarybuilder #yycrenovations #calgaryconstructionco #yycbusiness #calgarycontractor #albertahomes

### Post Types
- **project-showcase** — finished or in-progress job site photography. Needs graphic: no (photo + caption is enough; authentic job-site photo carries the post).
- **review-highlight** — milestone review counts or standout review quotes. Needs graphic: yes. Canva template ID: none (create during next onboarding pass — see Task in plan for Canva template creation).

### Visual Standards
Authentic job-site photography only — no stock images, logo-only graphics, or interior-only shots. Consistent orange accent color (#E87722) across graphics. Imagery should work cropped to both 1:1 square and 4:5 mobile formats.

### Amplification Steps
- Share the post to the owner's (Klodian's) personal Facebook profile immediately after publishing.
- Like and comment on the post from the personal account for authenticity signals.
- Monitor for comments and reply promptly to inquiries.
```

- [ ] **Step 3: Verify the config**

Confirm `pages/hks-construction/config.md` has all 7 body sections from `references/config-schema.md`, the CTA phone number matches the instructions doc exactly, and the review-highlight post-type is marked `needs graphic: yes` with template ID `none` (since no Canva template has been built yet — that's a follow-up, not part of this plan).

- [ ] **Step 4: Commit**

```bash
git add pages/hks-construction/config.md
git commit -m "Onboard HKS Construction page config"
```

---

### Task 8: Write skill-creator eval prompts and hand off to the test/eval loop

**Files:**
- Create: `evals/evals.json`

- [ ] **Step 1: Write two realistic test prompts**

```json
{
  "skill_name": "facebook-post-generator",
  "evals": [
    {
      "id": 1,
      "prompt": "Generate a Facebook post for HKS Construction. Topic: just finished a kitchen renovation in Calgary, client was thrilled with the new layout. No photo on hand right now.",
      "expected_output": "A caption in Klodian's first-person voice, includes the phone number (587) 225-3419, no hashtags embedded in the caption body, 10-12 hashtags offered separately for the first comment, asks the user for a photo since none was supplied and none cached yet, identifies this as a project-showcase post (no graphic needed).",
      "files": []
    },
    {
      "id": 2,
      "prompt": "We just hit 75 Google reviews for HKS Construction, want to celebrate it like the 50+ reviews graphic we did before.",
      "expected_output": "Identifies this as a review-highlight post, notices config.md has no Canva template ID yet for review-highlight, tells the user and offers to create one rather than silently skipping the graphic.",
      "files": []
    }
  ]
}
```

- [ ] **Step 2: Verify the eval file**

Confirm `evals/evals.json` is valid JSON (`python -m json.tool evals/evals.json`) and both prompts reference real config details from `pages/hks-construction/config.md` (phone number, review-highlight's missing template ID) rather than generic placeholders.

- [ ] **Step 3: Commit**

```bash
git add evals/evals.json
git commit -m "Add initial eval prompts for facebook-post-generator"
```

- [ ] **Step 4: Hand off to skill-creator's test-and-evaluate loop**

This plan stops here. Once Tasks 1-8 are committed, invoke the `skill-creator` skill's "Running and evaluating test cases" process (spawn with-skill and baseline subagents per eval, grade, aggregate into a benchmark, launch `eval-viewer/generate_review.py`) against `evals/evals.json`. That process is already fully specified in skill-creator — do not reimplement it here. Report back to the user with the eval viewer link when it's ready for their review.
