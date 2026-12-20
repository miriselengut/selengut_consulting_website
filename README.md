# Selengut Coaching and Consulting website

Design files for the new selengutconsulting.com homepage.

## Live site

`docs/` is the live site for selengutconsulting.com (GitHub Pages publishes this folder from the `main` branch).
The design is the designer's version 3 (`design-v3/reference.html`, unchanged) plus the owner's changes, built by
`build/make_live_v3.py`. Don't edit `docs/index.html` by hand.

## Changing the words: the Google Doc

All the words on the page live in the owner's Google Doc, published to the web (its address is in
`build/doc-address.txt`). Every hour, `.github/workflows/update-text-from-doc.yml` reads the Doc, rebuilds the page
and publishes it if the text changed. The current text is also kept in `build/site-copy.json`.
If the Doc cannot be read (a renamed heading, an empty box, the wrong number of rows), that run fails and the site
keeps its last version. To run it straight away: Actions tab, "Update website text from the Google Doc", Run workflow.
GitHub pauses hourly jobs after 60 days with no activity in the repository; the Actions tab then offers to turn it back on.

To rebuild by hand (design changes):

```
python3 build/make_live_v3.py --doc
node build/make_share_image.js
```

`build/site_copy.py` reads the Doc and puts the words into the page. `build/make_copy_doc.py` wrote the first
version of the Doc as a Word file. Workshop drawings: `art-sources/scripts/draw_workshop_icons.py`, then
`render_workshop_icons.js` and `paint_workshop_icons.py`.

## Earlier designs

- `concept-1-watercolor.html`: the first live design (built by `build/make_live.py`), replaced on 2026-12-20.
- `index.html`, `concept-2-navy.html`: the overview page and the Navy & Mauve concept, kept for reference.

## Folders

- `handoff/`: every decision so far, and the prompt for picking the work up in a new chat (`resume-prompt.txt`).
- `shared/`: the art (`art.css`), the page text (`content-v5.md` is current) and `inline_art.py`, which copies only the art a page uses into it.
- `art-sources/`: the engraving and logo source images, the painted washes, and the scripts that made them.
- `live-site/`: an early draft of the text-editing setup (made for a spreadsheet, before the Google Doc choice). Not used.
- `Selengut-website-text.xlsx`: replaced by the Google Doc choice.
- `archive-v4/`, `archive-v5-soft/`, `screens/`: earlier rounds, kept for reference.
