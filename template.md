# VTE prophylaxis card template (mobile-book edition)

Use with `card-style.md` (version 2, 2026-12-21). Canvas 1080 px wide, height free,
white ground, margins and colours as specified there (burgundy accent). Fill every
field from the source opened for this card; delete a field rather than inventing
its contents.

## Fields

- Kicker: `VTE PROPHYLAXIS · <SETTING / POPULATION>`
- Title (two lines, 72-78 px bold): `<One VTE decision or the single main finding>`
- Deck (34 px): `<Population / setting / source type. Label guideline recommendation,
  expert consensus, abstract-only, or local guidance (CBAHI PC.26 / SGH VTE form)
  as applicable.>`
- Optional number panel: `<The one number that decides the card>` + `<claim with its
  interval or recommendation grade>` + source line.
- Panel 01: `<Heading>` + 2-4 bold lead-in items + `<source line>`
- Panel 02: `<Heading>` + 2-4 bold lead-in items + `<source line>`
- Panel 03 (optional): `<Heading>` + 2-4 bold lead-in items + `<source line>`
- Panel 04 (optional): `<Heading>` + 2-4 bold lead-in items + `<source line>`
- Footer (36 px minimum): `<Authors or guideline body>. <Title / journal>. <Year>.
  DOI: <doi>. PMID: <pmid>.` (omit identifiers the source does not have; never invent
  one), then the disclaimer and caveats, then the date verified.

## Geometry

- Kicker at the top inside the 60 px top margin, one line.
- Title starts 20 px below the kicker; allow two lines at 72 px.
- Deck below the title with 16 px clearance; two lines at 34 px.
- Number panel (if used): full width inside the 72 px margins, 28 px internal padding.
- Panels: full width inside the 72 px margins, 22 px apart, 28 px internal padding,
  28 px radius. One column only; no side-by-side boxes.
- Panel heading: 38 px burgundy number + 44 px bold black title; body 34 px,
  line-height 1.33; source line 29 px grey.
- Footer: 2 px rule, then "SOURCE", citation and disclaimer at 36 px; bottom padding
  52 px. Check the PDF is one page and the footer is complete.
- If the content does not fit: cut a panel or cut rows. Never shrink body text below
  34 px or the citation and disclaimer below 36 px, and never move text into the margin.

## Pre-commit checklist

- [ ] Topic not already queued or posted in `posts.json` or
      `video-posts.json`.
- [ ] Source opened this run and within the allowed set (CHEST, ASH, NICE,
      ACCP, ESAIC, CBAHI PC.26, SGH VTE form); every number checked digit
      for digit; recommendation strength not upgraded.
- [ ] Consensus / abstract-only / local guidance labelled honestly; no
      patient data.
- [ ] PNG is 1080 px wide, readable at phone size, body at least 34 px and
      citation/disclaimer at least 36 px; render checked for clipping.
- [ ] Media hosted on Drive; direct-download link verified to return the
      PNG bytes unauthenticated, size matching the local file.
- [ ] Caption is at most 1024 characters, has no hashtags, and its only
      link is the source.
- [ ] Entry appended at the end of `posts.json` with `posted: false` and
      `source: "muse"`, using exactly one of `image` / `image_url`.
- [ ] Commit is at least 45 minutes clear of the next posting slot and not
      in the same minute as another commit to this repository.
- [ ] Queue validation passes and the committed entry reads back correctly.
