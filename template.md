# VTE prophylaxis card template (single-page edition)

Use with `card-style.md` (version 4, 22 Dec 2026: the single-page spec, 1440 x 2560 px). Page
121.9 x 216.7 mm portrait (345.6 x 614.4 pt), white ground, margins and colours as specified
there (burgundy accent `#7F1D2D`). Fill every field from the source opened for this card;
delete a field rather than inventing its contents. The card is **one page**; content that does
not fit is trimmed (rows first, never the type).

## Fields

- Kicker: `VTE PROPHYLAXIS · <SETTING / POPULATION>` (11 pt bold uppercase, tracked, burgundy)
- Title (two lines, 22 pt bold, ~2x leading, `#0D2B45`): `<One VTE decision or the single main finding>`
- Deck (11.5 pt; drop it first when the page is tight): `<Population / setting / source type.
  Label guideline recommendation, expert consensus, abstract-only, or local guidance
  (CBAHI PC.26 / SGH VTE form) as applicable.>`
- Optional stat band: `<The one number that decides the card>` (55 pt hero or 30 pt; its own band
  above the panel, never beside text) + `<claim with its interval or recommendation grade>` +
  source line.
- Panel 01: `<Heading>` (14.5 pt bold) + bold lead-in items (11.0 pt, line-height 1.45) +
  `<source line>` (10.5 pt, keep it to one line)
- Panel 02 (only if both fit): `<Heading>` + bold lead-in items + `<source line>`
- Footer (10.5 pt citation/disclaimer, 10.0 pt page number): `<Authors or guideline body>. <Title
  / journal>. <Year>. DOI: <doi>. PMID: <pmid>.` (omit identifiers the source does not have;
  never invent one), then the disclaimer (AI-generated, not medical advice) and caveats, then
  the date verified, then "Page 1 of 1".

## Geometry

- Page 345.6 x 614.4 pt (121.9 x 216.7 mm) = 1440 x 2560 px at 300 dpi; one page per card;
  8 mm (22.68 pt) side margins -> 105.9 mm column; panel padding 5 mm (14.17 pt) each side ->
  95.9 mm usable text width.
- Kicker at the top inside the 8 mm top margin, one line.
- Title below the kicker, two lines at 22 pt bold, leading 44 pt (~2x).
- Deck below the title: 11.5 pt, line-height 1.45.
- Stat band (if used): full column width, `#F4F6F8`, fill only (open edge), padding 14.17 pt
  sides / 11 pt top and bottom, 9 pt below the deck and above the panel.
- Panel: full column width, `#F4F6F8`, open edge, 14.17 pt side padding, 11 pt top/bottom
  padding. One column only; no side-by-side boxes.
- Panel heading: 11.5 pt burgundy number + 14.5 pt bold `#0D2B45` heading; body 11.0 pt,
  line-height 1.45, `#1A1A1A`, bold lead-ins; source line 10.5 pt `#5A6470`.
- Flow content runs downward with arrows (↓) between steps; tables maximum two columns, else
  labelled rows.
- Footer: 0.8 pt rule `#D5DAE0`, citation and disclaimer 10.5 pt above the rule, "Page 1 of 1"
  10.0 pt bottom right; bottom padding 8 mm. Check the PDF is 1 page of 345.6 x 614.4 pt and
  the footer is complete.
- If the content does not fit, drop the deck, trim rows, shorten wording (keep the grade and
  the source's own strength), shorten the source line, shorten the footer caveats. Never
  shrink body text below 11.0 pt or the footer below 10.5 / 10.0 pt, and never move text into
  the margin.

## Build and files

- `build.py` generates one SVG (`card.svg`), converts it to a vector PDF (`card.pdf`, cairosvg
  when installed, WeasyPrint on the same SVG otherwise — fonts embedded, text extractable), and
  renders the 300 dpi PNG preview (`card.png`, exactly 1440 x 2560 px; trim the one-pixel
  rasteriser overhang). Keep the script and `cardkit.py` in the card folder.
- The build checks the 4.5:1 contrast floor on every text/fill pair and refuses to render below it;
  it stops and reports the overflow in points when the content does not fit the one page.
- There are no `card-p1.svg`, `card-p2.*` or `card-all.png` files: one page, one PNG.

## Pre-commit checklist

- [ ] Topic not already queued or posted in `posts.json` or
      `video-posts.json`.
- [ ] Source opened this run and within the allowed set (CHEST, ASH, NICE,
      ACCP, ESAIC, CBAHI PC.26, SGH VTE form); every number checked digit
      for digit; recommendation strength not upgraded.
- [ ] Consensus / abstract-only / local guidance labelled honestly; no
      patient data.
- [ ] Page and type checked: one page 345.6 x 614.4 pt; body at least 11.0 pt;
      source 10.5 pt; footer 10.5 pt with page number 10.0 pt; title 20-24 pt; contrast
      4.5:1 passed; "Page 1 of 1" correct; SVG/PDF vector, fonts embedded, text extractable.
- [ ] PNG is exactly 1440 x 2560 px at 300 dpi, rendered straight from the PDF with no
      resampling or JPEG step; render checked for clipping.
- [ ] Media hosted on Drive; direct-download link verified to return the
      PNG bytes unauthenticated, size matching the local file.
- [ ] Caption is at most 1024 characters, has no hashtags, its only links are the source and the links footer (below), and it ends with that footer line verbatim.
- [ ] Entry appended at the end of `posts.json` with `posted: false` and
      `source: "muse"`, using exactly one of `image` / `image_url`.
- [ ] Commit is at least 45 minutes clear of the next posting slot and not
      in the same minute as another commit to this repository.
- [ ] Queue validation passes and the committed entry reads back correctly.

## Caption and standard links footer

Append this footer line verbatim as the last line of every card and video caption, after a blank
line. Copy it character for character; do not reword or drop the link.

```
All links: https://oncodocacademy.github.io/
```

Every caption ends with this links footer; keep the whole caption within the platform limit — if it
exceeds 1024 characters, shorten the prose, never drop the footer. The footer is 44 characters (46
with the blank line before it), so the takeaways, source and questions must fit in about 978
characters. The links page at https://oncodocacademy.github.io/ lists all nine channels.
