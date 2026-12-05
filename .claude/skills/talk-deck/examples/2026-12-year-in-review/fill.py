"""CyberSheeple 2026 Year in Review (2600NYC, December 2026). Worked example for the talk-deck skill.

    python fill.py shell.pptx out.pptx

shell.pptx is a .pptx export of the theme shell deck. The plan below picks which shell slide
each talk slide starts from; see references/theme-shell.md for what each source slide looks like.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "scripts"))
from deck_lib import *  # noqa: E402,F403
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402,F401

SHELL, OUT = sys.argv[1], sys.argv[2]

# talk slide -> shell slide (1-based)
PLAN = [
    1,   # 1  title
    4,   # 2  roster (card rows)
    21,  # 3  who played what (title + table)
    2,   # 4  momentum (red-bar list + big number)
    4,   # 5  highlights (card rows)
    2,   # 6  talks (red-bar list + callout card)
    21,  # 7  tooling (title + process cards)
    23,  # 7.5 transition (sheep image + big text)
    2,   # 8  2027 CTFs (red-bar list + question card)
    21,  # 9  infra (two cards)
    22,  # 10 captain (text + image slot)
    21,  # 11 resolutions (two cards)
]
prs = build_base(SHELL, PLAN)
S = list(prs.slides)

# ---------- 1. Title ----------
s = S[0]
set_lines(shape(s, 803), ["2026", "Year in Review"], keep_first_empty=False)
set_lines(shape(s, 804), [
    "fortune | cowsay",
    " ______________________________",
    "< 11 CTFs. 24 sheep. 1 flock. >",
    " ------------------------------",
    "        \\   ^__^",
    "         \\  (oo)\\_______",
    "            (__)\\       )\\/\\",
    "                ||----w |",
    "                ||     ||",
])
set_lines(shape(s, 807), ["2600NYC Cyber Sheeple    /   December 2026    /    Joe V"])
delete(s, 808)

# ---------- 2. Roster (cards) ----------
s = S[1]
set_lines(shape(s, 841), ["24 sheep in the flock"])
set_lines(shape(s, 836), ["10 original members, Jan 2025", "14 more joined in 2026", "Most arrived in a March wave"])
move(shape(s, 836), y=1.65, w=3.3, h=1.9)
delete(s, 834, 838, 848, 842, 843, 849)  # drop rows 5-6
rows = [(831, 835, 844), (830, 839, 845), (833, 837, 846), (832, 840, 847)]
founders = [("shepherd", "Had the idea"),
            ("I-BaLL", "Rallied us together"),
            ("joevdotme", "Turned it into a job…"),
            ("Qwerty Pants", "Employee of the Month")]
for i, ((c, l, v), (handle, note)) in enumerate(zip(rows, founders)):
    dy = 1.65 + i * 0.82
    for sid in (c, l, v):
        shape(s, sid).top = Inches(dy)
    set_lines(shape(s, l), [handle])
    set_lines(shape(s, v), [note])
    move(shape(s, v), x=6.55, w=2.95)
textbox(s, 4.61, 1.05, 5.0, 0.45, ["The OGs who showed up and earned their seat"], size=14, color=MUTED)

# ---------- 3. Who played what (table) ----------
s = S[2]
set_lines(shape(s, 985), ["Who played what"])
move(shape(s, 985), w=8.0, h=0.7)
delete(s, 984)
P, C = "\U0001F3F4‍☠️", "✅"
cols = ["", "Shmoo '25", "BSNYC '25", "pico", "Silly 2", "Charm", "Them", "BSNYC '26",
        "PumpCon", "Huntress", "Delaware", "DC610", "Meta"]
grid = [
    ("joevdotme",    [C, C, P, C, C, "", "", C, C, C, C, ""]),
    ("I-BaLL",       [C, P, P, "", "", "", C, C, "", "", "", C]),
    ("Qwerty Pants", [C, "", "", "", C, P, C, "", "", C, "", C]),
    ("shepherd",     [C, C, C, "", "", "", "", C, "", "", "", ""]),
    ("alex",         [C, P, "", "", "", "", "", "", "", "", "", ""]),
    ("upthyme",      ["", "", P, P, C, "", "", C, "", "", "", C]),
    ("killrbunn3",   ["", "", C, "", "", "", "", "", "", "", "", ""]),
    ("John Dunlap",  ["", "", C, "", "", "", "", "", "", "", "", ""]),
    ("dead_core",    ["", "", "", "", P, "", "", "", "", "", "", ""]),
    ("Jean",         ["", "", "", "", "", "", P, "", "", "", "", ""]),
]
row_table(s, 0.4, 1.2, 9.2, [cols] + [[name] + marks for name, marks in grid])
textbox(s, 0.4, 4.95, 9.2, 0.35,
        [[(C + " played with CyberSheeple     ", {}), (P + " mutiny: solo or on another team     ", {}),
          ("SANS Holiday Hack is live now", {"color": RED})]], size=11, color=MUTED)

# ---------- 4. Momentum ----------
s = S[3]
set_lines(shape(s, 814), ["2 events in 2025, 11 in 2026"])
set_lines(shape(s, 813), ["MetaCTF every month on top of that",
                          "A private solver repo for 5 of them",
                          "Honest note: partly unemployed behavior"])
textbox(s, 5.9, 1.55, 3.6, 1.3, [[("2 ", {"color": MUTED}), ("→ ", {"color": MUTED}), ("11", {"color": RED})]],
        size=72, font=HEAD, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
textbox(s, 5.9, 2.9, 3.6, 0.4, ["CTFs played, 2025 vs 2026"], size=14, color=MUTED, align=PP_ALIGN.CENTER)

# ---------- 5. Highlights ----------
s = S[4]
set_lines(shape(s, 841), ["Three top-6 finishes in 2026"])
move(shape(s, 841), w=3.6)
set_lines(shape(s, 836), ["SillyCTF 2: 58th", "Recruited dead_core at Charm"])
move(shape(s, 836), y=1.75, w=3.4, h=1.4)
rows6 = [(831, 835, 844), (830, 839, 845), (833, 837, 846), (832, 840, 847), (834, 838, 848), (842, 843, 849)]
results = [("PumpCon", "2nd of 12"), ("BSides Delaware rfctf", "4th of 15"), ("DC610 Netrun", "6th of 23"),
           ("BSides Charm rfctf", "8th of 29"), ("Huntress", "106th of 1,602"), ("picoCTF 2026", "937th of 4,911")]
for (c, l, v), (ev, place) in zip(rows6, results):
    set_lines(shape(s, l), [ev])
    set_lines(shape(s, v), [place])
    move(shape(s, l), w=2.1)
    move(shape(s, v), x=6.95, w=2.55)

# ---------- 6. Talks ----------
s = S[5]
set_lines(shape(s, 814), ["5 talks, then we fell off after May"])
set_lines(shape(s, 813), ["Nov 2025: qp, picoCTF prep", "Dec 2025: beuller, picoCTF prep",
                          "Mar 2026: joev, picoCTF prep", "Apr 2026: ut",
                          "May 2026: joev, qp, ut, rfctf recap"])
move(shape(s, 813), y=1.55, h=2.75)
move(shape(s, 815), y=1.65, h=2.55)
card(s, 5.9, 1.9, 3.6, 1.6)
textbox(s, 6.1, 2.0, 3.2, 1.4, [[("The talks archive is public", {"font": HEAD, "size": 16, "bold": True})],
                                 [("github.com/CyberSheeple/talks", {"color": MUTED, "size": 13})],
                                 [("Submit yours through an issue", {"color": MUTED, "size": 13})]],
        anchor=MSO_ANCHOR.MIDDLE)

# ---------- 7. Tooling ----------
s = S[6]
set_lines(shape(s, 985), ["Our CTF loop: scrape, solve, write up"])
move(shape(s, 985), w=8.5, h=0.7)
set_lines(shape(s, 984), ["Public repos: the website, plus forks of tools we use or plan to use",
                          "Private repos: one solver per CTF",
                          "Yes, AI. Let me explain"])
move(shape(s, 984), y=1.35, w=8.8, h=1.5)
steps = [("Scrape", "pull the board into git"), ("Solve", "one PR per challenge"),
         ("Writeup", "solves become notes"), ("Labs", "stretch goal: train + recruit")]
bx, by, bw, bh, gap = 0.5, 3.25, 1.9, 1.15, 0.45
for k, (name, sub) in enumerate(steps):
    x = bx + k * (bw + gap)
    card(s, x, by, bw, bh, outline=(LINE if name == "Labs" else RED), dash=(name == "Labs"))
    textbox(s, x + 0.1, by + 0.1, bw - 0.2, bh - 0.2,
            [[(name, {"font": HEAD, "size": 18, "bold": True, "color": (MUTED if name == "Labs" else FG)})],
             [(sub, {"size": 12, "color": MUTED})]], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, space_after=2)
    if k < 3:
        textbox(s, x + bw, by + 0.3, gap, 0.5, ["›"], size=28, font=HEAD, color=RED, align=PP_ALIGN.CENTER,
                anchor=MSO_ANCHOR.MIDDLE)

# ---------- 7.5 Transition ----------
s = S[7]
set_lines(shape(s, 997), ["We'll do it nExT yEaR…", "no, rly"])
move(shape(s, 997), x=3.4, y=4.05, w=6.1, h=1.3)

# ---------- 8. 2027 CTFs ----------
s = S[8]
set_lines(shape(s, 814), ["2027: rfctf and MetaCTF stay on the menu"])
set_lines(shape(s, 813), ["rfctf at BSidesCharm and BSides Delaware, joev captains (for now)",
                          "MetaCTF is here to stay (thx I-BaLL)",
                          "Finally DEFCON?"])
move(shape(s, 813), w=5.0)
card(s, 6.0, 1.75, 3.5, 1.6)
textbox(s, 6.2, 1.85, 3.1, 1.4, [[("What CTFs do ", {}), ("YOU", {"color": RED}), (" want us to tackle next year?", {})]],
        size=20, font=HEAD, bold=True, anchor=MSO_ANCHOR.MIDDLE)

# ---------- 9. Infra ----------
s = S[9]
set_lines(shape(s, 985), ["Infra anyone can take over"])
move(shape(s, 985), w=8.5, h=0.7)
delete(s, 984)
cols2 = [("Today", ["Only shep has hackers.nyc access", "The talks PR has been sitting unmerged",
                     "Every account hangs on one person"], LINE),
         ("2027 plan", ["Vaultwarden for team passwords", "A writeup website", "Move off Notion",
                         "Flat costs where we can: cut per-seat GitHub fees"], RED)]
for k, (head, lines, col) in enumerate(cols2):
    x = 0.5 + k * 4.6
    card(s, x, 1.35, 4.3, 3.6, outline=col)
    textbox(s, x + 0.25, 1.5, 3.8, 3.3,
            [[(head, {"font": HEAD, "size": 20, "bold": True})]] + [[(l, {})] for l in lines],
            size=15, space_after=10)

# ---------- 10. Captain ----------
s = S[10]
set_lines(shape(s, 991), ["No, YOU'RE the captain now"])
move(shape(s, 991), w=4.5, h=1.0)
set_lines(shape(s, 990), ["Easy to take on creds and infra", "Confidence to lead the team",
                          "Easy to hop in and out of the seat"])
move(shape(s, 990), y=1.75, w=4.3, h=1.6)
pic = shape(s, 992)
px, py, pw, ph = pic.left, pic.top, pic.width, pic.height
delete(s, 992)
ph_card = card(s, 5.6, 0.55, 3.9, 4.45, outline=LINE, dash=True)
textbox(s, 5.8, 2.4, 3.5, 0.8, ["[ reversed “I'm the captain now” meme ]"], size=14, color=MUTED,
        align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, name="meme_placeholder")

# ---------- 11. Resolution ----------
s = S[11]
set_lines(shape(s, 985), ["New Year's resolutions for 2027"])
move(shape(s, 985), w=8.5, h=0.7)
delete(s, 984)
res = [("Mine: Badge Swag", ["The bar is HIGH with the challenge coin and popup biz cards \U0001F60D",
                            "Kinda tight but would be cool to have the design submitted for DEFCON (2026-12-31)",
                            "Maybe an RF badge too\u2026",
                            "CyberSheepTF 2028???"], RED, FG),
       ("Yours: ?", ["What will YOU do to inch participation up in 2027?"], LINE, FG)]
for k, (head, lines, col, fg) in enumerate(res):
    x = 0.5 + k * 4.6
    card(s, x, 1.35, 4.3, 3.6, outline=col)
    textbox(s, x + 0.25, 1.5, 3.8, 3.3,
            [[(head, {"font": HEAD, "size": 22, "bold": True})]] + [[(l, {})] for l in lines],
            size=16, space_after=12)

prs.core_properties.title = "2600NYC December 2026 - CyberSheeple 2026 Year in Review"
prs.save(OUT)
print("saved", OUT)
