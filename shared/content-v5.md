# Version 5: two truly different concepts, navy and mauve, the new SS logo

The user's feedback on version 4:
- "make the watercolor splotches more delicate/transparent. it should match the vibe better."
- "it doesn't say anything about leadership lens" (her Leadership Lens page has real content; use it, below).
- "the websites are all too similar - give two completely different concepts. the color scheme should be following the navy and mauve."
- "actually this is the update logo": the SS arrow mark with the SELENGUT CONSULTING wordmark.
Still true: never any image of a person or of Ita, never photo placeholders, never invented copy or testimonials.

Build two pages:
- `concept-1-watercolor.html` ("Watercolour")
- `concept-2-navy.html` ("Navy & Mauve")
They must not look like siblings: different type, layout, colour blocking and graphic language.

## Brand colours (measured from the new logo)
- Navy #0C266D (wordmark, headings). Deep navy for dark bands: #0A1E57.
- Mauve #9C4673 (wordmark "Consulting", labels, buttons). Deep mauve: #7E3558. Light mauve: #CC82A0.
- Tints: blush #FAF1F5, rose mist #F3E3EB, periwinkle mist #EEF2FA.
- Text on light: #2B2E40. Text on navy: #FFFFFF, with #D9C3D0 or #C9D3EE for quieter lines.

## Shared art (same system as before; never open shared/art.css)
Put `/*@ART@*/` in the <style>, then run from /home/user/selengut-previews: `python3 shared/inline_art.py <file>.html` after every edit. It now inlines ONLY the art classes your page mentions.
- **New logo** (full-colour images, not masks): `<span class="logo logo-NAME" role="img" aria-label="Selengut Consulting"></span>`, with a width.
  - logo-mark (475/400): the SS arrows only.
  - logo-word (755/121): the SELENGUT CONSULTING wordmark with its rule ending in a dot.
  - logo-stack (755/546): the arrows above the wordmark.
  - logo-badge (700/700): the round badge ("Consulting • Coaching • Education • Leadership", "Where Great Leadership Becomes Extraordinary."). Its inside is white, so it works on navy.
  The logo was designed on white: put logo-mark, logo-word and logo-stack only on white or very pale tints, never on navy or mauve.
- **Engravings** (masks, colour with `color`): art-waves 1400/513, art-bridge 1100/704, art-wheel 600/600, art-lighthouse 600/716, art-sprig 340/607.
- **Watercolour washes**, now delicate two-layer glazes (masks): art-wash-blot 560/526, art-wash-swash 480/651, art-wash-pool 1000/367.

## Copy
Everything from `shared/content-v3.md` ("Page, in order") stays as written, with these changes:
- Hero small line: "Ita Selengut, M.S.Ed., Leadership Coach"
- About Me sign-off (from her email signature): "Warmly," then "Ita Selengut, M.S.Ed." then "Leadership Coach".
- Footer: tagline "Making great leaders extraordinary."; services line "Consulting · Coaching · Education · Leadership".
- **Leadership Lens** is a real feature, not a footnote. Give it its own full section and enough space. Her wording (from her Leadership Lens page and its banner):
  - Title: "Leadership Lens" (her banner sets "Leadership" in navy and "Lens" in mauve; you may do the same).
  - Tagline: "Leadership Thinking… Out Loud."
  - Line: "Ideas Worth Thinking About. Conversations Worth Having."
  - Line: "Three-minute insights to encourage, challenge, and inspire leaders."
  - Intro: "Welcome to Leadership Lens, where leadership thinking is shared out loud. These three-minute insights are an invitation to pause, reflect, and grow. Each issue offers practical ideas, thoughtful perspectives, and meaningful questions designed to encourage, challenge, and inspire leaders. My hope is that every Leadership Lens leaves you with one idea worth thinking about, one conversation worth having, and one small step that creates lasting impact."
  - Recent pieces (title, then its line). Each title links to her Leadership Lens page.
    1. Before We Blame Sudoku… Look in the Mirror First: Six questions every teacher should regularly ask herself.
    2. Mah Jong, Anyone?: My brain is busy surviving. Use your own learning struggle to lead with greater compassion and understanding.
    3. Abolish This Word: Before we label a student’s behavior, let’s ask: what skill is she missing?
    4. What If They’re Not Malicious: Taking “lack of skill or lack of will” into our adult lives.
    5. Energy ≠ Achrayus: Leadership and accomplishment aren’t just about energy. They’re about responsibility.
    6. The Two-Test Rule: Before you ask your teachers to make a change.
  - Sign-up: label "Join the Leadership Lens circle", email input id="lens-email" (16px), button "Subscribe", `onsubmit="event.preventDefault()"`. Link "All past pieces".
  - Link URL for all of these: https://sites.google.com/selengutconsulting.com/selengutconsulting/home/leadership-lens
  - Her page uses a ☕ before each piece and flowers in its banner: leave both out (no emoji, no florals).

