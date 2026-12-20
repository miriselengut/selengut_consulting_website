# Handoff: Selengut Consulting website: live and maintained
2026-12-20 · for a new AI session · kind: code

_State snapshot for a new AI session. Trust it over assumptions; settled decisions stay settled._

## Objective
Keep https://selengutconsulting.com (Ita Selengut's coaching homepage) running on GitHub Pages with the designer's v3 design, its words edited by the owner in a published Google Doc that updates the site automatically. Any design or code change must be previewed and explicitly approved before it goes live.

## Current state
LIVE since 2026-12-20 18:55 UTC: designer handoff v3 plus the owner's approved changes, built into docs/ on main by build/make_live_v3.py --doc from the owner's published Google Doc. The owner's first Doc edits went live at 22:11 UTC on 2026-12-20 (commit d51c25a by github-actions[bot]); checked on the live site at 1440 and 390 px wide: no sideways scroll, no page errors, workshop count 1 / 7, all 7 drawings present. main is at 2657b10 (handoff notes); branch preview is at afbda66, behind main only by text and notes commits. Nothing uncommitted, nothing waiting for approval. HTTPS: certificate issued 2026-12-20, valid to Mar 20 2027, Enforce HTTPS on, http and www redirect to https://selengutconsulting.com. OPEN PROBLEM: the hourly Doc job runs fine when started by hand (two manual runs, both green) but GitHub had started 0 scheduled runs between 18:55 and 22:21 UTC on 2026-12-20; the job file, default branch (main), public visibility and workflow state (active) were checked and look right. This session can read GitHub's Actions run list (api.github.com returned 200 on 2026-12-20) and push to the repo, but cannot change GitHub settings or Squarespace DNS: the owner does those by hand.

## Decisions (settled, do not reopen)
- **Host on GitHub Pages from the public repo miriselengut/selengut_consulting_website, branch main, folder /docs.**: User: "already connected to github, so use that." GitHub Pages on the free plan needs a public repo; user: "changed to public. go ahead".
- **Domain selengutconsulting.com stays registered at Squarespace; only its website records were changed: four A records to GitHub and www CNAME to miriselengut.github.io. Email (MX/TXT) records are never touched.**: User wanted the site on selengutconsulting.com instead of the Google Site; @selengutconsulting.com email depends on the same domain settings.
- **The live design is the designer handoff v3 (design-v3/reference.html, kept unchanged) with the owner's changes applied by build/make_live_v3.py. It replaced the first live design, Watercolour (bolder), on 2026-12-20.**: User: "follow this for the changes. show preivew first. NEVER go live without EXPLICIT permission"; the owner approved the preview and chose to go live when the Doc was connected.
- **Owner's approved changes on top of v3: footer credit "Created by MiriamHudelDesignGroup" (one word) with 203-808-6390; browser-tab icon is just the two arrows on a see-through background; narrower side margins; "New program" badge only on The Leader Within; "executive directors" before principals in the audience line; the "Coaching gives you the time..." paragraph larger and bolder; the four services in one row; every email button opens Gmail compose (mail.google.com); workshops shown one at a time in a looping scroller with the neighbours small and faded; designer's waves kept, moved up behind the last tile row.**: Owner's requests on 2026-12-20, each previewed and approved ("margins right now look good").
- **Each workshop card has a drawing of the flyer's subject, redrawn as engraved navy line art over the site's pink and blue watercolour washes (mountain and flag, dove, speech bubbles, brain, oak, flame, puzzle).**: User: "don't just copy the pictures from the image, recreate them in the same vibe as the rest of the website."
- **All website words come from the owner's Google Doc, shared with Publish to the web. .github/workflows/update-text-from-doc.yml reads it every hour at minute 23 (and on Run workflow), rebuilds, and pushes docs/index.html and build/site-copy.json only if the text changed. The owner's Doc edits go live without a preview; design and code changes still need a preview and approval.**: User: "create google docs that contains all copy and pushes it live"; chose "Every hour" and "Publish to the web". There is no Google connector in this session, so the Doc began as a Word file (written by build/make_copy_doc.py) that the owner uploaded and saved as a Google Doc.
- **If the Doc cannot be read or a heading, table or field is missing, the run fails and the site keeps its last version.**: So a mistake in the Doc can never break the live page.
- **The Leadership Lens box posts straight to the Mailchimp list.**: User chose "Send straight to Mailchimp (Recommended)".

