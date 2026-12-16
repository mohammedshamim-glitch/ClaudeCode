#!/usr/bin/env python3
"""Build the 3-playlist category system for Monkey See Money.

List 1  The Real Math (UK)              - CREATE. Every long-form + comparison Shorts.
List 2  Investing, ISAs & Pensions (UK) - RENAME of the existing Investments playlist,
                                          so its ID stays stable for upload_youtube.py.
List 3  Property, Cars & Tax (UK)       - CREATE.

Run with --execute to apply; without it, prints the plan only.
"""
import json, sys, time, urllib.request, urllib.parse

EXECUTE = "--execute" in sys.argv
CH = "UCNapxe8BuK16Nkl3d9Lxp8A"
INVESTMENTS = "PL1tiFvtxzWKNzL9L4EPrXt4M9ytEmv-KZ"

t = json.load(open("/home/user/ClaudeCode/token.json"))
d = urllib.parse.urlencode({"client_id": t["client_id"], "client_secret": t["client_secret"],
                            "refresh_token": t["youtube_refresh_token"],
                            "grant_type": "refresh_token"}).encode()
TOK = json.load(urllib.request.urlopen("https://oauth2.googleapis.com/token", d))["access_token"]
H = {"Authorization": "Bearer " + TOK}

def api(url, data=None, method=None):
    body = json.dumps(data).encode() if data is not None else None
    hh = dict(H)
    if body: hh["Content-Type"] = "application/json"
    req = urllib.request.Request(url, body, headers=hh, method=method)
    return json.load(urllib.request.urlopen(req))

# MANDATORY: never touch another channel.
me = api("https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true")["items"][0]
assert me["snippet"]["title"].strip() == "Monkey See Money", "WRONG CHANNEL: " + me["snippet"]["title"]
print("channel verified:", me["snippet"]["title"])

