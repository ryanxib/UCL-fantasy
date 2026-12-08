"""Per-team per-match stats for UCL 2026-27 league-phase matchdays from the UEFA public API (matchstats.uefa.com/v1/team-statistics/{id}).
Usage: python scripts/fetch_uefa_team_stats.py 1,2,3,4,5
Output: data/clean/uefa/team_match.csv (one row per team per match, ALL stat names the API returns, one column each),
        data/clean/uefa/team_pull_report.md (lists stat names, flags any xG / possession fields).
Team facts only: no personal data."""
import csv, json, sys, time, urllib.request
from pathlib import Path
H = {"User-Agent": "Mozilla/5.0", "Accept": "application/json"}
OUT = Path("data/clean/uefa"); OUT.mkdir(parents=True, exist_ok=True)


def get(url, tries=4):
    for i in range(tries):
        try:
            b = urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=90).read(); time.sleep(0.4)
            return json.loads(b)
        except Exception as e:
            err = e; time.sleep(3 * (i + 1))
    raise err


def main():
    mds = ["MD%s" % x for x in sys.argv[1].split(",")]
    ms, off = [], 0
    while off < 1000:
        page = get("https://match.uefa.com/v5/matches?competitionId=1&seasonYear=2027&limit=100&offset=%d&order=ASC" % off)
        if not page: break
        ms += page; off += 100
    todo = [m for m in ms if (m.get("round") or {}).get("phase") == "TOURNAMENT" and (m.get("matchday") or {}).get("name") in mds and m.get("status") == "FINISHED"]
    rep = ["# UEFA team stats pull " + time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()), "", "- %d finished league-phase matches in %s" % (len(todo), ",".join(mds))]
    rows, names = [], set()
    for m in todo:
        mid = m["id"]; md = m["matchday"]["name"]
        club = {m[s]["id"]: m[s].get("internationalName") for s in ("homeTeam", "awayTeam")}
        home = m["homeTeam"]["id"]
        try: st = get("https://matchstats.uefa.com/v1/team-statistics/%s" % mid)
        except Exception as e:
            rep.append("- %s %s FAILED %s" % (md, mid, str(e)[:80])); continue
        for t in st:
            tid = str(t.get("teamId")); s = {x["name"]: x.get("value") for x in t.get("statistics") or []}
            names |= set(s)
            opp = [v for k, v in club.items() if str(k) != tid]
            r = dict(md=md, match_id=mid, kickoff=(m.get("kickOffTime") or {}).get("dateTime"), team_id=tid, club=club.get(tid) or club.get(int(tid)) if tid.isdigit() else club.get(tid),
                     opponent=opp[0] if opp else "", home=int(str(home) == tid))
            r.update(s); rows.append(r)
    cols = ["md", "match_id", "kickoff", "team_id", "club", "opponent", "home"] + sorted(names)
    with open(OUT / "team_match.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(rows)
    rep += ["- rows: %d; stat names: %d" % (len(rows), len(names)), "- xG-like names: %s" % ([n for n in sorted(names) if "xg" in n.lower() or "expect" in n.lower()] or "NONE"),
            "- possession-like names: %s" % ([n for n in sorted(names) if "possess" in n.lower()] or "NONE"), "- all names: " + ", ".join(sorted(names))]
    (OUT / "team_pull_report.md").write_text("\n".join(rep) + "\n"); print("\n".join(rep[:6]))


main()
