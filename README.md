# Selengut Coaching and Consulting website

Design files for the new selengutconsulting.com homepage.

## Chosen design

- `concept-1-watercolor.html`: the approved design (bolder Watercolour, navy and mauve).
- `index.html`: overview page that shows both concepts.
- `concept-2-navy.html`: Navy & Mauve concept (not chosen, kept for reference).

## Live site

`docs/` is the live site for selengutconsulting.com (GitHub Pages publishes this folder from the `main` branch).
Don't edit `docs/index.html` by hand. Change `concept-1-watercolor.html`, then rebuild:

```
python3 build/make_live.py
node build/make_share_image.js
```

`make_live.py` removes the preview-only parts, adds the real page title, description and site icons, sends the Leadership Lens box to Mailchimp and links "The full list of sessions" to the Professional Development page. `make_share_image.js` makes `docs/share.jpg`, the picture shown when someone shares the link.

## Folders

- `handoff/`: every decision so far, and the prompt for picking the work up in a new chat (`resume-prompt.txt`).
- `shared/`: the art (`art.css`), the page text (`content-v5.md` is current) and `inline_art.py`, which copies only the art a page uses into it.
- `art-sources/`: the engraving and logo source images, the painted washes, and the scripts that made them.
- `build/` and `live-site/`: early drafts of the text-editing setup (made for a spreadsheet, before the Google Doc choice). Not finished or tested.
- `Selengut-website-text.xlsx`: replaced by the Google Doc choice.
- `archive-v4/`, `archive-v5-soft/`, `screens/`: earlier rounds, kept for reference.

## Not done yet

Connecting a Google Doc so text edits update the site. See `handoff/HANDOFF.md`.
