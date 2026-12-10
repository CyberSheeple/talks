"""Helpers for building a CyberSheeple talk deck from the theme shell (.pptx export).

The theme shell is the "Workshop facilitation" Google Slides template in its contemporary
(dark) variant. Every talk deck starts as an export of it, so fonts, colors, layouts and the
chevron/arrow decorations stay the same from talk to talk.

    from deck_lib import *
    prs = build_base("shell.pptx", [1, 4, 21, 2], "base.pptx")   # pick source slides, in order
    s = list(prs.slides)
    set_lines(shape(s[0], 803), ["2026", "Year in Review"])

Shape ids come from `python scripts/deck_lib.py dump shell.pptx`.
"""
import copy
import sys

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

# Theme values (theme2.xml of the shell). Use these for anything you draw yourself.
FG = RGBColor(0xFB, 0xFB, 0xFB)      # lt1, body text on the dark background
MUTED = RGBColor(0xA6, 0xA6, 0xA6)   # captions, secondary text
RED = RGBColor(0xFF, 0x00, 0x00)     # accent1, the one accent
LINE = RGBColor(0x59, 0x59, 0x59)    # dk2, neutral outlines
HEAD, BODY = "Tomorrow", "Nunito Sans"

__all__ = ["FG", "MUTED", "RED", "LINE", "HEAD", "BODY", "Inches", "Pt", "PP_ALIGN", "MSO_ANCHOR", "qn",
           "build_base", "shape", "delete", "set_lines", "move", "textbox", "card", "strip_timing",
           "clear_notes", "row_table", "dump"]


# ---------- structure ----------

def _dup_slide(prs, src):
    """Append a copy of `src` (shapes, images, background) and return it."""
    new = prs.slides.add_slide(src.slide_layout)
    tree = new.shapes._spTree
    for el in list(tree)[2:]:          # drop the layout placeholders python-pptx added
        tree.remove(el)
    rid_map = {}
    for rid, rel in src.part.rels.items():
        if rel.is_external or "notesSlide" in rel.reltype or "slideLayout" in rel.reltype:
            continue
        rid_map[rid] = new.part.relate_to(rel._target, rel.reltype)
    for el in list(src.shapes._spTree)[2:]:
        tree.append(copy.deepcopy(el))
    src_bg = src._element.cSld.find(qn("p:bg"))
    if src_bg is not None:
        new._element.cSld.insert(0, copy.deepcopy(src_bg))
    for node in new._element.iter():
        for attr in (qn("r:embed"), qn("r:link"), qn("r:id")):
            v = node.get(attr)
            if v in rid_map:
                node.set(attr, rid_map[v])
    return new


def build_base(shell_path, plan, out_path=None):
    """Return a Presentation whose slides are copies of the shell's slides `plan` (1-based), in order.

    A source slide may appear more than once. Shell slides not in the plan are dropped, and
    python-pptx only saves parts that are still referenced, so their media goes with them.
    """
    prs = Presentation(shell_path)
    originals = list(prs.slides)
    sldIdLst = prs.slides._sldIdLst
    orig_ids = list(sldIdLst)
    used, order = set(), []
    for n in plan:
        src = originals[n - 1]
        if n not in used:
            used.add(n)
            order.append(orig_ids[n - 1])
        else:
            _dup_slide(prs, src)
            order.append(list(sldIdLst)[-1])
    for el in list(sldIdLst):
        sldIdLst.remove(el)
    for el in orig_ids:
        if el not in order:
            prs.part.drop_rel(el.rId)
    for el in order:
        sldIdLst.append(el)
    for s in prs.slides:
        strip_timing(s)
        clear_notes(s)
    if out_path:
        prs.save(out_path)
    return prs


def strip_timing(slide):
    """Remove animations. Required after deleting any shape an animation points at."""
    for t in slide._element.findall(qn("p:timing")):
        t.getparent().remove(t)


def clear_notes(slide):
    if slide.has_notes_slide:
        slide.notes_slide.notes_text_frame.text = ""


# ---------- shapes ----------

def shape(slide, sid):
    for sh in slide.shapes:
        if sh.shape_id == sid:
            return sh
    raise KeyError(f"shape id {sid} not on slide")


def delete(slide, *sids):
    for sid in sids:
        el = shape(slide, sid)._element
        el.getparent().remove(el)


def set_lines(sh, lines, keep_first_empty=False):
    """Replace a template box's text, one paragraph per line, keeping the template's formatting.

    Hyperlinks and underlines from the source slide are dropped.
    """
    txBody = sh.text_frame._txBody
    paras = txBody.findall(qn("a:p"))
    tpl = next((p for p in paras if "".join(t.text or "" for t in p.iter(qn("a:t"))).strip()), paras[0])
    tpl = copy.deepcopy(tpl)
    if not tpl.findall(qn("a:r")):
        r = etree.SubElement(tpl, qn("a:r"))
        etree.SubElement(r, qn("a:t"))
        end = tpl.find(qn("a:endParaRPr"))
        if end is not None:
            tpl.remove(end)
            tpl.append(end)
    for p in paras:
        txBody.remove(p)
    if keep_first_empty:
        empty = copy.deepcopy(tpl)
        for r in empty.findall(qn("a:r")):
            empty.remove(r)
        txBody.append(empty)
    for line in lines:
        p = copy.deepcopy(tpl)
        runs = p.findall(qn("a:r"))
        for r in runs[1:]:
            p.remove(r)
        runs[0].find(qn("a:t")).text = line
        for h in list(p.iter(qn("a:hlinkClick"))):
            h.getparent().remove(h)
        for rp in p.iter(qn("a:rPr")):
            rp.attrib.pop("u", None)
        txBody.append(p)


