import base64, json, os, sys, time, uuid, urllib.request, urllib.error
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify_refs import verify_caption

REPO = os.environ.get('GITHUB_REPOSITORY', 'OncoDocAcademy/vte-cards')
TOKEN = os.environ.get('GITHUB_TOKEN', '')
BOT = os.environ.get('TELEGRAM_BOT_TOKEN', '')
CHAT = os.environ.get('TELEGRAM_CHAT', '@VTE_PROPHYLAXIS')

data = json.load(open('posts.json'))
if isinstance(data, dict):
    posts = data.get('posts', [])
else:
    posts = data; data = {'channel': CHAT, 'posts': posts}

# Pick the earliest DUE unposted entry (owner-approved 2026-12-24), so an
# entry appended for an earlier empty slot is not blocked behind later-slotted
# entries. Optional "slot" is ISO 8601 with offset. Missing/unparseable/naive
# slot is due now (backward compatible), sorted first. Future slots are not
# due: if none is due, exit 0 so frequent cron runs are safe no-ops.
def _slot(p):
    raw = p.get('slot')
    if raw:
        try:
            dt = datetime.fromisoformat(str(raw).strip().replace('Z', '+00:00'))
        except ValueError:
            return None
        if dt.tzinfo is not None:
            return dt
    return None
_now = datetime.now(timezone.utc)
_pending = [(i, p) for i, p in enumerate(posts) if not p.get('posted')]
if not _pending:
    print('no pending card'); sys.exit(0)
_due = [( _slot(p) or datetime.min.replace(tzinfo=timezone.utc), i, p)
        for i, p in _pending if _slot(p) is None or _slot(p) <= _now]
if not _due:
    _next = min(_pending, key=lambda t: _slot(t[1]))
    print('next card not due yet:', _next[1].get('id'), 'slot', _next[1].get('slot')); sys.exit(0)
entry = min(_due, key=lambda t: (t[0], t[1]))[2]
print('picked', entry.get('id'))
if not BOT:
    print('TELEGRAM_BOT_TOKEN secret is missing'); sys.exit(1)

problems = verify_caption(entry.get('caption', ''))
if problems:
    print('Reference check failed for', entry.get('id'))
    for p in problems:
        print(' -', p)
    sys.exit(1)

if entry.get('image') and os.path.exists(entry['image']):
    data_bytes = open(entry['image'], 'rb').read()
else:
    url = entry.get('image_url')
    if not url:
        print('entry has no image and no image_url'); sys.exit(1)
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    data_bytes = urllib.request.urlopen(req, timeout=60).read()
print('image bytes', len(data_bytes))
if data_bytes[:8] != b'\x89PNG\r\n\x1a\n':
    print('downloaded content is not a PNG; first bytes:', data_bytes[:60]); sys.exit(1)

caption = entry.get('caption', '')
if len(caption) > 1024:
    print('caption too long for a Telegram photo message (max 1024 characters), got', len(caption)); sys.exit(1)

boundary = uuid.uuid4().hex
parts = []
def add(name, value):
    parts.append(('--' + boundary + '\r\n').encode())
    if isinstance(value, bytes):
        parts.append(('Content-Disposition: form-data; name="' + name + '"; filename="card.png"\r\n').encode()
                     + b'Content-Type: image/png\r\n\r\n' + value + b'\r\n')
    else:
        parts.append(('Content-Disposition: form-data; name="' + name + '"\r\n\r\n' + value + '\r\n').encode())
add('chat_id', CHAT)
add('caption', caption)
add('photo', data_bytes)
body = b''.join(parts) + ('--' + boundary + '--\r\n').encode()

req = urllib.request.Request('https://api.telegram.org/bot' + BOT + '/sendPhoto', data=body,
                             headers={'Content-Type': 'multipart/form-data; boundary=' + boundary})
try:
    resp = json.load(urllib.request.urlopen(req, timeout=120))
except urllib.error.HTTPError as e:
    print('telegram error', e.code, e.read().decode()[:500]); sys.exit(1)
print('telegram:', resp.get('ok'), resp.get('result', {}).get('message_id') if resp.get('ok') else resp)
if not resp.get('ok'):
    sys.exit(1)

entry['posted'] = True
entry['posted_at'] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
entry['message_id'] = resp['result'].get('message_id')

text = json.dumps(data, ensure_ascii=False, indent=1) + '\n'
info = json.load(urllib.request.urlopen(urllib.request.Request(
    'https://api.github.com/repos/' + REPO + '/contents/posts.json',
    headers={'Authorization': 'Bearer ' + TOKEN, 'Accept': 'application/vnd.github+json'})))
payload = json.dumps({'message': 'Mark card posted: ' + entry.get('id', ''),
                      'content': base64.b64encode(text.encode()).decode(), 'sha': info['sha']}).encode()
req = urllib.request.Request('https://api.github.com/repos/' + REPO + '/contents/posts.json', data=payload, method='PUT',
                             headers={'Authorization': 'Bearer ' + TOKEN, 'Accept': 'application/vnd.github+json',
                                      'Content-Type': 'application/json'})
print('state updated', json.load(urllib.request.urlopen(req)).get('commit', {}).get('sha', '')[:10])
