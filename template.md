# VTE prophylaxis card template (mobile-book edition)

Use with `card-style.md` (version 2, rev 2, 2026-12-21). Canvas 1440 px wide at about 9:19.5,
height free, white ground, margins and colours as specified there (burgundy accent). Fill every
field from the source opened for this card; delete a field rather than inventing
its contents.

## Fields

- Kicker: `VTE PROPHYLAXIS · <SETTING / POPULATION>`
- Title (two lines, 77-83 px bold): `<One VTE decision or the single main finding>`
- Deck (36 px): `<Population / setting / source type. Label guideline recommendation,
  expert consensus, abstract-only, or local guidance (CBAHI PC.26 / SGH VTE form)
  as applicable.>`
- Optional number panel: `<The one number that decides the card>` + `<claim with its
  interval or recommendation grade>` + source line.
- Panel 01: `<Heading>` + 2-4 bold lead-in items + `<source line>`
- Panel 02: `<Heading>` + 2-4 bold lead-in items + `<source line>`
- Panel 03 (optional): `<Heading>` + 2-4 bold lead-in items + `<source line>`
- Panel 04 (optional): `<Heading>` + 2-4 bold lead-in items + `<source line>`
- Footer (38 px minimum): `<Authors or guideline body>. <Title / journal>. <Year>.
  DOI: <doi>. PMID: <pmid>.` (omit identifiers the source does not have; never invent
  one), then the disclaimer and caveats, then the date verified.

## Geometry

- Kicker at the top inside the 64 px top margin, one line.
- Title starts 20 px below the kicker; allow two lines at 77-83 px.
- Deck below the title with 16 px clearance; two lines at 36 px.
- Number panel (if used): full width inside the 77 px margins, 30 px radius, 30-38 px internal padding.
- Panels: full width inside the 77 px margins, 24-28 px apart, 30-38 px internal padding,
  30 px radius. One column only; no side-by-side boxes.
- Panel heading: 41 px burgundy number + 47 px bold black title; body 36 px,
  line-height 1.33; source line 31 px grey.
- Footer: 2 px rule, then "SOURCE", citation and disclaimer at 38 px; bottom padding
  56 px. Check the PDF is one page and the footer is complete.
- If the content does not fit: cut a panel or cut rows. Never shrink body text below
  36 px or the citation and disclaimer below 38 px, and never move text into the margin.

## Pre-commit checklist

- [ ] Topic not already queued or posted in `posts.json` or
      `video-posts.json`.
- [ ] Source opened this run and within the allowed set (CHEST, ASH, NICE,
      ACCP, ESAIC, CBAHI PC.26, SGH VTE form); every number checked digit
      for digit; recommendation strength not upgraded.
- [ ] Consensus / abstract-only / local guidance labelled honestly; no
      patient data.
- [ ] PNG is 1440 px wide, readable at phone size, body at least 36 px and
      citation/disclaimer at least 38 px; render checked for clipping.
- [ ] Media hosted on Drive; direct-download link verified to return the
      PNG bytes unauthenticated, size matching the local file.
- [ ] Caption is at most 1024 characters, has no hashtags, its only links are the source and the standard links footer (below), and it ends with that footer block verbatim.
- [ ] Entry appended at the end of `posts.json` with `posted: false` and
      `source: "muse"`, using exactly one of `image` / `image_url`.
- [ ] Commit is at least 45 minutes clear of the next posting slot and not
      in the same minute as another commit to this repository.
- [ ] Queue validation passes and the committed entry reads back correctly.

## Caption and standard links footer

Append this footer block verbatim as the last lines of every card and video caption, after a blank
line. Copy it character for character; do not reword, reorder, shorten or drop a link.

```
Follow OncoDoc:
Telegram: https://t.me/OncoDoc_Academy · https://t.me/VTE_PROPHYLAXIS · https://t.me/Jobs_adds
WhatsApp: https://whatsapp.com/channel/0029Vb96eYy90x2uva4hAB37 · https://whatsapp.com/channel/0029Vb9zzDzGE56uGMzBiW29
Instagram: https://www.instagram.com/oncodocacademy/ · https://www.instagram.com/notice_it_early/
Facebook: https://www.facebook.com/1520984031100125 · https://www.facebook.com/1491948057335710
```

Every caption ends with the standard links footer (the block above); keep the whole caption within
the platform limit — if it exceeds 1024 characters, shorten the prose, never the footer. The footer
is 424 characters (426 with the blank line before it), so the takeaways, source and questions must
fit in about 598 characters.
