# Handoff: Selengut Consulting website: go live
2026-12-18 · for a new AI session · kind: design

_State snapshot for a new AI session. Trust it over assumptions; settled decisions stay settled._

## Objective
Put the approved Watercolour (bolder) homepage live on selengutconsulting.com, hosted on GitHub Pages, with all of its text edited in a Google Doc that updates the website automatically. The owner must be able to edit every piece of text easily without touching code.

## Current state
Design is finished and approved: the bolder Watercolour concept (navy first screen with the lighthouse in navy on a faded-pink painted card, navy and mauve bands with painted edges, "Are You Looking To:" boxes as painted swatches, full Leadership Lens section). Hosting (GitHub Pages) and editing (Google Doc) were chosen by the user on 2026-12-18; nothing for either has been built or set up yet. Drafts from a rejected Google Sheet + Netlify start exist. All files are saved in the user's GitHub repository; the site is not built or switched on there yet. Domain and email settings are unchanged; the domain still forwards to the old Google Site. On 2026-12-18 the owner edited all page text in the copy doc (see Artifacts); the page, build/content.py and the preview link have the final text. No feedback is outstanding. Widths checked: 1440, 700, 400 px.

## Decisions (settled, do not reopen)
- **The live design is Watercolour (bolder), concept-1-watercolor.html, not Navy & Mauve.**: User picked it when asked on 2026-12-18, after asking to keep the watercolour vibe but make it more striking like the Navy & Mauve concept.
- **Text is edited in a Google Doc that the website reads automatically.**: User chose it over a Google Sheet, an editor page or the Squarespace builder, so the owner can edit all text easily.
- **Host on GitHub Pages, using the user's connected GitHub account (miriselengut).**: User: "already connected to github, so use that." Agreed after hearing that GitHub pauses a free account's scheduled Doc check after about two months with no changes.
- **The site goes on the domain selengutconsulting.com.**: User request. The domain is registered at Squarespace, which only forwards it to the Google Site and cannot host a custom-built site.
- **Email for @selengutconsulting.com must keep working: change only the website records in Squarespace, never the email records.**: The user's email address iselengut@selengutconsulting.com depends on the same domain settings. The user asked what email had to do with it, and this was the explanation.
- **Never include images of people or of Ita.**: Explicit user rule.
- **Colours follow the new logo: navy and mauve, with blush, rose and periwinkle tints.**: User: "the color scheme should be folloing the navy and mauve", together with the new SS arrow logo the user supplied.
- **Keep the current site's setup and graphics concept: engraved line art (lighthouse, waves, bridge, ship's wheel, sprig), script lettering, and the "Are You Looking To:" grid, in the current site's section order.**: User: "update all four with the current site's setup. want to keep the sites graphics desing concept also".
- **Leadership Lens gets its own full section, using the content from the current site's Leadership Lens page.**: User pointed out the previews said nothing about Leadership Lens.
- **Type mix: Cormorant caps headings and italic titles, Montserrat body, Libre Baskerville for the How I Can Help intro.**: User found one serif repeated everywhere, then all-sans text repetitive.
- **Hero art: navy lighthouse on a faded-pink painted card (art-swatch-b, two layers).**: User found see-through washes on navy neon-ish; see-through pink on navy turns lilac.

## Dead ends (do not retry)
- **Starting the Google Sheet + Netlify setup without asking.**: User: "do not make descions. why starting with google drive and netlify??" Ask before choosing any tool, account, repository name or service.
- **Four-concept rounds (v1 to v4).**: v2 "looks to much like ai created it"; v4 concepts were "all too similar". Replaced by two very different concepts, then one was chosen.
- **Heavy, opaque watercolour splotches; bright see-through washes on navy.**: User wanted them "more delicate/transprent". The current washes are thin two-layer glazes.
- **The soft, airy Watercolour version from earlier on 2026-12-18.**: User asked to make it more striking. Superseded by the bolder version with navy and mauve painted bands.
- **Squarespace builder, Netlify and Cloudflare Pages for hosting.**: Not chosen. Squarespace means rebuilding the design in its builder; Cloudflare means moving all domain settings, email included.
- **Old coral logo and old round stamp logo.**: Superseded by the new navy and mauve SS arrow logo.

## Artifacts
- **GitHub repository with every file below (paths are relative to it; README.md explains the folders)** at `https://github.com/miriselengut/selengut_consulting_website (branch main)`: current
- **Private preview link (claude.ai artifact, shared with the organization): overview page plus both concepts** at `https://claude.ai/artifact/Ha9P93HRm35LXN9RBmvwqc (slug 8632edaa-0e07-488f-ba32-9117d9f848e3, files index.html, concept-1-watercolor.html, concept-2-navy.html)`: current; concept-1-watercolor.html in it is the approved design
- **Website copy doc (Claude Doc), edited and approved by the owner** at `https://claude.ai/artifact/WQS13446bNsvqtN5P1cwrP`: final copy, 2026-12-18; matches the page and build/content.py
- **Approved design page, all artwork and logos inlined (about 1.1 MB)** at `concept-1-watercolor.html`: final design
- **Artwork stylesheet: engraving masks, watercolour washes, painted band edges, painted swatches, logo pieces** at `shared/art.css (inlined by shared/inline_art.py)`: final
- **Design spec for v5** at `shared/content-v5.md`: reference; the bolder Watercolour changes are not written into it
- **All website text in page order with a code per piece (lists: look, offer, belief, workshop, option, piece)** at `build/content.py and build/content.csv`: final copy (2026-12-18); reusable as the starting text for the Google Doc
- **Page body with a data-k code on every piece of text** at `build/body.html`: draft, untested
- **Browser script that reads a published Google Sheet CSV** at `live-site/site-text.js and live-site/sheet-link.js`: draft for the rejected Sheet approach; must be redone for a Google Doc
- **Editing spreadsheet** at `Selengut-website-text.xlsx`: superseded by the Google Doc (not built yet)
- **Navy & Mauve concept** at `concept-2-navy.html`: not chosen; kept for reference
- **Older specs, overview page, inliner** at `shared/content-v2.md, content-v3.md, content-v4.md, shared/graphics.svg, index.html, shared/inline_art.py`: content-v2 to v4 and graphics.svg superseded by content-v5.md; index.html = preview overview; inline_art.py current
- **Art sources and scripts; earlier rounds** at `art-sources/; archive-v4/, archive-v5-soft/, screens/`: art-sources is reference for remaking art; the archives are superseded by concept-1-watercolor.html

