# Version 4: Debbie Selengut's look, Ita's content and art

The user said: "really like look of this website" (debbieselengut.com) and "never include images of people or Ita". Rebuild each concept from scratch in that site's design language, in Ita's colours, with Ita's logo and engravings. The copy stays exactly as in `shared/content-v3.md` ("Page, in order"), plus the short sub-label lines listed below. Screenshots of Debbie's site: `/tmp/claude-0/s/352274427194/scratchpad/debbie/hero.png`, `seg0.png` … `seg3.png`.

## The look to borrow (measured from her site)
- **Headings:** Cormorant Garamond 600, UPPERCASE, line-height ~1.1. H1 clamp(40px,4.6vw,62px); H2 clamp(30px,3.1vw,42px); small heads 20–24px. One colour per concept (her site uses a warm gold #87724A; ours use the concept's heading colour).
- **Sub-label under the heading** (her signature move): a geometric sans, 700, UPPERCASE, 13–15px, letter-spacing ~.26em, in the accent colour, set directly BELOW the heading, never above it. One or two lines max. Text only from the list below.
- **Body:** Cormorant Garamond 500, 19–20px, line-height 1.75, warm charcoal. Line length ≤ 68 characters. The hero's subtitle is Cormorant 400–500 at 22–26px.
- **Buttons:** the sans, 600, UPPERCASE, 13–14px, letter-spacing .06em, padding ~14px 26px, square corners. One filled in the accent, one outlined (2px) in the accent. No arrows.
- **Nav:** Cormorant Garamond 600, 17–18px, sentence case, current item in the accent. White header, logo left (~100px) with a small wash behind it, like her header mark, and a hairline under the header.
- **Hero:** a full-width pale tinted band, ~640–720px tall on desktop. Left: H1, subtitle, two buttons. Right: one engraving printed in the ink colour over a watercolour wash in a tint, offset so the wash peeks out (her family drawing on the pink wash). Optional: her very faint large diagonal shapes in the band (two hard-edged linear-gradient planes, only 2–3% darker than the band).
- **Rhythm:** airy white sections (90–120px padding), alternating art-and-text two-column sections, a centred statement on a sand or blush band, a soft two-stop vertical fade band (tint → white) for The Leader Within, and a centred sign-up flanked by drawings on both sides (her "Get to know…" section) for Leadership Lens.
- **Line art + wash:** every engraving sits on a wash. Engravings at full or near-full opacity in the ink colour (or a mid tone); washes at 40–65% opacity in a pale tint, a little larger than the drawing and offset.

## New shared art (same `.art` mask system; colour with `color`)
- `art-logo` is now **820/736** (her clean Canva logo: rings and name at full ink, the script prints lighter on its own).
- `art-wash-blot` (560/526): a round watercolour blot (behind the logo, the wheel, the lighthouse).
- `art-wash-swash` (480/651): a tall diagonal brush stroke (behind tall drawings: lighthouse, sprig).
- `art-wash-pool` (1000/367): a wide low wash (behind the bridge or the waves).
- The engravings are now the clean files: `art-waves` 1400/513, `art-bridge` 1100/704, `art-wheel` 600/600, `art-lighthouse` 600/716, `art-sprig` 340/607. The waves and bridge already face the way her current site shows them. A mirrored sprig is fine (`transform:scaleX(-1)`).
- Usage stays: `<span class="art art-NAME" aria-hidden="true"></span>`, width set in CSS, `/*@ART@*/` marker in the <style>, then `python3 shared/inline_art.py <file>.html` from /home/user/selengut-previews after every edit. Never open shared/art.css.
- Layering pattern: a positioned wrapper holding the wash span (absolute, behind) and the engraving span (relative, in front).

## Sub-label lines (only these; they're her own words)
- How I Can Help → "Leadership coaching · Professional development · Organizational consulting"
- What I believe → none, or "From potential to possibility"
- Professional development → "Interactive workshops for teachers, principals and leadership teams."
- Let's Begin! → "The first consultation is free."
- About Me → "Ita Selengut, M.S.Ed."
- The Leader Within → "A cohort of about 15 principals"
- Leadership Lens → "Leadership thinking, shared out loud."
- Contact → "Let's talk."
- Are You Looking To: → the salutation "Dear Board Members, Principals, Educational Leaders and Teachers," may be set as the spaced line ABOVE the script heading (it's a greeting, not a label).
When a line is used as a sub-label, don't repeat it in the body text right below.

## Keep from her current site
- Script (Allura, fallback 'Great Vibes', cursive) only for: "Are You Looking To:", the script words inside the grid, "Let's Begin!", and her signature. All other section headings are uppercase Cormorant per Debbie's style.
- The ruled "Are You Looking To:" grid with mixed cell sizes and the waves crossing behind it (optionally a pool wash behind the waves).
- The top bar sentence and the free-consult button, kept slim and quiet.
- Each engraving appears prominently once per page (the sprig may repeat, e.g. both sides of the sign-up). Her default mapping: waves with the grid, bridge with How I Can Help, wheel with Let's Begin, lighthouse with About Me, sprig with the hero or sign-up. When a concept's hero takes one of those, move the freed section to another drawing or the stamp logo on a wash.

## Never
- Images of people or of Ita, photo placeholders, silhouettes or figures of any kind.
- Hearts (Debbie uses heart bullets; use a small ◆ in the accent at 9px or a short hairline instead), leaves, florals, icons in circles, Font Awesome or any icon set, emoji.
- Cards with shadows, glass, rounded pills, stat rows, arrows, "Learn more", invented copy, testimonials.
- Scroll-reveal animations: everything is visible at load.

## Page rules (for the private link)
- `<!DOCTYPE html>`, viewport meta width=device-width, `<title>` like "Selengut homepage, Blush", then right after it a `<meta name="claude:search" content="…">`: 2–3 plain sentences describing the page (a homepage design preview for a leadership coaching practice, its look), naming no private details.
- `:root{color-scheme:light}`; explicit backgrounds everywhere, so the page reads the same in any viewer theme.
- No sideways scroll at 400px and at ~700px; min-width:0 on grid/flex children; the email shows on one line or wraps cleanly; mailto/tel links also show the address/number as text (they already do).
- Form: `onsubmit="event.preventDefault()"`, input id="lens-email" 16px. End the body with the claude.hot field-restore module script from the artifact pages guide, exactly as given there.
- Footer keeps the plain line "Design preview, concept N of 4" and a link "All concepts" (href="index.html").

## The four concepts (same system, different palette and arrangement)
Fonts: Cormorant Garamond (400,500,600, italic 400/500) + the concept's sans + Allura, from Google Fonts with fallbacks.

1. **Blush** (`concept-1-journal.html`) — closest to Debbie's site. Sans: Poppins.
   White ground; hero band #FCEFF1 with the faint diagonal planes; headings dusty mauve #8A6475; accent rose #C4637C (sub-labels, filled button, outline button, current nav); body #3F3A40; engraving ink navy #27324C; washes blush #EDBDC9; statement band warm sand #F4EDE6; fade band #F6E3E6 → white.
   Hero art: the lighthouse on the swash. About Me: the stamp logo large on a blot wash (her seal beside her story).
2. **Navy & Blush** (`concept-2-atelier.html`). Sans: Montserrat.
   White ground; hero band blush #F8E9EB; headings navy #1F2A44; accent dusty mauve #9A6A7D (sub-labels, outline); filled buttons navy with white text; body #36363F; engraving ink navy; washes blush #EBC3CC and a mauve #D7B3C1 for variety; statement band blush #F6E6E8; fade band #EFE3EA → white.
   Hero art: the ship's wheel on a blot wash. Let's Begin!: the sprig pair or the stamp logo (wheel already used). About Me: the lighthouse.
3. **Powder Blue** (`concept-3-consultancy.html`). Sans: Jost.
   White ground; hero band powder #EDF2F9; headings sophisticated blue #33507B; accent rose #BD6E86 (sub-labels, filled button); outline buttons in the blue; body #34394A; engraving ink navy #22314F; washes powder blue #C4D4EB, with a blush #EFC9D2 wash used once or twice for warmth; statement band #F3F6FB; fade band #E4ECF7 → white.
   Hero art: the bridge on a pool wash (wide hero art; the bridge may bleed off the right edge). How I Can Help: the ship's wheel on a blot. Let's Begin!: the sprig pair.
4. **Mauve & Sand** (`concept-4-soft-modern.html`) — the warmest, nearest to Debbie's beige. Sans: Raleway (700 for labels, 600 for buttons).
   Ground warm white #FFFDFB; hero band warm sand #F4EDE5 with the diagonal planes; headings deep mauve #72505F; accent rose #C2687F; filled buttons mauve #72505F; body #3E3838; engraving ink #2E3346 or mauve; washes blush #EBC1CB and sand #E3D3C2; statement band sand #EFE6DB; fade band #F3E4E2 → white.
   Hero: centred, like her current site: the stamp logo large on a blot wash at the top, then the uppercase H1 centred, subtitle, buttons; a sprig on a swash at each side of the band (desktop), mirrored.