## Dead ends (do not retry)
- **Choosing tools or services without asking (a Google Sheet plus Netlify was started unasked).**: User: "do not make descions. why starting with google drive and netlify??" Ask before choosing any tool, account, service or setting.
- **Squarespace builder, Netlify and Cloudflare Pages for hosting; a private repo for GitHub Pages.**: Not chosen: Squarespace means rebuilding the design in its builder; Cloudflare means moving all domain settings, email included. A private repo does not work with GitHub Pages on the free plan.
- **PROBLEM SOLVED: "DNS check unsuccessful" (NotServedByPagesError) and no HTTPS certificate for about 14 hours after the Squarespace records were changed.**: The records were right; GitHub's checker kept the old Squarespace answer, and Check again does not reset it. Fix: Settings, Pages, Remove the custom domain and add it back (GitHub's documented step). The certificate was issued about 18:22 UTC on 2026-12-20. Do not remove and re-add again now: it would throw the certificate away.
- **PROBLEM SOLVED: docs/CNAME showed a change on every rebuild.**: GitHub writes it as selengutconsulting.com with no newline at the end; make_live_v3.py now writes it the same way.
- **PROBLEM SOLVED: workshop scroller cards came out half width (a percentage width inside padding) and stopped off-centre on phones (scroll-snap measures transformed boxes).**: Fixed with --card:min(440px,42%), no side padding, position:relative on the track, and the shrink transform on the inner .wc box instead of the article.
- **Workshop icons cut straight out of the owner's flyer image.**: Rejected by the owner as copied; replaced by the redrawn line art. The flyer image is not kept in the repo.
- **Watercolour waves instead of the designer's waves.**: Rejected: "replace the waves to waht it was before"; then "move the waves up closer to the boxes".
- **The earlier Watercolour concepts, the Navy & Mauve concept, the copy in a Claude Doc and the Google Sheet text setup.**: All superseded by the v3 design and the Google Doc; kept in the repo only for reference.

## Artifacts
- **Repository (README.md explains the folders)** at `https://github.com/miriselengut/selengut_consulting_website, branches main (live) and preview (drafts)`: current
- **Live site, generated: never edit by hand** at `docs/ (index.html, CNAME, .nojekyll, favicon.ico, favicon.png, apple-touch-icon.png, share.jpg)`: live, built from the Doc at d51c25a
- **Designer's page and font licenses** at `design-v3/reference.html, design-v3/licenses/`: final, unchanged from the designer
- **Page builder and Doc reader** at `build/make_live_v3.py (options --doc, --out FOLDER), build/site_copy.py`: current
- **Current site text and the Doc's address** at `build/site-copy.json, build/doc-address.txt`: current; site-copy.json is rewritten by each build with --doc
- **Hourly Doc job** at `.github/workflows/update-text-from-doc.yml`: works by hand; schedule not firing yet
- **Workshop drawings and their scripts** at `art-sources/scripts/draw_workshop_icons.py, render_workshop_icons.js, paint_workshop_icons.py; output art-sources/icons/workshops/*.png`: current; 7 drawings
- **Share picture script; first Word version of the Doc** at `build/make_share_image.js; build/make_copy_doc.py`: current
- **Preview of the v3 changes (claude.ai artifact, shared with the organization)** at `https://claude.ai/artifact/83Wdpgo8AhA3BBQXBSTs6V`: approved and live; its text is older than the Doc's
- **First live design and earlier rounds** at `concept-1-watercolor.html with build/make_live.py; concept-2-navy.html; index.html; archive-v4/, archive-v5-soft/, screens/, shared/, live-site/, Selengut-website-text.xlsx, build/content.py`: superseded by design-v3/reference.html (design) and the Google Doc (text); reference only
- **These notes** at `handoff/HANDOFF.json, HANDOFF.md, resume-prompt.txt`: current