def move(sh, x=None, y=None, w=None, h=None):
    """Position in inches. The default page is 10 x 5.625 in."""
    if x is not None: sh.left = Inches(x)
    if y is not None: sh.top = Inches(y)
    if w is not None: sh.width = Inches(w)
    if h is not None: sh.height = Inches(h)


def textbox(slide, x, y, w, h, paras, size=16, font=BODY, color=FG, bold=False, align=PP_ALIGN.LEFT,
            anchor=MSO_ANCHOR.TOP, space_after=6, name=None):
    """New text box. `paras` is a list of strings, or of [(text, overrides), ...] runs.

    Overrides: font, size, bold, color.
    """
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.05)
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(space_after)
        for text, ov in (para if isinstance(para, list) else [(para, {})]):
            r = p.add_run()
            r.text = text
            r.font.name = ov.get("font", font)
            r.font.size = Pt(ov.get("size", size))
            r.font.bold = ov.get("bold", bold)
            r.font.color.rgb = ov.get("color", color)
    return tb


def card(slide, x, y, w, h, outline=RED, dash=False):
    """Snipped-corner outline card, the shell's own card shape."""
    s = slide.shapes.add_shape(MSO_SHAPE.SNIP_1_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.background()
    s.line.color.rgb = outline
    s.line.width = Pt(0.75)
    if dash:
        s.line.dash_style = 7
    s.shadow.inherit = False
    return s


def row_table(slide, x, y, w, rows, first_col=1.1, row_h=0.32, head_size=8, body_size=12, label_size=11):
    """Borderless table with row rules only, sized for the dark theme. rows[0] is the header."""
    nrows, ncols = len(rows), len(rows[0])
    gf = slide.shapes.add_table(nrows, ncols, Inches(x), Inches(y), Inches(w), Inches(row_h * nrows))
    tbl = gf.table
    tblPr = tbl._tbl.tblPr
    tblPr.set("firstRow", "0")
    tblPr.set("bandRow", "0")
    style = tblPr.find(qn("a:tableStyleId"))
    if style is not None:
        tblPr.remove(style)
    tbl.columns[0].width = Inches(first_col)
    for j in range(1, ncols):
        tbl.columns[j].width = Inches((w - first_col) / (ncols - 1))
    for i in range(nrows):
        tbl.rows[i].height = Inches(row_h)
        for j in range(ncols):
            cell = tbl.cell(i, j)
            cell.margin_left = cell.margin_right = Inches(0.03)
            cell.margin_top = cell.margin_bottom = Inches(0.02)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT if j == 0 else PP_ALIGN.CENTER
            r = p.add_run()
            r.text = rows[i][j]
            r.font.name = HEAD if i == 0 else BODY
            r.font.size = Pt(head_size if i == 0 else (label_size if j == 0 else body_size))
            r.font.bold = i == 0 or j == 0
            r.font.color.rgb = MUTED if i == 0 else FG
            tcPr = cell._tc.get_or_add_tcPr()
            for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
                ln = etree.SubElement(tcPr, qn(tag), w="6350" if tag == "a:lnB" else "0")
                if tag == "a:lnB":
                    sf = etree.SubElement(ln, qn("a:solidFill"))
                    etree.SubElement(sf, qn("a:srgbClr"), val="A6A6A6" if i == 0 else "3A3A3A")
                else:
                    etree.SubElement(ln, qn("a:noFill"))
            etree.SubElement(tcPr, qn("a:noFill"))
    return tbl


# ---------- inspection ----------

def dump(path):
    """Print every slide's layout and shapes (id, kind, inches, text) to pick sources and ids."""
    prs = Presentation(path)
    for n, s in enumerate(prs.slides, 1):
        print(f"=== slide {n}  layout {s.slide_layout.name}")
        for sh in s.shapes:
            t = sh.text_frame.text[:50].replace("\n", " | ") if sh.has_text_frame else ""
            kind = "ph" if sh.is_placeholder else str(sh.shape_type).split(".")[-1].split(" ")[0].lower()
            print(f"  {sh.shape_id:>5} {kind:10} x={(sh.left or 0) / 914400:.2f} y={(sh.top or 0) / 914400:.2f} "
                  f"w={(sh.width or 0) / 914400:.2f} h={(sh.height or 0) / 914400:.2f}  {t!r}")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "dump":
        dump(sys.argv[2])
    else:
        print("usage: python deck_lib.py dump shell.pptx")
