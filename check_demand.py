#!/usr/bin/env python3
"""Free keyword-demand backup for Stage 1/2 when vidIQ is short of credits.

Usage: python3 check_demand.py "uk government bonds" "gilts" "uk bonds"

1. YouTube autocomplete (GB): the phrases people actually type, in Google's
   popularity order. A phrase that appears as a suggestion under OTHER seeds
   is a strong exact-match signal.
2. YouTube Data API search (regionCode=GB): views and dates of the top 10
   videos per phrase, which shows whether the demand is current and who owns it.
Google Trends is NOT used: it returns 429 to scripted requests from this server.
Needs suggestqueries.google.com on the environment allowlist (added 30 Dec 2026).
"""
import json, sys, requests

def yt_token():
    t = json.load(open('token.json'))
    return requests.post('https://oauth2.googleapis.com/token', data=dict(
        client_id=t['client_id'], client_secret=t['client_secret'],
        refresh_token=t['youtube_refresh_token'], grant_type='refresh_token')).json()['access_token']

def suggest(q):
    # Google intermittently answers 403 "Sorry..." (rate limit) to scripted calls.
    # Retry with backoff; if still blocked, return [] and say so rather than crash.
    import time
    for wait in (0, 3, 8):
        time.sleep(wait)
        r = requests.get('https://suggestqueries.google.com/complete/search',
                         params=dict(client='firefox', ds='yt', q=q, hl='en', gl='GB'), timeout=15)
        if r.status_code == 200:
            return json.loads(r.content.decode('utf-8', 'ignore'))[1]
    print(f'  ! autocomplete blocked for "{q}" (HTTP {r.status_code}) — skipped', file=sys.stderr)
    return []

def top_videos(q, H):
    B = 'https://www.googleapis.com/youtube/v3/'
    r = requests.get(B + 'search', headers=H, params=dict(part='snippet', q=q, type='video',
                     regionCode='GB', relevanceLanguage='en', maxResults=10)).json()
    ids = [i['id']['videoId'] for i in r.get('items', [])]
    if not ids:
        return []
    v = requests.get(B + 'videos', headers=H, params=dict(part='snippet,statistics', id=','.join(ids))).json()['items']
    return sorted(((int(x['statistics'].get('viewCount', 0)), x['snippet']['publishedAt'][:10],
                    x['snippet']['channelTitle'][:22], x['snippet']['title'][:70]) for x in v), reverse=True)

if __name__ == '__main__':
    seeds = sys.argv[1:] or sys.exit(__doc__)
    sugg = {q: suggest(q) for q in seeds}
    print('== YouTube autocomplete (GB)')
    for q, s in sugg.items():
        print(f'{q!r}: {s[:8]}')
    cross = {}
    for q, s in sugg.items():
        for p in s:
            cross.setdefault(p, set()).add(q)
    hits = {p: sorted(qs) for p, qs in cross.items() if len(qs) > 1}
    print('== Phrases suggested under 2+ seeds (strongest exact-match candidates)')
    for p, qs in hits.items():
        print(f'  {p!r} <- {qs}')
    H = {'Authorization': 'Bearer ' + yt_token()}
    print('== Top GB videos per phrase (views, date, channel, title)')
    for q in seeds:
        print(f'-- {q}')
        for row in top_videos(q, H)[:6]:
            print('  ', *row)
