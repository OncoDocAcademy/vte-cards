# VTE prophylaxis card: the mobile-book style (version 2)

**Dated note, 2026-12-21 (rev 2 later same day):** canvas widened from 1080 to 1440 px at a 9:19.5
ratio after Dr Ehab asked to increase the width and remove the black side bars on a phone; type and
padding scaled to match. Version 2 replaces the 1080 x 1350 burgundy card. Dr Ehab said the cards
are not readable on a phone and asked for the "One Disease a Day" mobile-book look he sent
(inbox/2026-12-21/OneDiseaseADay-01-cardiology-2.pdf, pages 3-6). The layout, type sizes and panel
rules follow the oncology card style (OncoDocAcademy/oncology-cards, card-style.md version 2). VTE
cards keep their burgundy accent `#7F1D2D` so they stay recognisable beside the oncology cards.
First card built this way: the Khorana ambulatory-prophylaxis card sample
(2026-12-20-vte-prophylaxis-ambulatory-khorana-mobile/). Cards already posted are not rebuilt unless
asked.

**Dated note, 2026-12-22 (rev 3, legibility pass):** Dr Ehab said the first card's lettering looked
hazy ("Hazy writings not comfortable to eyes."). Changes: body text near-black `#111111` (was grey),
title and panel headings `#000000`, source lines darker `#374151` (was `#5C6572`), panel ground
`#F5F5F7` with no gradient and no shadow, body weight 500 (Noto Sans Medium; Nimbus Sans ships only
regular and bold, so weight 500 needs Noto Sans first in the font stack), line-height 1.45-1.5 for
body text, normal letter-spacing (no negative tracking), no condensed or light faces, and PNG export
rendered sharp at 1440 px with no resampling or JPEG step. Burgundy accent `#7F1D2D` unchanged.

## Canvas

- Portrait, 1440 px wide, sized to a phone screen: width/height about 9:19.5 (a 1440-wide card landed
  at 3080-3120 px tall before rev 3; with the rev 3 body line-height 1.45-1.5 a full card lands taller,
  about 3400-3800 px — height stays free, one column, and cut rows only if it drifts far past that).
  One tall image, white ground, filling the phone width with no side bars when the phone fits it. One
  image per queue entry: `posts.json` takes a single `image` or `image_url`, so do not plan a
  multi-image post.
- White ground `#FFFFFF`. Margins: 77 px left and right, 64 px top, 56 px bottom. Nothing inside the
  margins except the footer rule across the text column.
- Readable on a phone without zooming: body text 36 px at 1440 wide (never below 36 px), weight 500,
  line-height 1.45-1.5, letter-spacing normal; citation and disclaimer 38 px; panel source lines
  31 px `#374151`. If content does not fit the 9:19.5 canvas, cut to the deciding claims; do not
  shrink the type, and never switch to a condensed or light face.
- Sharp PNG export: render the vector page directly at 1440 px wide (device scale 1, no downscale or
  resize after render), save lossless PNG, never recompress via JPEG.

## Top to bottom

1. **Kicker**: burgundy `#7F1D2D`, bold, uppercase, letter-spaced, 30-33 px, one line:
   "VTE PROPHYLAXIS · AMBULATORY CANCER".
2. **Title**: bold black (`#000000`) sans-serif, 77-83 px, line-height 1.05-1.08, letter-spacing
   normal, two lines: the VTE decision or
   finding ("Ambulatory chemotherapy / prophylaxis at Khorana ≥2?").
3. **Deck**: 36 px `#111111`, line-height 1.45, source, population and evidence type ("Meta-analysis of 6 randomised trials ...
   Blood Adv 2020"); label guideline, consensus, abstract-only or local guidance honestly.
4. **Optional number panel**: pale rose `#F7ECEE`, 30 px radius, one large burgundy number
   (140-150 px) with a short unit, a bold dark-burgundy line carrying the claim with its interval or
   grade, and a grey source line.
5. **Numbered panels**: 2 to 4 `#F5F5F7` panels, 30 px radius, 30-38 px inner padding,
   24-28 px apart. Each has a red-burgundy number (41 px) + bold black `#000000` heading (47 px),
   letter-spacing normal, body 36 px weight 500, line-height 1.45-1.5, letter-spacing normal,
   `#111111`, with bold lead-ins ("Low:", "High risk:", "Major bleeding:"), 2-4 items, about 40-70 words, and
   a `#374151` 31 px source line at the foot ("NICE NG89 · Recommendation 1.6.2").
6. **Footer**: 2 px rule `#D9DCE1`, burgundy "SOURCE" label at 28 px, full citation at 38 px with
   DOI/PMID where the source has them, then disclaimer and caveats at 38 px ending with the date
   verified.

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
- No tables wider than three columns, no forest plots or whisker charts; write intervals as text.
- Colour is never the only encoding: pair it with a label, shape or position. Check contrast at
  phone size before committing.

## What stays true

Every printed number is in the source read that run; recommendation strength is the source's own;
the full citation with DOI/PMID is on the card where the source has them; the disclaimer and the
date verified are printed; no patient identifiers. The verification gate in `template.md` is
unchanged and still runs before delivery.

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