## Verbatim essentials (use exactly)
- **Repository**: `https://github.com/miriselengut/selengut_consulting_website`
- **Domain**: `selengutconsulting.com`
- **Published Google Doc (read by the job)**: `https://docs.google.com/document/d/e/2PACX-1vQdk2NL7c4vFh0FvGZEkcKF804NzdRYQeAsfSbsOHDmwVglxtGsUmP5nL4KQ8o-scBHePQlG1dzEYTN/pub`
- **GitHub Pages A records**: `185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153`
- **www CNAME target**: `miriselengut.github.io`
- **Job name in the Actions tab**: `Update website text from the Google Doc`
- **Job schedule**: `23 * * * *`
- **Job's Python package**: `pillow==13.0.0`
- **Scheduled-run check**: `https://api.github.com/repos/miriselengut/selengut_consulting_website/actions/runs?event=schedule`
- **Rebuild from the Doc**: `python3 build/make_live_v3.py --doc`
- **Last site change and last commit on main**: `d51c25a, 2657b10`
- **Error GitHub showed before the domain fix**: `NotServedByPagesError`
- **Mailchimp address the Lens box posts to (field EMAIL)**: `https://selengutconsulting.us2.list-manage.com/subscribe/post?u=9d15c6fecaf2f15ce6f42264e&id=316d90bf0b`
- **Contact email and phone on the site**: `iselengut@selengutconsulting.com, 917-757-6410`
- **Footer credit**: `Created by MiriamHudelDesignGroup`
- **Workshop page used by the workshops button**: `https://sites.google.com/selengutconsulting.com/selengutconsulting/home/professional-development-presentations`
- **Lowercase Hebrew terms in the Leader Within quote**: `menuchas hanefesh, and harchavas hada’as`
- **Commit identity**: `-c user.name="Claude" -c user.email="noreply@anthropic.com"`

## Working preferences (follow these)
- Preview everything first; nothing goes live without the owner's explicit approval ("NEVER go live without EXPLICIT permission"). Drafts go on branch preview plus a claude.ai preview; main changes only after approval. Exception: the owner's own Doc edits go live by the job.
- Do not make decisions for the user: ask before choosing tools, accounts, services or settings.
- Explain everything in plain, non-technical words, with exact click paths for GitHub and Squarespace.
- Never include images of people or of Ita.
- Nothing may look AI-made, in design or wording; never invent testimonials, facts or claims.
- Colours follow the logo: navy and mauve, with soft see-through watercolour; the owner likes the look of https://debbieselengut.com/. From the original brief: no hearts, leaves or florals, no stock images, nothing overly spiritual or busy.
- The repo is public: never commit the designer zip's START-HERE.md, its PDF guide, its private ChatGPT preview link, or the owner's flyer image, and never put personal email addresses in it.
- Never touch the domain's MX or TXT records.
- Hebrew terms stay lowercase ("no capitals, hada'as").
- Commit with the identity above, end messages with the Co-Authored-By and Claude-Session lines, push with git -c push.negotiate=true push.
- When a new workshop is added or a workshop title is renamed in the Doc, its card has no drawing: icons are matched by exact title in build/make_live_v3.py. Draw one in the same style and preview it.

## Open items
- **Next step:** Check the scheduled-run address in Verbatim for runs with event schedule, and report the result to the owner in plain words.
- **Then:**
  - If there are still no scheduled runs, ask the owner before changing the job (for example re-saving the workflow file); meanwhile the owner presses Run workflow after editing the Doc.
  - Ask the owner whether Chrome still says "Your connection to this site is not secure" in an Incognito window and after fully restarting Chrome.
  - Remind the owner to fix the missing space in the Doc's footer line "Coaching · Consulting· Education · Leadership".
  - Ask the owner to send one test sign-up through the Lens box and confirm it reaches Mailchimp.
  - Before the next design draft, bring branch preview up to main.
- **Blocked:**
  - Any GitHub setting or Squarespace DNS change (unblocks: The owner does it by hand; this session cannot.)

## Unresolved (ask before assuming)
- Why GitHub has not started the hourly schedule (0 scheduled runs from 18:55 to 22:21 UTC on 2026-12-20). Until it does, the owner presses Run workflow after editing the Doc.
- Chrome on the owner's computer still showed "not secure" after the certificate was issued, though the certificate verifies; most likely Chrome remembers the earlier click-through ("You have chosen to turn off security warnings"). The owner has not reported the Incognito or restart result.
- Whether "Request a free consultation" should open a booking calendar; as of 2026-12-20 it jumps to the contact section, whose button opens Gmail compose.
- Testimonials: none on the site; add only with permission from the people quoted.

## Unconfirmed (do not rely on these)
- Whether the Lens box sign-up works end to end: Mailchimp's site is blocked in this session.
- Whether the job's own commits count as repository activity for GitHub's 60-day pause of hourly jobs.
- The Leadership Lens links to mailchi.mp were never opened from here (host blocked).
