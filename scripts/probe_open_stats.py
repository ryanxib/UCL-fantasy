"""Probe open / API football stats sources for DOMESTIC-league per-player season stats (research 8 Dec 2026).
Reachability + shape only: status, bytes, content type, JSON top-level shape, a text check. No keys are sent or printed.
Writes data/ref/open_stats_probe.md. A 404 on a guessed URL is a wrong guess, not proof of no data.
Not probed on purpose: Transfermarkt, WhoScored (blocked / terms forbid scraping)."""
import json, time, urllib.request
H = {"User-Agent": "Mozilla/5.0 (compatible; research-probe)", "Accept": "application/json,text/html,*/*"}
AJAX = dict(H, **{"X-Requested-With": "XMLHttpRequest", "Referer": "https://understat.com/"})
SRC = [
    # name, url, headers, text that proves it holds player stats
    ("Understat Serie A page", "https://understat.com/league/Serie_A/2026", H, "playersData"),
    ("Understat Serie A ajax", "https://understat.com/getLeagueData/Serie_A/2026", AJAX, "players"),
    ("Understat team page Roma", "https://understat.com/team/AS_Roma/2026", H, "playersData"),
    ("ESPN Serie A scoreboard", "https://site.api.espn.com/apis/site/v2/sports/soccer/ita.1/scoreboard", H, "events"),
    ("ESPN Serie A teams", "https://site.api.espn.com/apis/site/v2/sports/soccer/ita.1/teams", H, "teams"),
    ("ESPN Serie A leaders (core)", "https://sports.core.api.espn.com/v2/sports/soccer/leagues/ita.1/seasons/2026/types/1/leaders", H, "categories"),
    ("ESPN Portugal teams", "https://site.api.espn.com/apis/site/v2/sports/soccer/por.1/teams", H, "teams"),
    ("ESPN Turkey teams", "https://site.api.espn.com/apis/site/v2/sports/soccer/tur.1/teams", H, "teams"),
    ("ESPN Greece teams", "https://site.api.espn.com/apis/site/v2/sports/soccer/gre.1/teams", H, "teams"),
    ("ESPN Belgium teams", "https://site.api.espn.com/apis/site/v2/sports/soccer/bel.1/teams", H, "teams"),
    ("ESPN Czech teams", "https://site.api.espn.com/apis/site/v2/sports/soccer/cze.1/teams", H, "teams"),
    ("ESPN Roma roster", "https://site.api.espn.com/apis/site/v2/sports/soccer/ita.1/teams/104/roster", H, "athletes"),
    ("football-data.org Serie A scorers (no key)", "https://api.football-data.org/v4/competitions/SA/scorers", H, "scorers"),
    ("football-data.org Primeira scorers (no key)", "https://api.football-data.org/v4/competitions/PPL/scorers", H, "scorers"),
    ("api-football (no key)", "https://v3.football.api-sports.io/status", H, "response"),
    ("TheSportsDB player search", "https://www.thesportsdb.com/api/v1/json/3/searchplayers.php?p=Dybala", H, "player"),
    ("FotMob data API Serie A", "https://www.fotmob.com/api/data/leagues?id=55", H, "table"),
    ("FPL API (control: EPL only)", "https://fantasy.premierleague.com/api/bootstrap-static/", H, "elements"),
]
out = ["# Open stats sources probe " + time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()), "",
       "source | status | bytes | type | shape | has text", "---|---|---|---|---|---"]
for name, url, hd, need in SRC:
    st, b, ct, shape = "ERR", b"", "", ""
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, headers=hd), timeout=30)
        b = r.read(3_000_000); st = r.status; ct = r.headers.get("Content-Type", "")[:30]
    except Exception as e:
        st = getattr(e, "code", "ERR"); shape = str(e)[:60]
        try: b = e.read(2000); ct = e.headers.get("Content-Type", "")[:30]
        except Exception: pass
    try:
        j = json.loads(b); shape = ("keys: " + ",".join(list(j)[:8])) if isinstance(j, dict) else "list[%d]" % len(j)
    except Exception:
        if not shape: shape = "html/text"
    has = need.lower() in b.decode("utf-8", "ignore").lower()
    out.append("%s | %s | %d | %s | %s | %s" % (name, st, len(b), ct.replace("|", "/"), shape.replace("|", "/"), "yes" if has else "no"))
    time.sleep(1)
open("data/ref/open_stats_probe.md", "w").write("\n".join(out) + "\n")
print("\n".join(out))
