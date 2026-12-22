# VTE prophylaxis card: the single-page card style (version 4, 22 Dec 2026)

**Dated note, 2026-12-22 (version 4, single page 1440 x 2560):** Dr Ehab asked for shorter,
wider cards. The card is now one fixed page: **121.9 x 216.7 mm portrait (1440 x 2560 px at
300 dpi = 345.6 x 614.4 pt)**, one page per card, never two. This supersedes the tall book
page of version 3 (124.0 x 330.6 mm, 22 Dec 09:46), the 1440 px mobile book (version 2, 21
Dec) and its rev 3 legibility pass, and the old 1080 x 1350 burgundy sheet. The look of the
page is unchanged (white ground, burgundy accent kicker, navy title, big number band, one
light panel, footer citation and disclaimer): only the page is shorter and wider, so content
must be trimmed to fit the one page instead of flowing onto a second. Cards already posted
are not rebuilt unless asked. VTE cards keep their burgundy accent `#7F1D2D` so they stay
recognisable beside the oncology cards. First cards rebuilt in this style: vte-cards/
2026-12-20-vte-prophylaxis-ambulatory-khorana-mobile/ and oncology-cards/
2026-12-21-tls-risk-stratification-rasburicase-mobile/.

The look follows the "One Disease a Day" mobile book (the PDF Dr Ehab sent 21 Dec, saved at
inbox/2026-12-21/OneDiseaseADay-01-cardiology-2.pdf, pages 3-6): white page, small accent
uppercase kicker, large bold navy title with airy two-line leading, a big headline number in
its own band, a light panel with a numbered heading, bold lead-in words and a source line,
and a footer with the citation and disclaimer.

## Page

- **Width 121.9 mm, height 216.7 mm portrait = 345.6 x 614.4 pt = 1440 x 2560 px at 300 dpi.**
  One page per card. The PNG is exactly 1440 x 2560 px (the rasteriser can come back one
  pixel over; the build trims it to the exact size).
- **Margins:** 8 mm left and right (22.68 pt), giving a 105.9 mm text column (300.2 pt). Text
  inside a panel has 95.9 mm usable (272 pt): 5 mm (14.17 pt) panel padding each side. Top and
  bottom breathing room 8 mm (22.68 pt), plus a 17.8 pt footer band at the foot.
- **Background:** `#FFFFFF`. Nothing inside the margins except the footer rule across the
  text column.
- **One image per queue entry.** `posts.json` takes a single `image` or `image_url`; the card
  is one PNG, `card.png` (1440 x 2560 px). There is no second page and no `card-all.png`.

## Type

Two weights only — Liberation Sans Regular and Bold; no italics, no condensed or light faces.

| Element | Size | Weight | Colour | Leading |
|---|---|---|---|---|
| Kicker (uppercase, tracked +0.9 pt) | 11.0 pt | Bold | burgundy accent | 1.3 |
| Page title | 22 pt (range 20-24) | Bold | `#0D2B45` | 2.0x (44 pt) |
| Deck (optional, drop it first when space is short) | 11.5 pt | Regular | `#1A1A1A` | 1.45 |
| Headline stat number | 30 pt (range 27-33); hero up to 55 pt | Bold | burgundy accent | 1.02 |
| Stat unit | 15 pt (hero) / 11 pt | Bold | burgundy accent | same baseline |
| Stat claim line | 11.5 pt | Regular | `#0D2B45` | 1.45 |
| Panel heading | 14.5 pt | Bold | `#0D2B45` | 1.32 |
| Panel number | 11.5 pt | Bold | burgundy accent | with heading |
| Body | 11.0 pt minimum (never under 11.0 pt) | Regular | `#1A1A1A` | 1.45 |
| Bold lead-in inside body | 11.0 pt | Bold | `#1A1A1A` | 1.45 |
| Source credits / panel source line | 10.5 pt | Regular | `#5A6470` | 1.30 |
| Footer citation and disclaimer | 10.5 pt | Regular | `#5A6470` | 1.30 |
| Footer page number ("Page 1 of 1") | 10.0 pt | Regular | `#5A6470` | 1.30 |

- Line spacing 1.45 everywhere in running text; title leading ~2x (44 pt on 22 pt).
- Live type only, real font files, never text baked into a generated image.
- Font stack: `'Liberation Sans', 'Nimbus Sans', 'Noto Sans', sans-serif`. Where Liberation
  Sans is not installed, fontconfig resolves the first name to a metrically compatible face
  (this environment, 22 Dec 2026: Nimbus Sans, Regular + Bold only); the same SVG uses
  Liberation Sans on a host that has it.

## Colour

- Body `#1A1A1A` near-black; headings and title `#0D2B45` deep navy; source credits and
  footnotes `#5A6470` grey.
- Panels: white or `#F4F6F8`; the panel edge is **open** (fill only) — never a hairline border,
  never a shadow or gradient.
- One accent per specialty, dark enough for 4.5:1. VTE burgundy accent: `#7F1D2D` (oncology
  cards use clinical red `#B5121B`).
- **Hard contrast floor 4.5:1** between every text colour and the fill behind it. Measured for
  VTE: body 17.4 on white / 16.1 on panel; headings 14.5 / 13.4; source 6.0 / 5.6; burgundy
  accent 9.9 / 9.2. The build script checks the pairs and refuses to render below 4.5.