## Never
People or figures of any kind; photos or placeholders; hearts, leaves, florals; icons or emoji; drop shadows, glass, glossy effects (the logo itself is the only glossy thing); stat rows; arrows in text; "Learn more"; scroll animations; invented copy.

## Page rules (for the private link)
`<!DOCTYPE html>`; viewport meta; `<title>` "Selengut homepage, Watercolour" / "Selengut homepage, Navy & Mauve"; right after it a `<meta name="claude:search" content="…">` (2–3 plain sentences: a homepage design preview for a leadership coaching practice, and its look). `:root{color-scheme:light}` and explicit backgrounds. No sideways scroll at 400px and 700px; min-width:0 on grid/flex children. mailto/tel links also show the text. End the body with the claude.hot field-restore module script from the artifact pages guide, exactly as given there. Footer: "Design preview, concept N of 2" and a link "All concepts" (href="index.html").

---

## Concept 1 — Watercolour (`concept-1-watercolor.html`)
The look the user liked on debbieselengut.com, refined. Airy, feminine, delicate.
- **Type:** Cormorant Garamond 600 UPPERCASE headings in navy #0C266D (H1 clamp(40px,4.6vw,62px), H2 clamp(30px,3vw,42px)); under each heading a Montserrat 700 UPPERCASE sub-label, 13–14px, letter-spacing .26em, in mauve #9C4673 (sub-label lines as in content-v4.md). Body Cormorant Garamond 500, 20px/1.75, #2B2E40. Allura only for "Are You Looking To:", the grid's script words, "Let's Begin!" and "Warmly,". Buttons: Montserrat 600 UPPERCASE 13px, square; filled mauve #9C4673 and outlined navy.
- **Watercolour, delicate:** every engraving sits on TWO overlapping washes, one rose-mauve (#D596B5) and one periwinkle (#B3C2E6), each at about 50–70% opacity, offset so they peek out unevenly. They should read as thin, transparent glazes, never as solid blobs. Engravings in navy #0C266D at about 85–90%.
- **Header:** white; logo-mark (~52px tall) beside logo-word (~220px wide); nav in Cormorant Garamond 600, 17px; hairline under it. Slim top bar on blush with the consult line.
- **Hero:** pale blush band (#FAF1F5) with Debbie's very faint large diagonal planes; left: small line, H1, subtitle, two buttons; right: the lighthouse on its two washes.
- **Sections, in order:** Are You Looking To (script heading; ruled grid; waves in periwinkle-navy at ~30% over a faint pool wash). How I Can Help (bridge on washes left, text right; four entries in two columns under hairlines). What I believe (centred on a rose-mist band, a sprig on washes at one side). Professional development (white; centred heading + sub-label; two-column list with small ◆ markers). Let's Begin! (script; the wheel on washes; the three options as ruled rows). About Me (the round logo-badge on a soft wash beside her story; sign-off "Warmly," in Allura, then her name and "Leadership Coach"). The Leader Within (soft vertical fade, periwinkle mist to white; the quote in Cormorant italic). **Leadership Lens** (a generous section: title with "Lens" in mauve, the italic tagline, a short rule with a small diamond in its middle, the two lines, the intro, the six pieces in a two-column list under hairlines, then the sign-up centred between two sprigs on washes, one mirrored). Contact. Footer (white or blush; logo-stack small; tagline; services line; links; preview line).

## Concept 2 — Navy & Mauve (`concept-2-navy.html`)
Completely different: confident, structured, colour-blocked, built from the new logo's own language. **No watercolour and no engravings at all.** Script only for "Warmly,".
- **Type:** Cinzel 600/700 for headings and big statements (it echoes the logo's classical capitals); Montserrat for body (400, 17px/1.75) and for labels and buttons (600/700); Libre Baskerville italic for taglines, the hero subtitle's lead line and quotes (it echoes "Making great leaders extraordinary." in her signature).
- **Colour blocks:** full-bleed deep navy #0A1E57 bands with white text; one mauve #9C4673 band (Let's Begin!) with white text; blush #FAF1F5 light bands; white. Labels on navy in light mauve #E2B4CA.
- **Graphic language from the logo** (use with restraint):
  - The rule that ends in a dot, as on her wordmark and signature: a 1px line with a 6px dot at one end. Use it as the divider under headings and between list items.
  - A rule with a small diamond in its middle, as on her Leadership Lens banner, used once.
  - The badge's flowing lines, drawn as 3–4 thin SVG strokes (1–1.5px, light mauve and periwinkle on navy, no fills, no gradients) along the lower part of the hero.
  - The SS arrows' rising angle may appear once as a gently angled section edge (clip-path, about 3–4°).
- **Header:** white; logo-mark (~48px tall) beside logo-word (~220px); nav in Montserrat 500, 14px; a mauve "Schedule a free consult" button at the right. The top-bar sentence sits in a thin navy strip above.
- **Hero:** full-bleed deep navy. Left: the small line in light mauve caps, the H1 in Cinzel white (clamp(40px,4.8vw,64px)), the intro, two buttons (mauve filled, white outline). Right: the round logo-badge at ~380–440px, with the flowing lines passing behind or below it.
- **Sections, in order:**
  - Are You Looking To: white. The salutation in Libre Baskerville italic, then "Are You Looking To:" in Cinzel. The grid as a flat colour mosaic (a few cells navy with white text, a few blush, the rest white, all on 1px rules). Words in Cinzel capitals with the script words set in Libre Baskerville italic mauve.
  - How I Can Help: two columns. Left: heading, the two paragraphs. Right: the four services, separated by the rule-and-dot, names in Cinzel.
  - What I believe: deep navy band. Each of the four shifts set as a typographic move: the "from" word small in light lavender, the "to" word large in white Cinzel, then the sentence. 2×2.
  - Professional development: blush band; two-column editorial list; "New this year" in small mauve capitals.
  - Let's Begin!: the mauve band, with "Let's Begin!" in Cinzel. The three options in three columns divided by thin white rules, then the line and a white button.
  - About Me: white. Left column: logo-mark, then her signature recreated in type: "Warmly," (Allura, mauve), "Ita Selengut," (Libre Baskerville bold, navy) "M.S.Ed." (mauve), "LEADERSHIP COACH" (Montserrat spaced, navy), the rule-and-dot, "SELENGUT CONSULTING" (Montserrat spaced, mauve), "Making great leaders extraordinary." (Libre Baskerville italic). Right column: the story.
  - The Leader Within: deep navy band; the quote large in Libre Baskerville italic white; the paragraph; an outline button.
  - **Leadership Lens:** a white band laid out like her banner: "Leadership Lens" (Libre Baskerville, "Lens" in mauve), the italic tagline, the rule with the diamond, "Ideas Worth Thinking About. Conversations Worth Having." and "Three-minute insights…" in Montserrat. Then the intro. Then the six pieces as a 3×2 editorial grid (hairline above each; title in Libre Baskerville, line in Montserrat). Then a navy panel with the sign-up (white input, mauve button) and "All past pieces".
  - Contact: blush; the email, phone and site large in Cinzel or Libre Baskerville; the Title Grants line; a button.
  - Footer: deep navy; logo-badge at ~110px; tagline in Libre Baskerville italic; services line; links; preview line.