## Verbatim essentials (use exactly)
- **Website GitHub repository (owner and name use underscores)**: `https://github.com/miriselengut/selengut_consulting_website`
- **Domain**: `selengutconsulting.com`
- **GitHub account connected**: `miriselengut`
- **Current Google Site**: `https://sites.google.com/selengutconsulting.com/selengutconsulting/home`
- **Leadership Lens page (keeps working after the domain moves)**: `https://sites.google.com/selengutconsulting.com/selengutconsulting/home/leadership-lens`
- **Workshops page used by "The full list of sessions"**: `https://sites.google.com/selengutconsulting.com/selengutconsulting/home/professional-development-presentations`
- **Leadership Lens sign-up (Mailchimp) found on the current Lens page**: `https://selengutconsulting.us2.list-manage.com/subscribe?u=9d15c6fecaf2f15ce6f42264e&id=316d90bf0b`
- **Contact email**: `iselengut@selengutconsulting.com`
- **Phone**: `917-757-6410`
- **Brand tagline**: `Making Great Leaders Extraordinary.`
- **Name line**: `Ita Selengut, M.S.Ed., Leadership Coach`
- **Navy**: `#0C266D`
- **Deep navy (top bar)**: `#0A1E57`
- **Mauve**: `#9C4673`
- **Deep mauve**: `#7E3558`
- **Light mauve**: `#CC82A0`
- **Pink (text on navy)**: `#F2C6D8`
- **Blush background**: `#FAF1F5`
- **Text colour**: `#2B2E40`
- **Fonts**: `family=Allura&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500;1,600&family=Montserrat:wght@500;600;700`
- **Style reference site the user likes**: `https://debbieselengut.com/`
- **Preview artifact slug**: `8632edaa-0e07-488f-ba32-9117d9f848e3`

## Working preferences (follow these)
- Do not make decisions for the user: ask before choosing tools, accounts, services, repository names or settings ("do not make descions").
- Explain technical things in plain, non-technical terms; the user asked what a timer, hosting and email records had to do with it.
- Never include images of people or of Ita.
- Nothing should look AI-made, in design or wording ("looks to much like ai created it"). Copy is in Ita's own first-person voice, plain and specific.
- Never invent testimonials, facts or claims.
- From the original brief, avoid hearts, leaves and floral motifs, stock imagery, overly spiritual or mystical design, and excessively busy pages.
- Watercolour should be delicate and see-through, but the overall page striking and high-contrast, like the Navy & Mauve concept.
- Logo pieces sit only on white or pale backgrounds; the round badge also works on navy.

## Open items
- **Next step:** Ask the user whether this same repository (selengut_consulting_website) should also host the live site on GitHub Pages, and whether it may be made public (GitHub Pages on a free account needs a public repository), before changing any repository settings.
- **Then:**
  - Get the approved design from the repository: concept-1-watercolor.html.
  - Propose how the Google Doc will be laid out (headings per section, how lists and links are written) and get the user's approval before building it.
  - Build the site so the text comes from the Google Doc: a scheduled GitHub job reads the published Doc and rebuilds the page, so no browser access to Google is needed. Explain the schedule and the 60-day pause in plain terms.
  - Make the Google Doc with all current text (a .docx the owner uploads to Google Drive) and walk the owner through sharing or publishing it.
  - Turn on GitHub Pages, then give step-by-step Squarespace instructions: stop the forwarding and add only the website records for GitHub Pages, leaving email records untouched.
  - Remove preview-only bits from the live page: the "Design preview, concept 1 of 2" footer line, the claude:search meta tag and the claude.hot script.
- **Blocked:**
  - Switching on GitHub Pages (unblocks: User confirms the repository to use and whether it may be public.)
  - Connecting selengutconsulting.com (unblocks: Site live on GitHub Pages, then the user edits DNS records in Squarespace.)
  - Live Google Doc (unblocks: User creates or uploads the Doc in their Google account and shares or publishes it.)

## Unresolved (ask before assuming)
- Whether "Schedule a free consult" should open a booking calendar or an inquiry form (currently it jumps to the contact section and the contact button opens an email).
- Testimonials: none are on the site; they can be added only with permission from principals and workshop participants.
- Whether the Leadership Lens sign-up box should post straight to the Mailchimp list or just link to it.

## Unconfirmed (do not rely on these)
- Which email provider @selengutconsulting.com uses: the email records were never inspected.
- Whether a published Google Doc can be read directly by a browser: never tested. A scheduled GitHub job avoids the question.
- Whether the user wants the Navy & Mauve concept kept anywhere after launch.