## Structure

- Single column, no side-by-side boxes.
- **Big stat block in its own band above the panel**, never beside or behind text. Use it only
  when one number decides the card; number 55 pt for the one hero stat, 30 pt for a normal stat.
- **Multi-line titles with ~2x line-height leading** (2 lines at 22 pt = 88 pt).
- **Flow content runs downward with arrows**: any sequence (pathway, stepwise decision) is laid
  vertically with a small downward accent arrow between steps. Never left-to-right.
- **Tables: maximum two columns**; anything wider is rewritten as labelled rows. Intervals are
  written as text ("RR 0.51 (0.34-0.67)").
- Top to bottom on the one page: kicker, title, optional deck, optional stat band, **one
  numbered panel** (heading row, rows with bold lead-ins, source line), footer. A second panel
  goes in only when both fit comfortably; otherwise trim rows from the first.
- **Footer on the one page**: the full citation and the disclaimer/caveats at 10.5 pt above the
  footer rule, "Page 1 of 1" at 10.0 pt bottom right.
- Every panel carries its own source line; the footer carries the full citation.

## Fitting the single page

- **The page is fixed: 345.6 x 614.4 pt (1440 x 2560 px).** There is no second page. When the
  content overflows, the build stops with the overflow in points and writes nothing.
- **Trim rows, never the type.** The fixes, in order: drop the deck; drop the least-deciding
  panel; shorten a panel's rows to the facts that decide the choice; shorten a row's wording
  (keep the grade, the dose, the interval and the words "consider" / "offer"); shorten the
  panel source line to one line; shorten the footer note's caveats to the ones that change how
  the claim is read.
- Never shrink body below 11.0 pt, source lines below 10.5 pt, or the footer below 10.5 / 10.0 pt.
  Never move text into the margin.
- Target sample: `vte-cards/2026-12-20-vte-prophylaxis-ambulatory-khorana-mobile/` (hero stat +
  one Khorana-score panel + footer).

## Content rules

- Sources are restricted to CHEST, ASH, NICE, ACCP, ESAIC, CBAHI PC.26, or the SGH VTE form, opened
  in the same run as the card is written.
- Every number, claim and interval comes from that source, digit for digit. Do not round a result
  into a stronger claim and do not upgrade the strength of a recommendation ("consider" stays
  "consider"; "offer" stays "offer").
- Bleeding or harm outcomes stay beside the benefit when the source reports them.
- Label consensus, abstract-only and local guidance (CBAHI PC.26, SGH VTE form) as what they are,
  on the card and in the caption. Local guidance is not presented as international guideline
  evidence.
- No patient data, ever. No stock imagery of identifiable patients.
- No tables wider than two columns; write intervals as text.
- Colour is never the only encoding: pair it with a label, shape or position. Check contrast at
  phone size before committing.
- If the content cannot fit one page without losing the claim or its strength, cut a row or
  split the topic into two cards on two days. Never shrink body text below 11.0 pt or the
  footer below 10.5/10.0 pt.

## Drawings and output files

- Drawings are generated **SVG**: shapes, rules and text only, no downloaded raster images.
- **One SVG per card** (`card.svg`) converted to a **vector PDF** — `cairosvg` where it is
  installed, WeasyPrint on the same SVG where it is not. Fonts embedded, text extractable.
- **One PDF per card** (`card.pdf`), exactly 345.6 x 614.4 pt.
- **PNG for the posting pipeline**: 300 dpi, exactly 1440 x 2560 px, `card.png`, rendered
  straight from the vector PDF, lossless, no resampling or JPEG step.
- Build with a script you keep: `build.py` + `cardkit.py` in the card folder, one function per
  panel type, citation and disclaimer as constants at the top.

## What stays true

Every printed number is in the source read that run; recommendation strength is the source's own;
the full citation with DOI/PMID is on the card where the source has them; the disclaimer is
printed and states that the card is **AI-generated, not medical advice**; the date verified is
printed; no patient identifiers. The verification gate in `template.md` is unchanged and still
runs before delivery.

## Queue entry

Append to `posts.json` only, never edit or reorder an existing entry:

```json
{
  "id": "YYYY-MM-DD-topic-slug",
  "caption": "Takeaways, full source, viewer questions, no hashtags.",
  "image_url": "https://drive.google.com/uc?id=<file-id>&export=download",
  "posted": false,
  "source": "muse"
}
```

Media is normally hosted on Google Drive (see README, Media hosting), so use `image_url` with a
verified direct-download link. A repository-local `image` (`cards/<id>.png`) may be used only if a
binary commit route is verified in that run. Use exactly one of `image` and `image_url`.
Caption maximum 1024 characters, no hashtags; the only links are the source and the links
footer below.

### Standard links footer

Append this footer line verbatim as the last line of every card and video caption, after a blank
line. Copy it character for character; do not reword or drop the link. It points to the OncoDoc
Academy links page, which lists all nine channels (Telegram, WhatsApp, Instagram, Facebook).

```
All links: https://oncodocacademy.github.io/
```

Every caption ends with this links footer; keep the whole caption within the platform limit — if it
exceeds 1024 characters, shorten the prose, never drop the footer. The footer is 44 characters (46
with the blank line before it), so the rest of the caption has about 978 characters. The links page
at https://oncodocacademy.github.io/ lists all nine channels.
