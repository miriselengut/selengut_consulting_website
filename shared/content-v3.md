# Version 3: make it look made by a person, not generated

The user's verdict on version 2: "looks too much like AI created it." Rebuild each concept from scratch (don't patch the old markup). Keep the concept's palette; change everything below.

## Leave out (these are what made it read as AI)
- Gradient or blurred "orb" photo placeholders, glows, glass cards, soft drop shadows, gradient washes. Every colour is flat.
- A small label above every heading ("Our philosophy", "The transformation", "Signature initiative", "From the archive", "Recent edition"). Headings stand alone.
- Arrows in links, buttons and tables. No "Learn more" or "Read more". Links are underlined words that say where they go.
- Stats rows of big numbers, credentials bars, the before/after table, giant "~15".
- Rows of identical cards, bento grids, pill-shaped tags or chips, icons in circles, hover lifts, rounded corners on everything.
- One italic or coloured word inside a headline. Headlines are set in one style.
- Every section centred at the same width with the same padding. Vary the layouts: some text-led columns, some full-bleed colour, some asymmetric.
- Generic line icons (the i-* set) and the redrawn SVG drawings in shared/graphics.svg. Don't use graphics.svg at all.
- The floating "Concept N of 4" pill. Put a plain line in the footer instead: "Design preview, concept N of 4" and a link "All concepts" (index.html).
- Any copy not given below. No taglines in threes, no extra slogans, no invented facts.

## Do
- **Her real artwork.** Logo and engravings from her current site, as tintable masks. In the page's <style>, put the marker `/*@ART@*/`, then, after saving, run from /home/user/selengut-previews: `python3 shared/inline_art.py <your-file>.html` (re-run after every later edit; it replaces the block between its markers). DO NOT open or read shared/art.css: it's ~200 KB of base64.
  Use: `<span class="art art-NAME" aria-hidden="true"></span>`, give it a width (height comes from aspect-ratio), and colour it with CSS `color` (it paints currentColor). Names and aspect ratios:
  - art-logo (630/517): the real round stamp logo. Header ~96–110px wide; can be used large.
  - art-sprig (164/297): coral sprig (her banner).
  - art-waves (900/327): Hokusai-style waves (behind her "Are You Looking To" grid).
  - art-bridge (668/430): Tower Bridge engraving ("How I Can Help").
  - art-wheel (274/264): ship's wheel ("Let's Begin!").
  - art-lighthouse (442/530): lighthouse on rocks ("About Me").
  Keep her mapping: sprig with the hero, waves with the grid, bridge with How I Can Help, wheel with Let's Begin, lighthouse with About Me. Show them as deliberate illustrations, crisp and large enough to see the engraving (roughly 30–70% opacity, or full ink in a light tint), sitting beside or partly behind text the way her site does; never so dark that text loses contrast.
