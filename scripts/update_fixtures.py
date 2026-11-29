"""Weekly check: update kick-off dates/times in games.json from the club's fixture feed.

Only changes the date/time of games already listed, and adds any new home
Premier League game as "available". Never touches statuses, notes or text.
"""
import json, urllib.request, datetime, pathlib

FEED = "https://sdp-thfc-prod.platform-eu-prod.pulselive.com/api/v2/matches/?season={season}&team=6&_limit=100"
path = pathlib.Path(__file__).resolve().parent.parent / "games.json"
data = json.loads(path.read_text())

now = datetime.date.today()
start = now.year if now.month >= 7 else now.year - 1  # 2026/27 season is "2026"

req = urllib.request.Request(FEED.format(season=start), headers={"User-Agent": "Mozilla/5.0 (spurs-tickets page)"})
with urllib.request.urlopen(req, timeout=30) as r:
    feed = json.load(r)["data"]

today = datetime.date.today().isoformat()
home = [m for m in feed if m["homeTeam"]["id"] == "6" and m["competition"] == "Premier League"]
season_start = f"{start}-07-01"
# only match games from this season, so next season's fixtures never overwrite this season's
by_id = {g["id"]: g for g in data["games"] if g["dt"] >= season_start}
changes = []
for m in home:
    gid = m["awayTeam"]["abbr"].lower()
    dt = m["kickoff"][:16].replace(" ", "T")
    if dt[:10] < today:
        continue
    g = by_id.get(gid)
    if g is None:
        data["games"].append({"id": gid if not any(x["id"] == gid for x in data["games"]) else f"{gid}{start}", "dt": dt, "opp": m["awayTeam"]["name"], "st": "av", "n": 2, "note": ""})
        changes.append(f"added Spurs v {m['awayTeam']['name']} on {dt}")
    elif g["dt"] != dt:
        changes.append(f"Spurs v {g['opp']}: {g['dt']} -> {dt}")
        g["dt"] = dt

if changes:
    data["games"].sort(key=lambda g: g["dt"])
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    print("\n".join(changes))
else:
    print("No changes")
