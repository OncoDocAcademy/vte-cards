"""Validate the VTE prophylaxis channel queues (posts.json, video-posts.json).

Checks duplicate ids, caption length, media field shape, and append-only
behaviour against the previous commit (only posted/posted_at/message_id may
change on existing entries). Run from the repository root.
"""
import json, subprocess, sys

ALLOWED_CHANGES = {'posted', 'posted_at', 'message_id'}
FILES = ['posts.json', 'video-posts.json']


def load_from_git(rev, path):
    try:
        out = subprocess.run(['git', 'show', f'{rev}:{path}'], capture_output=True, text=True, check=True).stdout
        return json.loads(out)
    except Exception:
        return None


def entries(doc):
    if doc is None:
        return None
    if isinstance(doc, dict):
        return doc.get('posts', [])
    return doc


errors = []

for path in FILES:
    try:
        new = json.load(open(path, encoding='utf-8'))
    except Exception as e:
        errors.append(f'{path}: not valid JSON ({e})')
        continue
    new_list = entries(new)
    if not isinstance(new_list, list):
        errors.append(f'{path}: posts is not a list')
        continue

    # per-entry field rules
    seen = set()
    for i, e in enumerate(new_list):
        if not isinstance(e, dict):
            errors.append(f'{path}[{i}]: entry is not an object')
            continue
        eid = e.get('id', f'index {i}')
        if e.get('id') in seen:
            errors.append(f'{path}: duplicate id {eid}')
        seen.add(e.get('id'))
        cap = e.get('caption', '')
        if len(cap) > 1024:
            errors.append(f'{path}: caption of {eid} is {len(cap)} characters (max 1024)')
        if path == 'video-posts.json':
            has_video = bool(e.get('video'))
            has_url = bool(e.get('video_url'))
            if has_video == has_url:
                errors.append(f'{path}: {eid} must have exactly one of video / video_url')
        else:
            has_image = bool(e.get('image'))
            has_image_url = bool(e.get('image_url'))
            if has_image == has_image_url:
                errors.append(f'{path}: {eid} must have exactly one of image / image_url')

    # append-only against the previous commit
    old = load_from_git('HEAD^', path)
    old_list = entries(old)
    if old_list is None:
        continue
    if len(new_list) < len(old_list):
        errors.append(f'{path}: entries were removed ({len(old_list)} -> {len(new_list)})')
        continue
    new_by_id = {e.get('id'): e for e in new_list if isinstance(e, dict)}
    old_ids = [e.get('id') for e in old_list]
    new_ids = [e.get('id') for e in new_list]
    if new_ids[:len(old_ids)] != old_ids:
        errors.append(f'{path}: prior entries were reordered or replaced; new entries may only be appended at the end')
    for oe in old_list:
        ne = new_by_id.get(oe.get('id'))
        if ne is None:
            errors.append(f'{path}: entry {oe.get("id")} was removed')
            continue
        for k, v in oe.items():
            if k in ALLOWED_CHANGES:
                continue
            if ne.get(k) != v:
                errors.append(f'{path}: entry {oe.get("id")} field {k} changed')

if errors:
    print('Queue validation failed:')
    for e in errors:
        print(' -', e)
    sys.exit(1)
print('Queues valid.')
