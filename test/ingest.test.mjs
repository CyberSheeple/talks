import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { extractPdfPages } from "../scripts/lib/slides.mjs";
import { talkPath, isPinnedSlides } from "../scripts/lib/index.mjs";
import { parseSlideMarkdown } from "../scripts/lib/slides.mjs";
import { join } from "node:path";

test("example PDF extracts per-slide text", async () => {
  const pages = await extractPdfPages(join(talkPath("2026-09-01-how-to-add-a-talk"), "slides.pdf"));
  assert.ok(pages.length >= 5, `expected 5+ pages, got ${pages.length}`);
  const blob = pages.map((p) => p.text).join("\n");
  assert.match(blob, /Google Slides/i);
  assert.match(blob, /slides\.md/);
  const md = await readFile(join(talkPath("2026-09-01-how-to-add-a-talk"), "slides.md"), "utf8");
  assert.match(md, /## Slide 1/);
  assert.match(md, /## Slide 5/);
});

test("a slides.md starting with <!-- keep --> is pinned and still parses", () => {
  const md = "<!-- keep -->\n\n## Slide 1\n\n```text\n  /\\_/\\\n```\n\n## Slide 2\n\nhello\n";
  assert.equal(isPinnedSlides(md), true);
  assert.equal(isPinnedSlides("## Slide 1\n\nhello\n"), false);
  assert.equal(isPinnedSlides(null), false);
  const slides = parseSlideMarkdown(md);
  assert.equal(slides.length, 2);
  assert.equal(slides[1].text, "hello");
});
