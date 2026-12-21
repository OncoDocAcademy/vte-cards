# VTE prophylaxis channel queues

Queues for the public Telegram channel **@VTE_PROPHYLAXIS**: short, source-verified
explainers on venous thromboembolism (VTE) prophylaxis decisions, posted by the
the posting worker scripts in this repository (`.github/scripts/`) from these queues.

## Posting schedule (Riyadh time)

- Videos post four times a day: **01:15, 07:15, 13:15 and 19:15**, one queued
  video per slot, first unposted entry first (`post-video.yml`).
- Cards post four times a day: **04:15, 10:15, 16:15 and 22:15**, first
  unposted entry first (`post-card.yml`).
- The posting worker scripts are in `.github/scripts/`; the GitHub Actions
  workflow files that schedule them are added by the channel owner (the
  connected GitHub App cannot write workflow files). The worker reads the
  bot token from the `TELEGRAM_BOT_TOKEN` repository secret; the token
  value is never committed here. The bot must be an administrator of
  @VTE_PROPHYLAXIS with permission to post messages. Writers only append
  queue entries; they never post to Telegram themselves.
- An empty queue is a clean no-op: the worker exits successfully without
  posting. After a successful post it marks the entry `posted`, `posted_at`,
  and `message_id` and commits that state back.

## Queue files

Both queues are JSON arrays, **append-only**: new entries go at the END, and
existing entries are never reordered, deleted, or edited. The only fields that
may change on an existing entry are `posted`, `posted_at`, and `message_id`,
set by the posting worker. `.github/scripts/validate_queues.py` enforces this
against the previous commit, plus duplicate-id, caption-length, and
media-field checks.

### `video-posts.json` — videos (main task)

```json
{
  "id": "YYYY-MM-DD-topic-slug",
  "caption": "Takeaways, full source, viewer questions.",
  "video_url": "https://drive.google.com/uc?id=<file-id>&export=download",
  "posted": false
}
```

- Exactly one of `video` (`videos/<id>.mp4`, a file in this repository) or
  `video_url` (a verified direct-download link).
- Video spec: vertical 9:16 H.264 MP4, 2-3 minutes, spoken narration with
  captions, one VTE decision per video.
- Keep at least one unposted video pending; submit at most one video per
  6 hours.
- Commit message: `Add video <id> (muse)`.

### `posts.json` — cards (secondary)

```json
{
  "id": "YYYY-MM-DD-topic-slug",
  "caption": "Takeaways, full source, viewer questions.",
  "image_url": "https://drive.google.com/uc?id=<file-id>&export=download",
  "posted": false,
  "source": "muse"
}
```

- Exactly one of `image` (`cards/<id>.png`, a file in this repository) or
  `image_url` (a verified direct-download link).
- Card spec: 1440 px wide, about 9:19.5, mobile-book PNG built to `card-style.md` (version 2) / `template.md`.
- Add a card only when fewer than 4 unposted cards are waiting.
- Commit message: `Add card <id> (muse)`.

## Media hosting

Binary MP4/PNG files are hosted on Google Drive, in a folder shared
anyone-with-the-link as reader, because binary commits are not available
through the writer's GitHub connector (text only). Queue entries therefore
normally use `video_url` / `image_url` with the direct-download link Drive
returns. Before committing an entry, the writer verifies that the link
downloads the expected media bytes unauthenticated (not a sign-in or preview
page) and that the size matches the local file. The Drive folder link itself
is not published. A repository-local `video` / `image` path may be used only
if a binary commit route is verified in that run and the committed file reads
back byte-identical.

## Caption rules

- Maximum 1024 characters for cards and videos (Telegram's caption limit).
  `.github/scripts/validate_queues.py` refuses any queue entry over 1024, and
  both `post_next.py` and `post_next_video.py` exit without posting an
  over-long caption. Nothing truncates a caption.
- Two or three takeaways, then the full source, then one to three questions
  for the viewer.
- No hashtags. The only links in the caption are the source and the standard
  links footer below.
- Every caption ends with the standard links footer below, appended verbatim
  as the last lines after a blank line. Copy it character for character; do
  not reword, reorder, shorten or drop a link. The footer is 424 characters
  (426 with the blank line before it), so the rest of the caption has about
  598 characters.

```
Follow OncoDoc:
Telegram: https://t.me/OncoDoc_Academy · https://t.me/VTE_PROPHYLAXIS · https://t.me/Jobs_adds
WhatsApp: https://whatsapp.com/channel/0029Vb96eYy90x2uva4hAB37 · https://whatsapp.com/channel/0029Vb9zzDzGE56uGMzBiW29
Instagram: https://www.instagram.com/oncodocacademy/ · https://www.instagram.com/notice_it_early/
Facebook: https://www.facebook.com/1520984031100125 · https://www.facebook.com/1491948057335710
```

Every caption ends with the standard links footer (the block above); keep the whole caption within
the platform limit — if it exceeds 1024 characters, shorten the prose, never the footer.

## Sources and accuracy

- Every number and recommendation must come from a source opened in the same
  run, restricted to: **CHEST, ASH, NICE, ACCP, ESAIC, CBAHI PC.26, or the
  SGH VTE form**.
- Use the authors' own strength of language; do not strengthen a
  recommendation. Label consensus, abstract-only, and local guidance as what
  they are, on the media and in the caption.
- Check both queues before writing: never repeat a topic already queued or
  posted.
- If a source cannot be verified, skip the item rather than guessing.
- No patient data, ever.
- Do not commit in the same minute as another commit to this repository.

## Files

- `video-posts.json` — video queue; `posts.json` — card queue.
- `card-style.md` — VTE card house style, version 2 (mobile book, 1440 px); `template.md` — fill-in template.
- `reference/README.md` — note on the (absent) original style reference.
- `.github/scripts/validate_queues.py` — queue shape and append-only checks.
- `cards/` and `videos/` — repository-local media, if a binary route is ever
  verified (see Media hosting).
