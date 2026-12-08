"""ESPN open API depth probe (research 8 Dec 2026): which leagues have season leaders, and what per-player season stats exist.
No keys. Writes data/ref/espn_probe.md and small samples in data/ref/espn_samples/."""
import json, time, urllib.request, pathlib
H = {"User-Agent": "Mozilla/5.0 (compatible; research-probe)", "Accept": "application/json"}
OUT = pathlib.Path("data/ref"); SMP = OUT / "espn_samples"; SMP.mkdir(parents=True, exist_ok=True)
CORE = "https://sports.core.api.espn.com/v2/sports/soccer/leagues/%s"
def get(url):
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=30)
        return r.status, json.loads(r.read(6_000_000))
    except Exception as e:
        return getattr(e, "code", "ERR"), None
LEAGUES = {"ita.1": "Serie A", "esp.1": "La Liga", "ger.1": "Bundesliga", "eng.1": "Premier League", "fra.1": "Ligue 1",
           "por.1": "Portugal", "ned.1": "Netherlands", "tur.1": "Turkey", "gre.1": "Greece", "bel.1": "Belgium",
           "nor.1": "Norway", "cze.1": "Czechia", "sco.1": "Scotland", "aut.1": "Austria", "den.1": "Denmark", "sui.1": "Switzerland"}
out = ["# ESPN probe " + time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()), "",
       "league | season | status | categories | goals leaders | sample athlete stat names", "---|---|---|---|---|---"]
done = False
for code, name in LEAGUES.items():
    for season in (2026,):
        st, j = get(CORE % code + "/seasons/%d/types/1/leaders" % season)
        cats = [c.get("name") for c in (j or {}).get("categories", [])]
        goals = next((c for c in (j or {}).get("categories", []) if c.get("name") in ("goalsLeaders", "goals", "totalGoals")), None)
        n = len((goals or {}).get("leaders", []))
        stats = ""
        if goals and goals["leaders"]:
            L = goals["leaders"][0]
            a = (L.get("athlete") or {}).get("$ref")
            if not done:
                (SMP / ("leaders_%s.json" % code)).write_text(json.dumps({"categories": cats, "first_leader": L}, indent=1)[:40000]); 
            if a:
                s2, aj = get(a.replace("http://", "https://"))
                sref = ((aj or {}).get("statistics") or {}).get("$ref")
                if sref:
                    s3, sj = get(sref.replace("http://", "https://"))
                    names = [x.get("name") for c in ((sj or {}).get("splits", {}).get("categories", [])) for x in c.get("stats", [])]
                    stats = ",".join(names)[:400]
                    if not done:
                        (SMP / "athlete_stats_sample.json").write_text(json.dumps(sj, indent=1)[:60000]); done = True
                else: stats = "athlete json keys: " + ",".join(list((aj or {}))[:12])
        out.append("%s %s | %d | %s | %s | %d | %s" % (code, name, season, st, ",".join(c for c in cats if c)[:150], n, stats))
        time.sleep(1)
open(OUT / "espn_probe.md", "w").write("\n".join(out) + "\n"); print("\n".join(out))
