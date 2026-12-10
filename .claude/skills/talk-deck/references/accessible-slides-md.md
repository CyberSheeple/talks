# Writing an accessible slides.md

`slides.md` is the text alternative to `slides.pdf`: what a screen reader user, a search engine, or someone on a slow phone gets instead of the deck. CI's first version is a raw PDF text dump. It loses indentation, reads cards and columns out of order, turns bullet glyphs into `●`, and garbles some emoji (Google exports the pirate flag as a private-use glyph). Replace it with a hand-written file.

Worked example: `talks/2026-12-04-cybersheeple-2026-year-in-review/slides.md`.

## Source text

Take the words from the Google deck, not the PDF. With the Drive connector, `download_file_content` with `exportMimeType: text/plain` returns every text box with its spacing and emoji intact, in slide order. Use the rendered PDF (`pdftoppm`) only to check layout, reading order, and what the images show.

## File shape

```markdown
<!-- keep -->
<!-- Hand-written text alternative for slides.pdf. Ingest won't overwrite this file while the line above is here. -->

## Slide 1

### The slide's real title

Body…
```

- The first line must be `<!-- keep -->`. Without it, the ingest workflow regenerates the file from the PDF on the next push and your edits are gone.
- Every slide starts with exactly `## Slide N`, with nothing else on the line. The catalog and `align` split on that heading, so put the title on its own `###` line under it.
- One `## Slide N` per PDF page, numbered to match the PDF, even for a slide that is only an image.

## Content rules

| On the slide | In slides.md |
|---|---|
| Title | `### Title` directly under `## Slide N` |
| Bullets (any glyph) | `-` list items, one per bullet |
| Steps, rankings, a process with arrows | `1.` numbered list, in order |
| Label + value cards, results, people + roles | A table with a header row, one row per item |
| Grid or matrix | A table whose first header cell names the rows (`Player`), plus a legend line before it that explains every symbol and what a blank cell means |
| Big stat callout | `**2 → 11**` plus the sentence that explains it |
| Two-column "Today / Plan" cards | `**Today**` and `**Plan**` labels, each followed by its own list |
| Question or punchline in a callout | Its own bold line |
| ASCII art | Fenced `text` block with spacing copied exactly from the deck, preceded by one plain sentence saying what it shows and what it says |
| Photo, meme, illustration | `_Image: …_` saying what it shows and quoting any caption text in full. Describe people by what they're doing, not by name |
| URL | A real Markdown link |
| Footnote or disclaimer | `_italic line_` at the end of that slide |
| Header strip (event / date / presenter) | Plain line under the title on slide 1 only |

- Order things as a person reads the slide: title, then the main point, then supporting detail, then footnotes. Never follow the PDF's text order.
- Keep the presenter's wording, spelling jokes (`nExT yEaR`) and emoji. Fix only line-wrap breaks the PDF introduced.
- Use handles, never real names, emails or anything secret, the same as on the slides.
- No `●`, `›`, `→` used as bullets or separators; use Markdown structure instead. An arrow that is part of the content (`2 → 11`) stays.

## Check

```bash
npm test
npm run ingest        # must report the talk as indexed; slides.md must be unchanged afterwards
git diff --stat       # only slides.md and talks/index.json should change
```

Open the file on GitHub and read it top to bottom without looking at the deck. If any slide makes no sense alone, it's missing context.
