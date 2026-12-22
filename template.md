# VTE prophylaxis card template (book-page edition)

Use with `card-style.md` (version 3, 22 Dec 2026: Dr Ehab's book-page spec). Page 124.0 x 330.6
mm portrait (351.5 x 937.1 pt), white ground, margins and colours as specified there (burgundy
accent `#7F1D2D`). Fill every field from the source opened for this card; delete a field rather
than inventing its contents.

## Fields

- Kicker: `VTE PROPHYLAXIS · <SETTING / POPULATION>` (11 pt bold uppercase, tracked, burgundy)
- Title (two lines, 22 pt bold, ~2x leading, `#0D2B45`): `<One VTE decision or the single main finding>`
- Deck (11.5 pt): `<Population / setting / source type. Label guideline recommendation,
  expert consensus, abstract-only, or local guidance (CBAHI PC.26 / SGH VTE form)
  as applicable.>`
- Optional stat band: `<The one number that decides the card>` (55 pt hero or 30 pt; its own band
  above the panels, never beside text) + `<claim with its interval or recommendation grade>` +
  source line.
- Panel 01: `<Heading>` (14.5 pt bold) + 2-4 bold lead-in items (11.0 pt, line-height 1.45) +
  `<source line>` (10.5 pt)
- Panel 02: `<Heading>` + 2-4 bold lead-in items + `<source line>`
- Panel 03 (optional): `<Heading>` + 2-4 bold lead-in items + `<source line>`
- Panel 04 (optional): `<Heading>` + 2-4 bold lead-in items + `<source line>`
- Footer (10.5 pt citation/disclaimer, 10.0 pt page number): `<Authors or guideline body>. <Title
  / journal>. <Year>. DOI: <doi>. PMID: <pmid>.` (omit identifiers the source does not have;
  never invent one), then the disclaimer (AI-generated, not medical advice) and caveats, then
  the date verified, then "Page N of M".

## Geometry

- Page 351.5 x 937.1 pt (124.0 x 330.6 mm); 8 mm (22.68 pt) side margins -> 108 mm column;
  panel padding 5 mm (14.17 pt) each side -> 98 mm usable text width.
- Kicker at the top inside the 8 mm top margin, one line.
- Title below the kicker, two lines at 22 pt bold, leading 44 pt (~2x).
- Deck below the title: 11.5 pt, line-height 1.45.
- Stat band (if used): full column width, `#F4F6F8`, fill only (open edge), padding 14.17 pt
  sides / 11 pt top and bottom, 9 pt below the deck and above the first panel.
- Panels: full column width, `#F4F6F8`, open edge, 9 pt apart, 14.17 pt side padding, 11 pt
  top/bottom padding. One column only; no side-by-side boxes.
- Panel heading: 11.5 pt burgundy number + 14.5 pt bold `#0D2B45` heading; body 11.0 pt,
  line-height 1.45, `#1A1A1A`, bold lead-ins; source line 10.5 pt `#5A6470`.
- Flow content runs downward with arrows (↓) between steps; tables maximum two columns, else
  labelled rows.
- Footer: 0.8 pt rule `#D5DAE0`, citation and disclaimer 10.5 pt on the final page, "Page N of M"
  10.0 pt bottom right on every page; bottom padding 8 mm. Check every PDF page is 351.5 x
  937.1 pt and the footer is complete.
- If the content does not fit one page, let it flow onto page 2 and print "Page N of M"
  continuously; or cut a panel or cut rows. Never shrink body text below 11.0 pt or the footer
  below 10.5 / 10.0 pt, and never move text into the margin.

## Build and files

- `build.py` generates SVG per page (`card.svg` or `card-p1.svg`, `card-p2.svg`, ...), converts
  it to vector PDF (`card.pdf`, cairosvg when installed, WeasyPrint on the same SVG otherwise —
  fonts embedded, text extractable), and renders the 300 dpi PNG preview (`card.png` = page 1,
  1465 x 3905 px; `card-p2.png`...; `card-all.png` when multi-page). Keep the script and
  `cardkit.py` in the card folder.
- The build checks the 4.5:1 contrast floor on every text/fill pair and refuses to render below it.

## Pre-commit checklist

- [ ] Topic not already queued or posted in `posts.json` or
      `video-posts.json`.
- [ ] Source opened this run and within the allowed set (CHEST, ASH, NICE,
      ACCP, ESAIC, CBAHI PC.26, SGH VTE form); every number checked digit
      for digit; recommendation strength not upgraded.
- [ ] Consensus / abstract-only / local guidance labelled honestly; no
      patient data.
- [ ] Page and type checked: every page 351.5 x 937.1 pt; body at least 11.0 pt;
      source 10.5 pt; footer 10.5 pt with page number 10.0 pt; title 20-24 pt; contrast
      4.5:1 passed; "Page N of M" correct; SVG/PDF vector, fonts embedded, text extractable.
- [ ] PNG is 1465 x 3905 px per page at 300 dpi, rendered straight from the PDF with no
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
