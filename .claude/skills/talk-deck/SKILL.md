---
name: talk-deck
description: Build a CyberSheeple 2600NYC talk deck in Google Slides from an agreed outline, always on the same theme shell (Workshop facilitation, contemporary), then write its accessible slides.md. Use when someone asks for slides for a monthly talk, a recap, or a year in review, or to tidy a talk PR's slides.md.
---

# Talk deck

Every CyberSheeple talk deck looks the same: Google Slides' Workshop facilitation template, contemporary variant, copied from the theme shell. This skill gets from "I want to give a talk about X" to a Google Slides deck in that theme, in a fixed order. Do the steps in order and stop for the presenter where it says to.

## 1. Outline first, slides last

Do not open the shell or write any slide until the presenter has signed off on an outline.

1. Ask for the talk length. Budget about 1 to 1.5 minutes per slide; a 15-minute talk is 11 to 13 slides.
2. Gather the facts before you draft. Typical sources:
   - Notion: the roster page and the CTF pages (results, screenshots, who played)
   - Solver repos (`*-solver`): `scoreboard/snapshots/` and the Notion pages they write to hold final placements
   - CTFtime team 430955
   - This repo: `talks/*/talk.json` for past talks
3. Draft the outline as a table: slide number, title, time, content. Give every content slide a title that states its point ("Three top-6 finishes in 2026", not "Highlights").
4. List what you could not find as numbered questions under the outline. Never fill a gap with a guess; leave a visible placeholder instead.
5. Iterate until the presenter says build it. Their wording, jokes and ordering win over yours.

Save the agreed outline as `examples/<YYYY-MM>-<slug>/outline.md` next to the build script (see the example).

## 2. Start from the theme shell, never a blank deck

Export the shell as .pptx (see `references/theme-shell.md`). Map each outline slide to a shell slide with the catalog in that file, and vary the shell slides so neighbors don't look the same: cards, then a table, then a list with a big number, then a full-image break.

## 3. Build

Write `examples/<YYYY-MM>-<slug>/fill.py` on the pattern of the worked example (`examples/2026-12-year-in-review/fill.py`):

```python
from deck_lib import *
prs = build_base(SHELL, PLAN)          # PLAN = shell slide number per talk slide, in order
S = list(prs.slides)
set_lines(shape(S[0], 803), ["2026", "Year in Review"])   # reuse the template's formatting
delete(S[0], 808)                                          # drop what you don't use
textbox(...); card(...); row_table(...)                    # draw the rest in theme colors
prs.save(OUT)
```

```bash
pip install python-pptx lxml
python .claude/skills/talk-deck/examples/<dir>/fill.py shell.pptx out.pptx
```

Rules that keep decks consistent:

- Text goes into the template's own boxes with `set_lines`, so fonts and sizes come from the theme. Draw new boxes only for things the shell has no box for.
- Colors and fonts come from `deck_lib` constants (`FG`, `MUTED`, `RED`, `LINE`, `HEAD`, `BODY`). One red accent per slide.
- Use handles, not real names. Never put credentials, team passwords, tokens, emails or phone numbers on a slide, even though some of the source Notion pages contain them.
- Leave a dashed `card()` with a bracketed label where the presenter will drop in a photo or meme. Don't download images of people.
- Emoji are fine when the presenter asks for them; Google Slides renders them.

## 4. Check, then upload

1. Render: `soffice --headless --convert-to pdf out.pptx`, then `pdftoppm -jpeg -r 80 out.pdf page`, and look at every page for text overflow, overlap and leftover template text.
2. Upload to Google Drive as a Google Slides file: with the Drive connector, `create_file` with the .pptx and `contentMimeType: application/vnd.openxmlformats-officedocument.presentationml.presentation` (Drive converts it), or **File → Import slides** by hand. Title it `2600NYC <Month YYYY> - <Talk title>`.
3. Export the Google version to PDF and check it again. Google wraps text slightly differently from LibreOffice, so table headers are where it usually breaks.

Without a Google Slides editing connector, every fix means a new upload and a new link. Batch the fixes and upload once, and tell the presenter about any earlier copy so they can delete it.

## 5. After the talk

The presenter submits the talk here themselves: **File → Download → PDF Document** in Google Slides, then the [Submit a talk](https://github.com/CyberSheeple/talks/issues/new?template=submit-talk.yml) issue form. Don't open the talk PR for them.

## 6. Write the accessible slides.md

CI opens a draft talk PR with a `slides.md` that is a raw PDF text dump: bullet glyphs instead of lists, cards and columns read out of order, ASCII art flattened, some emoji garbled. That file is the talk's text alternative, so replace it before the PR merges. Follow `references/accessible-slides-md.md`:

1. Check out the talk branch (`talk/<slug>`) the ingest workflow pushed.
2. Export the Google deck as plain text for the exact wording, and render the PDF to see layout and images.
3. Rewrite `talks/<slug>/slides.md` by hand, starting with `<!-- keep -->` so CI stops regenerating it.
4. Run `npm test` and `npm run ingest`, then push to the same branch. The ingest check on the PR must pass and must not change `slides.md`.

If the presenter later uploads a new PDF, they remove the `<!-- keep -->` line, let CI extract it again, and you repeat this step.
