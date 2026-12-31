#!/usr/bin/env python3
"""Stage 11 sweep — review every video live 7+ days (run after EVERY upload).

Usage: python3 review_analytics.py [--days=90]
Prints: per-video table (views, views/day, retention %, avg duration, subs),
traffic sources, top YouTube search terms, countries, and channel subs net.
Thumbnail CTR is Studio-only; it is never available here.
"""
import json, sys, datetime as dt, requests

DAYS = int(next((a.split('=')[1] for a in sys.argv if a.startswith('--days=')), 90))
t = json.load(open('/home/user/ClaudeCode/token.json'))
tok = requests.post('https://oauth2.googleapis.com/token', data=dict(
    client_id=t['client_id'], client_secret=t['client_secret'],
    refresh_token=t['youtube_refresh_token'], grant_type='refresh_token')).json()['access_token']
H = {'Authorization': 'Bearer ' + tok}
B = 'https://www.googleapis.com/youtube/v3/'
A = 'https://youtubeanalytics.googleapis.com/v2/reports'

ch = requests.get(B + 'channels', params={'part': 'snippet,contentDetails,statistics', 'mine': 'true'}, headers=H).json()['items'][0]
assert ch['snippet']['title'] == 'Monkey See Money', ch['snippet']['title']
up = ch['contentDetails']['relatedPlaylists']['uploads']
ids, pt = [], None
while True:
    r = requests.get(B + 'playlistItems', params={'part': 'contentDetails', 'playlistId': up, 'maxResults': 50,
                                                  **({'pageToken': pt} if pt else {})}, headers=H).json()
    ids += [i['contentDetails']['videoId'] for i in r['items']]
    pt = r.get('nextPageToken')
    if not pt:
        break
vids = {}
for i in range(0, len(ids), 50):
    for v in requests.get(B + 'videos', params={'part': 'snippet,statistics,contentDetails,status',
                                                'id': ','.join(ids[i:i + 50])}, headers=H).json()['items']:
        vids[v['id']] = v

now = dt.datetime.now(dt.timezone.utc)
end = now.date().isoformat()
start = (now.date() - dt.timedelta(days=DAYS)).isoformat()


def report(**p):
    r = requests.get(A, params={'ids': 'channel==MINE', 'startDate': start, 'endDate': end, **p}, headers=H).json()
    if 'error' in r:
        print('  analytics error:', r['error'].get('message'))
        return []
    return r.get('rows', [])


ana = {r[0]: r[1:] for r in report(dimensions='video', metrics='views,averageViewPercentage,averageViewDuration,subscribersGained',
                                   sort='-views', maxResults=200)}

def secs(d):
    import re
    m = re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', d)
    h, mi, s = (int(x or 0) for x in m.groups())
    return h * 3600 + mi * 60 + s

rows = []
for vid, v in vids.items():
    if v['status']['privacyStatus'] != 'public':
        continue
    pub = dt.datetime.fromisoformat(v['snippet']['publishedAt'].replace('Z', '+00:00'))
    age = (now - pub).days
    if age < 7:
        continue
    views = int(v['statistics'].get('viewCount', 0))
    a = ana.get(vid, [0, 0, 0, 0])
    kind = 'Short' if secs(v['contentDetails']['duration']) <= 61 else 'Main'
    rows.append((kind, views, views / max(age, 1), a[1], a[2], a[3], age, pub.date(), vid, v['snippet']['title'][:60]))

for kind in ('Main', 'Short'):
    print(f'\n=== {kind.upper()} (live 7+ days; retention/subs = last {DAYS}d) ===')
    print('views | /day | ret% | avgdur | subs | age | published | id | title')
    for r in sorted((x for x in rows if x[0] == kind), key=lambda x: -x[1]):
        print(f'{r[1]:>5} | {r[2]:5.1f} | {r[3]:5.1f} | {int(r[4]):>4}s | {r[5]:>3} | {r[6]:>3}d | {r[7]} | {r[8]} | {r[9]}')

print(f'\n=== TRAFFIC SOURCES ({DAYS}d) ===')
for r in report(dimensions='insightTrafficSourceType', metrics='views,averageViewPercentage', sort='-views'):
    print(f'{r[0]:<22} {r[1]:>6} views  {r[2]:5.1f}% ret')
print(f'\n=== TOP YOUTUBE SEARCH TERMS ({DAYS}d) ===')
for r in report(dimensions='insightTrafficSourceDetail', filters='insightTrafficSourceType==YT_SEARCH',
                metrics='views', sort='-views', maxResults=15):
    print(f'{r[1]:>5}  {r[0]}')
print(f'\n=== COUNTRIES ({DAYS}d) ===')
for r in report(dimensions='country', metrics='views', sort='-views', maxResults=8):
    print(f'{r[0]} {r[1]}')
s = report(metrics='views,subscribersGained,subscribersLost,estimatedMinutesWatched')
if s:
    print(f'\n=== CHANNEL ({DAYS}d) === views {s[0][0]} | subs +{s[0][1]} -{s[0][2]} | watch mins {s[0][3]} | total subs {ch["statistics"].get("subscriberCount")}')