# ── pull the whole catalogue ─────────────────────────────────────────────────
up = api(f"https://www.googleapis.com/youtube/v3/channels?part=contentDetails&id={CH}"
         )["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
ids, tok = [], None
while True:
    r = api(f"https://www.googleapis.com/youtube/v3/playlistItems?part=contentDetails"
            f"&playlistId={up}&maxResults=50" + (f"&pageToken={tok}" if tok else ""))
    ids += [i["contentDetails"]["videoId"] for i in r["items"]]
    tok = r.get("nextPageToken")
    if not tok: break

vids = []
for i in range(0, len(ids), 50):
    r = api("https://www.googleapis.com/youtube/v3/videos?part=snippet,contentDetails"
            "&id=" + ",".join(ids[i:i + 50]))
    for v in r["items"]:
        import re
        m = re.match(r"PT(?:(\d+)M)?(?:(\d+)S)?", v["contentDetails"]["duration"])
        secs = int(m.group(1) or 0) * 60 + int(m.group(2) or 0) if m else 0
        vids.append({"id": v["id"], "title": v["snippet"]["title"], "secs": secs,
                     "short": secs <= 90})

# ── classification ───────────────────────────────────────────────────────────
# Matched on explicit title substrings, not loose keywords, so nothing is mis-filed.
L2_INVEST = [  # funds / ISAs / pensions / retirement / "how much to invest"
    "AI Infrastructure ETFs Are About", "Stock Market Basics", "Nvidia Gains",
    "Financial Terms Explained", "Pension Tax 2027", "S&P 500 vs Stock Picking",
    "All-Time High During a War", "SpaceX IPO", "ISA vs Pension",
    "Investing £500 a Month", "AI ETF UK vs VWRL", "Index Fund Just Bought SpaceX",
    "Day Trader vs Swing Trader", "Annuity vs Drawdown", "AI Bubble",
    "How Much Should You Invest", "Cash ISA vs Stocks & Shares ISA",
    "Invest £5 A Day", "Gold vs Silver",
    "financial terms everyone pretends", "monkeys and bananas",
    "S&P 500 vs Picking Own Stocks", "AI infrastructure ETFs",
    "S&P 500 hits all-time highs", "Annuity vs drawdown",
    "Two investors, one AI crash", "How much of your salary should you ACTUALLY invest",
    "same £20,000 ISA", "same £5 a day", "20% tax that quietly kills silver",
    # Sham's instruction: money-habits / generations go in list 2
    "10 Bad Money Habits", "Gen X Are Weirdly Good", "Boomers, Gen X, Millennials",
    "10 bad money habits", "generation nobody talks about", "Same financial trap",
    "richer friend might have made",
]
L3_PROP = [  # houses / mortgages / cars / tax / Budget
    "Savings Tax Trap", "Property vs Stocks", "PCP vs Buying", "EV vs Petrol",
    "Budget 2026", "Pay Off Mortgage or Invest", "Rent vs Buy", "Pension Tax 2027",
    "Jake sold his property", "Nobody tells landlords", "PCP vs buying a car",
    "Property vs stocks", "UK savings tax trap", "cheapest car to buy",
    "Budget quietly turned your savings", "one buys, one rents",
]
# List 1 = every long-form, plus Shorts whose title is a head-to-head comparison.
SHORT_COMPARISONS = [
    "PCP vs buying a car", "Property vs stocks", "S&P 500 vs Picking Own Stocks",
    "Annuity vs drawdown", "Two investors, one AI crash", "same £20,000 ISA",
    "same £5 a day", "one buys, one rents", "cheapest car to buy",
    "richer friend might have made", "Same financial trap",
]

def has(title, needles):
    return any(n.lower() in title.lower() for n in needles)

plan = {"L1": [], "L2": [], "L3": []}
unfiled = []
for v in vids:
    tgt = []
    if not v["short"] or has(v["title"], SHORT_COMPARISONS):
        tgt.append("L1")
    if has(v["title"], L2_INVEST): tgt.append("L2")
    if has(v["title"], L3_PROP):   tgt.append("L3")
    if not tgt:
        unfiled.append(v)
    for k in tgt:
        plan[k].append(v)

NAMES = {"L1": "The Real Math (UK)",
         "L2": "Investing, ISAs & Pensions (UK)",
         "L3": "Property, Cars & Tax (UK)"}
for k in ("L1", "L2", "L3"):
    print(f"\n=== {NAMES[k]} — {len(plan[k])} videos ===")
    for v in plan[k]:
        print(("   S " if v["short"] else "   L ") + v["title"][:66])
print(f"\n=== NOT in any list — {len(unfiled)} ===")
for v in unfiled:
    print(("   S " if v["short"] else "   L ") + v["title"][:66])

if not EXECUTE:
    print("\n(dry run — pass --execute to apply)")
    sys.exit(0)

# ── apply ────────────────────────────────────────────────────────────────────
print("\n--- applying ---")
# 1. rename the existing Investments playlist -> list 2 (keeps its ID stable)
cur = api(f"https://www.googleapis.com/youtube/v3/playlists?part=snippet&id={INVESTMENTS}")["items"][0]
api("https://www.googleapis.com/youtube/v3/playlists?part=snippet,status",
    {"id": INVESTMENTS,
     "snippet": {"title": NAMES["L2"],
                 "description": "Funds, ISAs, SIPPs, pensions and retirement — plus the money "
                                "habits and generational episodes. UK investors.",
                 "defaultLanguage": "en-GB"},
     "status": {"privacyStatus": "public"}}, method="PUT")
print(f"  renamed {INVESTMENTS}: {cur['snippet']['title']!r} -> {NAMES['L2']!r}")
pid = {"L2": INVESTMENTS}

# 2. create lists 1 and 3
DESCS = {"L1": "Every Monkey See Money breakdown — the real math behind the money decisions "
               "UK viewers actually face.",
         "L3": "Houses, mortgages, rent vs buy, car finance, tax traps and the Budget — "
               "where your money goes. UK."}
for k in ("L1", "L3"):
    r = api("https://www.googleapis.com/youtube/v3/playlists?part=snippet,status",
            {"snippet": {"title": NAMES[k], "description": DESCS[k], "defaultLanguage": "en-GB"},
             "status": {"privacyStatus": "public"}})
    pid[k] = r["id"]
    print(f"  created {NAMES[k]} -> {r['id']}")

# 3. backfill, skipping anything already present
for k in ("L1", "L2", "L3"):
    existing, tok = set(), None
    while True:
        r = api(f"https://www.googleapis.com/youtube/v3/playlistItems?part=contentDetails"
                f"&playlistId={pid[k]}&maxResults=50" + (f"&pageToken={tok}" if tok else ""))
        existing |= {i["contentDetails"]["videoId"] for i in r["items"]}
        tok = r.get("nextPageToken")
        if not tok: break
    added = skipped = failed = 0
    for v in plan[k]:
        if v["id"] in existing:
            skipped += 1; continue
        try:
            api("https://www.googleapis.com/youtube/v3/playlistItems?part=snippet",
                {"snippet": {"playlistId": pid[k],
                             "resourceId": {"kind": "youtube#video", "videoId": v["id"]}}})
            added += 1
            time.sleep(0.15)
        except Exception as e:
            failed += 1
            print(f"    ! {v['title'][:50]}: {e}")
    print(f"  {NAMES[k]}: +{added} added, {skipped} already there, {failed} failed")

print("\nPLAYLIST IDS:")
for k in ("L1", "L2", "L3"):
    print(f"  {NAMES[k]:<34} {pid[k]}")