- **Her script.** Allura (fallback 'Great Vibes', cursive) only for her script headings: "Are You Looking To:", "How I Can Help", "Let's Begin!", "About Me", "Contact", plus the script words inside the grid and her signature. At least 48px. Everything else in the concept's serif and sans.
- **Typography, per concept** (Google Fonts, with fallbacks):
  - Concept 1 The Journal: Libre Baskerville + Lexend (her current site's own fonts).
  - Concept 2 Mauve Atelier: Bodoni Moda + Source Sans 3.
  - Concept 3 Navy & Blush: Libre Caslon Display (headings) + Libre Caslon Text (pull lines) + Libre Franklin (body/UI).
  - Concept 4 Soft Modern: Marcellus + Nunito Sans.
- **Like a printed piece.** A real column grid, asymmetric where it helps, generous margins, hairline rules, real typographic detail (a drop cap in About Me, small caps for names, proper quotation marks). Buttons are simple rectangles (Concept 4 may use a 4px radius). Body 17–18px, line length about 60–70 characters.
- **No photos, ever.** Never show images of people or of Ita, and no photo placeholders. Where a picture is needed, use her engravings or her stamp logo.
- **The grid** looks like her original: one ruled table, cells of mixed sizes, lettering that mixes small capitals with script words, no icons, the waves engraving crossing behind it.

## Page, in order (copy is final; light line breaks are fine)

**Top bar**: "We can help set up every person on your team for success." Button: "Schedule a free consult" (href="#contact").

**Header**: art-logo, wordmark "Selengut Coaching and Consulting", nav: About, Coaching, Professional Development, The Leader Within, Leadership Lens, Contact. On phones: logo + a "Menu" details/summary.

**Hero** (with art-sprig and/or the stamp logo; never a photo)
Small line: "Ita Selengut, M.S.Ed. Leadership coaching and consulting."
H1: "Making Great Leaders Extraordinary."
Text: "I coach principals, Heads of School and the teams around them. I've spent 25 years in chinuch and school leadership, more than 12 of them as the founding principal of a school that opened with four students. I know what your week actually looks like."
Buttons: "Schedule a free consult" (#contact), "How coaching works" (#help).

**Are You Looking To:** (with art-waves)
"Dear Board Members, Principals, Educational Leaders and Teachers,"
Script heading "Are You Looking To:" then the ruled grid, her exact lettering (*italic* = script):
Inspire *Change* · MOTIVATE *not just* MANAGE · Engage Students in the *Learning Process* · *Update & Upgrade* · Make Learning *relevant* · BUILD A TEAM · Strengthen your Weakest Links · Adopt *best* practices · Empower your *administrators* to Lead Effectively

**How I Can Help** (id="help", with art-bridge)
"Most of the leaders I work with are already good at what they do. They're also carrying a lot: the emails, the parent calls, the staff issue that keeps coming back, the plans that never quite get started. Coaching gives you time to step back from all of that, look at the situation honestly and decide what you'll do next."
"I don't hand people a list of answers. I ask questions, I tell you what I see, and I help you build habits that make your school less dependent on you."
Then four short entries (as a typeset list or columns, not cards):
- One-on-one coaching: "For principals, Heads of School and executive directors. You bring what's on your desk, whether that's a hard conversation or a team that leans on you too much."
- Professional development: "Workshops for faculties and leadership teams, planned around your school and practical enough to use the next day."
- Leadership teams: "I work with administrative teams on roles and accountability, so the school runs on clear systems and not on one person's stamina."
- The Leader Within: "A cohort of about 15 principals who meet for professional development, coaching and mentorship, and who learn a great deal from each other."

**What I believe** (plain heading, no script)
Four short paragraphs, each led by her phrase in the heading font:
- From reactive to intentional. "You can spend a whole day leading without once leading on purpose. Coaching makes room to choose."
- From managing to leading. "Keeping a school running is one job. Building a school where people grow is another."
- From imposing to empowering. "Getting someone to comply isn't the same as helping them take ownership."
- From potential to possibility. "I see greatness where others see limitations, and much of my work is helping people see it in themselves."

**Professional development sessions**
"Interactive workshops for teachers, principals and leadership teams."
A typeset list (title, then one line):
- From Excuses to Excellence (new this year): Using a coaching lens to help students build grit, ownership and follow-through.
- Relationships to a T: Relationships seen through the teachings of Tomer Devorah, with practical use for staff culture, leadership and students.
- Don't Be Color Blind: Learning to speak the language your students understand.
- From Tension to Trust: De-escalation Essentials: What happens in the brain during escalation, and how to help students, and ourselves, regulate.
- The Beauty of the Forest and the Trees Within: A model Chumash session with a method that carries across Chumash and Tanach.
- Spark Their Flame: How to create real "aha!" moments that lead students to take ownership.
- Character + Competence = Trust: A hands-on team session that ends with a shared mission statement.
Link: "The full list of sessions"

**Let's Begin!** (with art-wheel)
"I'm here to help if you're looking to:" Enhance your leadership strategies | Empower your leaders & educators | Create a more engaging & exciting learning environment
"The first consultation is free. Tell me what's going on, and we'll see together whether coaching is the right fit."
Button: "Schedule a free consult"

**About Me** (with art-lighthouse; never a photo)
"After teaching in schools across Brooklyn, NY for over a decade, my family moved to Waterbury, CT in 2013 to start a Bais Yaakov High School for the young and growing community there. We opened in a little house-turned-school building with four students. B'ezras Hashem, it grew to serve nearly 100 young women."
"Those years brought challenges and triumphs, usually with limited resources. I learned a great deal about leadership, resilience and education, and I was privileged to be mentored by extraordinary leaders and educators who shaped me and my school."
"In June 2025 I left the principal's office to coach and consult full time. Now I get to pass on what I learned to others in chinuch and leadership."
Signature in script: "Ita Selengut", then "M.S.Ed." in small caps.

**The Leader Within**
Quote: "To cultivate exceptional school leaders who lead with vision, intention, menuchas hanefesh, and harchavas hadaas."
"Our school leaders are among our community's most precious resources. The Leader Within brings together about 15 principals who want to grow, for professional development, individual and group coaching, mentorship, and time with colleagues who understand the job."
Link: "About the cohort"

**Leadership Lens**
"Leadership thinking, shared out loud. Short pieces you can read in three minutes, meant to help you pause, reflect and grow. My hope is that each one leaves you with an idea worth thinking about and one small step you can take."
Three recent pieces as a plain list (title, then subtitle):
- What If They're Not Malicious: Taking "lack of skill or lack of will" into our adult lives.
- The Two-Test Rule: Before you ask your teachers to make a change.
- From Reflection to Action: A step-by-step process.
Form: label "Join the Leadership Lens circle", email input id="lens-email" (16px), button "Subscribe", onsubmit="event.preventDefault()". Link: "All past pieces".

**Contact** (id="contact", script heading "Contact")
"Let's talk."
iselengut@selengutconsulting.com (mailto) · 917-757-6410 (tel:+19177576410) · selengutconsulting.com
"This opportunity can be funded through NYC Title Grants."
Button: "Schedule a free consult"

**Footer**: art-logo small, "Making Great Leaders Extraordinary.", "Leadership coaching · Professional development · Organizational consulting", nav links, "© 2026 Selengut Coaching and Consulting", then the plain design-preview line.
