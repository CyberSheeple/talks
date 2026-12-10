# Theme shell: source slides

The shell is the March 2026 picoCTF Prep/KickOff deck: Google Slides' **Workshop facilitation** template, **contemporary** variant (dark background, Tomorrow headings, Nunito Sans body, red accent, purple chevrons). The captain's Drive has a copy named `2600NYC October 2026 - CyberSheeple Update (theme shell)`. Export it with **File → Download → Microsoft PowerPoint (.pptx)**, or with the Drive connector (`download_file_content`, export type `application/vnd.openxmlformats-officedocument.presentationml.presentation`).

The page is 10 × 5.625 in. Shape ids below hold in every export of the shell; confirm with `python scripts/deck_lib.py dump shell.pptx` if the shell changes.

| Shell slide | Looks like | Use it for | Shape ids |
|---|---|---|---|
| 1 | Title. Cowsay box top left, huge title with a red bar, header strip, logo picture on the right | Title slide | 803 title (first paragraph empty), 804 cowsay box, 807 header strip (`2600NYC Cyber Sheeple / Month Year / Presenter`), 808 picture (delete it or swap it) |
| 2 | Title, then a short list beside a red vertical bar, arrow-in-circle top right | Lists of 3 to 5 lines, with room on the right for a big number or a callout card | 814 title, 813 list, 815 red bar (resize it with the list) |
| 3 | Title, bullets and two tables | Before/after comparisons. Heavy; prefer `row_table` | |
| 4 | Title and short bullets on the left, six snipped-corner card rows on the right with a label and a value each | Rankings, results, people with one note each | 841 title, 836 bullets; rows top to bottom as (card, label, value): (831, 835, 844) (830, 839, 845) (833, 837, 846) (832, 840, 847) (834, 838, 848) (842, 843, 849) |
| 5 to 20 | Title, red-bar list, screenshot or code on the right | Walkthroughs with a screenshot per step | |
| 21 | Title and a small bullet box on a plain page | Tables, process cards, two-column cards: anything you draw | 985 title, 984 bullets (often deleted) |
| 22 | Title, short bullets, tall picture on the right | A meme, a poster or a screenshot beside 2 to 4 lines | 991 title, 990 bullets, 992 picture |
| 23 | Cyberpunk sheep image with big right-aligned text in a frame | Section breaks and the closer | 997 text, 998 picture |

## Theme values for things you draw

| Role | Value |
|---|---|
| Background | `#080808` (set by the layouts; never paint it yourself) |
| Text | `#FBFBFB` |
| Muted text | `#A6A6A6` |
| Accent (one per slide) | `#FF0000` |
| Neutral outline | `#595959` |
| Headings | Tomorrow |
| Body | Nunito Sans |

Draw cards with `card()` (snipped-corner outline, the shell's own shape) rather than filled boxes.
