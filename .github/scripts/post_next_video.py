import base64, json, os, sys, time, uuid, urllib.request, urllib.error
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify_refs import verify_caption

REPO = os.environ.get('GITHUB_REPOSITORY', 'OncoDocAcademy/vte-cards')
TOKEN = os.environ.get('GITHUB_TOKEN', '')
BOT = os.environ.get('TELEGRAM_BOT_TOKEN', '')
CHAT = os.environ.get('TELEGRAM_CHAT', '@VTE_PROPHYLAXIS')
QUEUE = 'video-posts.json'

data = json.load(open(QUEUE))
if isinstance(data, dict):
    posts = data.get('posts', [])
else:
    posts = data; data = {'channel': CHAT, 'posts': posts}
# Queue order is file order: first entry not posted.
# Optional "slot" is an ISO 8601 date-time with offset, e.g. 2026-12-21T19:15:00+03:00.
# A missing or unparseable slot is due now (backward compatible). A future slot is
# not due yet: exit 0 without sending, so the frequent cron runs are safe no-ops.
entry = next((p for p in posts if not p.get('posted')), None)
if not entry:
    print('no pending video'); sys.exit(0)
raw_slot = entry.get('slot')
if raw_slot:
    try:
        slot = datetime.fromisoformat(str(raw_slot).strip().replace('Z', '+00:00'))
    except ValueError:
        slot = None
    if slot is not None and slot.tzinfo is not None and slot > datetime.now(timezone.utc):
        print('next video not due yet:', entry.get('id'), 'slot', raw_slot); sys.exit(0)
print('picked', entry.get('id'))
if not BOT:
    print('TELEGRAM_BOT_TOKEN secret is missing'); sys.exit(1)

problems = verify_caption(entry.get('caption', ''))
if problems:
    print('Reference check failed for', entry.get('id'))
    for p in problems:
        print(' -', p)
    sys.exit(1)

if entry.get('video') and os.path.exists(entry['video']):
    data_bytes = open(entry['video'], 'rb').read()
else:
    url = entry.get('video_url')
    if not url:
        print('entry has no video and no video_url'); sys.exit(1)
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    data_bytes = urllib.request.urlopen(req, timeout=120).read()
print('video bytes', len(data_bytes))
if b'ftyp' not in data_bytes[:64]:
    print('downloaded content does not look like an MP4; first bytes:', data_bytes[:60]); sys.exit(1)

caption = entry.get('caption', '')
if len(caption) > 1024:
    print('caption too long for a Telegram video message (max 1024 characters), got', len(caption)); sys.exit(1)

boundary = uuid.uuid4().hex
parts = []
def add(name, value):
    parts.append(('--' + boundary + '\r\n').encode())
    if isinstance(value, bytes):
        parts.append(('Content-Disposition: form-data; name="' + name + '"; filename="video.mp4"\r\n').encode()
                     + b'Content-Type: video/mp4\r\n\r\n' + value + b'\r\n')
    else:
        parts.append(('Content-Disposition: form-data; name="' + name + '"\r\n\r\n' + value + '\r\n').encode())
add('chat_id', CHAT)
add('caption', caption)
add('video', data_bytes)
body = b''.join(parts) + ('--' + boundary + '--\r\n').encode()

req = urllib.request.Request('https://api.telegram.org/bot' + BOT + '/sendVideo', data=body,
                             headers={'Content-Type': 'multipart/form-data; boundary=' + boundary})
try:
    resp = json.load(urllib.request.urlopen(req, timeout=180))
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
    'https://api.github.com/repos/' + REPO + '/contents/' + QUEUE,
    headers={'Authorization': 'Bearer ' + TOKEN, 'Accept': 'application/vnd.github+json'})))
payload = json.dumps({'message': 'Mark video posted: ' + entry.get('id', ''),
                      'content': base64.b64encode(text.encode()).decode(), 'sha': info['sha']}).encode()
req = urllib.request.Request('https://api.github.com/repos/' + REPO + '/contents/' + QUEUE, data=payload, method='PUT',
                             headers={'Authorization': 'Bearer ' + TOKEN, 'Accept': 'application/vnd.github+json',
                                      'Content-Type': 'application/json'})
print('state updated', json.load(urllib.request.urlopen(req)).get('commit', {}).get('sha', '')[:10])
