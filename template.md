# VTE prophylaxis card template

Use with `card-style.md`. Canvas 1080 x 1350 px, margins and colours as
specified there (burgundy family). Fill every field from the source opened
for this card; delete a field rather than inventing its contents.

## Fields

- Eyebrow: `VTE PROPHYLAXIS - <SETTING / POPULATION>`
- Title (max 3 lines, 64-76 px bold):
  `<One VTE decision or the single main finding>`
- Context line (38-42 px):
  `<Population / setting / source type. Label guideline recommendation,
  expert consensus, abstract-only, or local guidance (CBAHI PC.26 / SGH VTE
  form) as applicable.>`
- Takeaway 1: `<Claim> - <effect size, interval, comparator, time point>`
- Takeaway 2: `<Claim> - <effect size, interval, comparator, time point>`
- Takeaway 3 (optional): `<Bleeding / harm outcome, or limitation>`
- Takeaway 4 (optional): `<Claim, harm, or limitation>`
- Practice strip (burgundy, white text, max 2 lines):
  `<What to do in practice, at the source's own strength of language>`
- Source footer (28-32 px, max 2 lines):
  `<Guideline body or authors>. <Title / journal>. <Year>. DOI: <doi>.
  PMID: <pmid>.` (omit identifiers the source does not have; never invent
  one)

## Geometry

- Eyebrow baseline near y=110.
- Title block starts near y=150; allow up to 250 px.
- Context line below the title with 28 px clearance.
- Takeaway panels: full width inside the 72 px margins, 24 px gaps, at
  least 28 px internal padding. Two panels may sit side by side only if each
  stays at least 430 px wide and body text stays at or above 36 px.
- Practice strip: full width inside the margins, at least 120 px tall,
  32 px clearance from the panel above it.
- Source footer: bottom-aligned inside the 56 px bottom margin.
- If the content does not fit at the minimum sizes, cut a takeaway. Never
  shrink body text below 32 px or move text into the safe margin.

## Pre-commit checklist

- [ ] Topic not already queued or posted in `posts.json` or
      `video-posts.json`.
- [ ] Source opened this run and within the allowed set (CHEST, ASH, NICE,
      ACCP, ESAIC, CBAHI PC.26, SGH VTE form); every number checked digit
      for digit; recommendation strength not upgraded.
- [ ] Consensus / abstract-only / local guidance labelled honestly; no
      patient data.
- [ ] PNG is exactly 1080 x 1350 and readable at phone size.
- [ ] Media hosted on Drive; direct-download link verified to return the
      PNG bytes unauthenticated, size matching the local file.
- [ ] Caption is at most 1024 characters, has no hashtags, and its only
      link is the source.
- [ ] Entry appended at the end of `posts.json` with `posted: false` and
      `source: "muse"`, using exactly one of `image` / `image_url`.
- [ ] Commit is at least 45 minutes clear of the next posting slot and not
      in the same minute as another commit to this repository.
- [ ] Queue validation passes and the committed entry reads back correctly.
