# Homepage content, version 2: current site's setup + brief

Use this copy as written (light trimming is fine). Section order follows the current Google Site, with the brief's material folded in.

## 0. Top consult bar (replaces the "Design preview" strip; the current site has this bar)
Text: "We can help set up every person on your team for success."
Button: "Schedule a free consult" (href="#contact")

Move the design-preview label to a small fixed pill in the bottom-left corner: "Concept N of 4 · All concepts" with "All concepts" linking to index.html. Small (13px), unobtrusive, z-index above content.

## 1. Header
Stamp logo: inline `<svg><use href="#g-stamp"/></svg>` (from shared/graphics.svg), coloured with CSS `color`, at least 84px across on desktop (the ring text is tiny below that), ~64px on phones.
Wordmark beside or under it: "Selengut Coaching and Consulting".
Nav: About, Coaching, Professional Development, The Leader Within, Leadership Lens, Contact. Button: "Connect with Ita" (href="#contact").

## 2. Hero
Script kicker (Allura): "Elevate your leadership and teaching"
H1: "Making Great Leaders Extraordinary."
Sub: "Helping educational and organizational leaders move beyond the demands of the day to lead with greater clarity, intention, and impact."
CTAs: "Schedule a free consult" (primary), "Explore leadership coaching".
Byline: "Ita Selengut, M.S.Ed. · Leadership Coach"
Graphic: the coral sprig `#g-sprig` as a faint line drawing at the edge of the hero (the current site puts it on its banner), and/or waves along the hero's base. Keep the portrait placeholder.

## 3. "Are You Looking To:" (the current site's signature grid)
Salutation line: "Dear Board Members, Principals, Educational Leaders and Teachers,"
Script heading (Allura, large): "Are You Looking To:"
A hairline-ruled grid of nine cells of MIXED sizes (some cells span two columns or two rows, like the current site), each pairing a line icon with lettering that mixes serif/sans capitals and script words exactly like the current site:
1. Inspire *Change* (icon i-spark)
2. MOTIVATE *not just* MANAGE (icon i-compass)
3. Engage Students in the *Learning Process* (icon i-cycle)
4. *Update & Upgrade* (icon i-arrow)
5. Make Learning *relevant* (icon i-book)
6. BUILD A TEAM (icon i-team)
7. Strengthen Your Weakest Links (icon i-chain)
8. Adopt *best* practices (icon i-ribbon)
9. Empower Your *Administrators* to Lead Effectively (icon i-crown)
(*italic* = script font.) Behind the grid, the waves `#g-waves` as a large faint watermark, as on the current site.
On phones: two columns, then one; the grid must not overflow.

## 4. "How I Can Help" (script heading)
Caps subhead: "Elevate your leadership and teaching with personalized coaching"
Text: "Unlock your potential as an educator or leader through coaching designed around your goals. Whether you're aiming to refine your leadership, strengthen your team, or build a more impactful learning environment, I provide the tools, insight, and support to help you thrive, and to inspire others to do the same."
Then the four services (reuse each concept's existing service cards/panels): Individual Leadership Coaching · Professional Development · Leadership Team Development · The Leader Within.
Graphic: the bridge `#g-bridge` as a faint watermark (the current site uses a bridge here; it also echoes "Building the Bridge").

## 5. A different approach to leadership
Keep the four shifts exactly as in version 1 (Reactive → Intentional, Managing → Leading, Imposing → Empowering, Potential → Possibility).

## 6. Professional Development (from the current site's PD page)
Heading: "Professional Development Sessions"
Line: "Practical. Inspiring. Impactful."
Text: "Interactive workshops designed to strengthen teachers, develop leaders, and build thriving school cultures."
Seven workshops (title + one line). Mark the first "New".
- From Excuses to Excellence (New): Using a coaching lens to help students build grit, ownership, and follow-through.
- Relationships to a T: A bird's-eye view of interpersonal relationships, grounded in the timeless teachings of Tomer Devorah.
- Don't Be Color Blind: Learning to "speak the language" your students understand, to build engagement, trust, and classroom effectiveness.
- From Tension to Trust: De-escalation Essentials: What happens in the brain during escalation, and how to help students, and ourselves, regulate.
- The Beauty of the Forest & the Trees Within: A model Chumash session demonstrating a scalable instructional methodology.
- Spark Their Flame: The why and how of creating authentic "aha!" moments that drive student ownership and growth.
- Character + Competence = Trust: A hands-on team-building experience to articulate core values and write a shared mission statement.
Audience line: "For teachers · principals · leadership teams · stronger schools"
Closing line (script or italic): "Inspiration that informs. Tools that transform. Impact that lasts."
Link: "See all sessions"

## 7. Transformation (keep from version 1, compact)

## 8. "Let's Begin!" (script heading)
Caps subhead: "I'm here to help if you're looking to:"
Three items: Enhance your leadership strategies · Empower your leaders & educators · Create a more engaging & exciting learning environment
Text: "I look forward to working together to unlock the full potential of your leadership, your teachers, and your schools."
CTA: "Schedule a free consult"
Graphic: the ship's wheel `#g-wheel` as a faint watermark, as on the current site.

## 9. "About Me" (script heading)
First person, from the current site:
"After teaching in schools across Brooklyn, NY for over a decade, in 2013 my family relocated to Waterbury, CT, to establish a Bais Yaakov High School for the young and growing community. What began in a little house-turned-school building with just four students has grown, b'ezras Hashem, to serve nearly 100 young women.

That journey was marked by challenges and triumphs, and by limited resources. Along the way I learned invaluable lessons in leadership, resilience, and education, and I was privileged to be mentored by extraordinary leaders and educators who shaped my development and my school's.

In June 2025 I transitioned from my role as principal to focus fully on coaching and consulting. Now I'm passionate about giving back: sharing the experience, insight, and skills I've gained to support and empower others on their own journeys in chinuch and leadership."
Signature in script: "Ita Selengut"; under it "M.S.Ed. · Leadership Coach".
Keep the large facts (25+ years · 2013 · 4 → ~100 · 12+ years) and the quote "I see greatness where others see limitations."
Graphic: the lighthouse `#g-lighthouse` as a faint watermark, as on the current site.

## 10. The Leader Within (keep from version 1)

## 11. Leadership Lens (use the real archive)
Kicker: "Leadership Thinking… Out Loud."
Heading: "Leadership Lens"
Text: "Ideas worth thinking about. Conversations worth having. Three-minute insights to encourage, challenge, and inspire leaders."
Three real recent pieces (title + real subtitle):
- "What If They're Not Malicious": Taking "lack of skill or lack of will" into our adult lives.
- "The Two-Test Rule": Before you ask your teachers to make a change.
- "From Reflection to Action": A step-by-step process.
Form: label "Join the Leadership Lens circle", email input id="lens-email", button "Subscribe" (onsubmit="event.preventDefault()").
Link: "Browse all editions"

## 12. Contact (script heading "Contact")
Line: "The next level of your leadership begins with a conversation."
Three items with small line icons or plain labels:
- Email: iselengut@selengutconsulting.com (mailto:)
- Phone: 917-757-6410 (tel:+19177576410)
- Web: selengutconsulting.com
Funding note (italic, small): "This opportunity can be funded through NYC Title Grants."
Button: "Schedule a free consult"
Section id="contact".

## 13. Footer
Stamp logo (smaller, light colour), "Making Great Leaders Extraordinary.", "Leadership Coaching · Professional Development · Organizational Consulting", nav, "© 2026 Selengut Coaching and Consulting".

## Removed from version 1
"Sound familiar?" (the "Are You Looking To:" grid does that job now).
