# VTE prophylaxis card style

Version 1, created 2026-12-19 when the `vte-cards` repository was
bootstrapped. No reference image or earlier style guide existed, so this file
defines the house look for @VTE_PROPHYLAXIS until the owner replaces it with
a reference of their own. See `reference/README.md`.

The layout system follows the OncoDocAcademy card style, but the colour
family is deliberately different so VTE cards are recognisable at a glance in
a feed: deep burgundy/red accents instead of teal/amber.

## Canvas

- 1080 x 1350 px PNG (4:5), sRGB.
- Safe margin: 72 px on the left and right, 64 px at the top, 56 px at the
  bottom. No text or essential graphic inside the safe margin.
- Background: warm off-white `#FBF6F3`.
- Ink: near-black plum `#2B1220`.
- Primary accent: deep burgundy `#7F1D2D`.
- Secondary accent: muted rose `#C0566B`, used sparingly for one highlight
  or rule. Never use bright alarm red for routine content; reserve strong
  red emphasis for a genuine safety warning in the source.
- Muted text: `#6B5A63`.
- Panel fill: white `#FFFFFF` with a 2 px `#E8DAD6` border and 28 px radius.
- Bottom practice strip: burgundy `#7F1D2D` fill with white text.

## Typography

- Sans-serif throughout (Noto Sans, DejaVu Sans, or a metric-compatible
  equivalent available to the renderer).
- Eyebrow / kicker: 30-34 px, bold, letter-spaced, uppercase, burgundy.
- Title: 64-76 px, bold, line height 1.08, at most three lines. State the
  VTE decision or the single main finding; do not use a vague headline.
- Body: 38-44 px, regular, line height 1.25. Minimum rendered size 32 px.
- Numbers that carry the result: 54-72 px bold, in ink or burgundy, with the
  unit, denominator, and comparator immediately beside them.
- Source footer: 28-32 px muted text, at most two lines.

## Layout, top to bottom

1. Eyebrow: `VTE PROPHYLAXIS` plus the setting or population, for example
   `VTE PROPHYLAXIS - SURGICAL INPATIENTS`.
2. Title: one clear VTE decision or finding.
3. One short context line: population, setting, and source type, labelled
   honestly (for example guideline recommendation, expert consensus,
   abstract-only, or local guidance where that is what the source is).
4. Two to four takeaway panels or rows. Each takeaway is one claim. Put the
   effect size, interval, and comparator together; never show a percentage
   without its denominator or time point when the source gives one. Show
   bleeding/harm outcomes alongside benefit when the source reports them.
5. A bottom practice strip in burgundy with white text: what to do in
   practice, at the source's own strength of language (for example "we
   recommend" versus "we suggest" versus "consider").
6. Source footer: guideline body or authors, title/journal, year, and DOI
   and/or PMID in full where the source has them.

## Content rules

- Sources are restricted to CHEST, ASH, NICE, ACCP, ESAIC, CBAHI PC.26, or
  the SGH VTE form, opened in the same run as the card is written.
- Every number, claim, and interval comes from that source, digit for digit.
  Do not round a result into a stronger claim, and do not upgrade the
  strength of a recommendation.
- Label consensus, abstract-only, and local guidance (CBAHI PC.26, SGH VTE
  form) as what they are, on the card and in the caption. Local guidance
  must not be presented as international guideline evidence.
- No patient data, ever. No stock imagery of identifiable patients.
- Diagrams must be original and must not imply a mechanism or magnitude the
  source does not support. Prefer simple bars, timelines, and icons over
  decorative imagery.
- Colour is never the only encoding: pair it with a label, shape, or
  position. Check contrast at phone size, held in one hand, before
  committing; burgundy on off-white and white on burgundy must stay legible.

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

Media is normally hosted on Google Drive (see README, Media hosting), so use
`image_url` with a verified direct-download link. A repository-local
`image` (`cards/<id>.png`) may be used only if a binary commit route is
verified in that run. Use exactly one of `image` and `image_url`.
Caption maximum 1024 characters, no hashtags, only link is the source.
