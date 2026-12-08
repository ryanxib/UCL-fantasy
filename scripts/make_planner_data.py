"""Build the planner data file (data.json) from a UCL projection.
Usage: python scripts/make_planner_data.py CONTEST [--frozen]      one slate (default: <contest>_latest.csv)
       python scripts/make_planner_data.py --round 6 [--frozen 1183227,1183194]   every contest of a matchday that has a projection
                                          + planner/manifest.json (matchday and slate lists for the page)
Reads:  data/proj/<contest>_{latest|frozen}.csv, data/raw/fanteam/contest_<contest>.json, data/clean/team_lines.csv,
        data/clean/uefa/player_match.csv, data/ref/uefa_matches.csv, model/scoring.py
Writes: planner/slates/<contest>.json (one per slate) and planner/manifest.json
Season columns (Tot, Avg, apps, last matchdays) are UEFA stats scored with the confirmed table. DISPLAY ONLY: they do not
change xP. Approximation: goals conceded is known only for players on for the whole match and for GKs; others get no
clean sheet or conceded term, and the win/loss impact term is left out. No keys or personal data are written.
"""
import sys, math, json, csv, pathlib, datetime as dt
import pandas as pd
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import scoring as S

SB = {"appearance": "pts_appearance", "goal": "pts_goal", "assist": "pts_assist", "shot_on_target": "pts_sot",
      "clean_sheet": "pts_clean_sheet", "goals_conceded": "pts_conceded", "saves": "pts_saves",
      "full_match": "pts_full_match", "win_loss": "pts_impact"}


def num(x):
    try:
        v = float(x)
        return 0.0 if math.isnan(v) else v
    except (TypeError, ValueError): return 0.0


def season(uefa_ids):
    """UEFA player id -> {md: points}, apps, from MD1.. on the table in model/scoring.py."""
    U = pd.read_csv(ROOT / "data/clean/uefa/player_match.csv", dtype=str)
    M = pd.read_csv(ROOT / "data/ref/uefa_matches.csv", dtype=str).set_index("id")
    out = {}
    for r in U[U.name.notna() & U.player_id.isin(uefa_ids)].to_dict("records"):
        m = num(r["minutes_played_official"])
        if m <= 0: continue
        pos = S.UEFA_POS.get(r["position"])
        if not pos: continue
        g = M.loc[r["match_id"]]
        opp_goals = num(g.away_goals) if r["club"] == g.home else num(g.home_goals)
        full = r["started"] == "1" and m >= 90
        conceded = opp_goals if full else (num(r["goals_conceded"]) if pos == "GK" else 1)   # 1 = unknown: no CS, no GC points
        pts = S.points(pos, m, r["started"] == "1", goals=num(r["goals"]), assists=num(r["assists"]),
                       sot_incl_goals=num(r["attempts_on_target"]), conceded=conceded, saves=num(r["saves"]),
                       pen_saves=num(r["saves_on_penalty"]), yellow=num(r["yellow_cards"]), red=num(r["red_cards"]),
                       own_goals=num(r["own_goal_conceded"]), caused_pen=num(r["penalty_conceded"]), subbed_off=not full)
        out.setdefault(r["player_id"], {})[r["md"]] = pts
    return out


def main(contest, frozen=False):
    f = ROOT / "data/proj" / f"{contest}_{'frozen' if frozen else 'latest'}.csv"
    P = pd.read_csv(f)
    cj = json.load(open(ROOT / f"data/raw/fanteam/contest_{contest}.json"))
    t = cj["tournament"]
    rules = {k: t.get(k) for k in ("budget", "maxPlayersPerTeam", "maxPerTeam")}
    meta_src = ROOT / "data/ref/contests.csv"
    C = pd.read_csv(meta_src, dtype=str).set_index("id").loc[str(contest)]
    budget, max_club = float(C.budget), int(C.max_per_club)
    lock = C.starts
    # UEFA link: pid -> uefa id (saved link first, same file the projection used)
    L = pd.read_csv(ROOT / "data/clean/points/link_uefa_fanteam.csv", dtype=str)
    pid2u = dict(zip(L.fanteam_id, L.uefa_id))
    # projection-time links for players not in the saved file are in daily_proj; here only the saved link is used
    sea = season(set(pid2u.values()))
    mds = sorted({md for v in sea.values() for md in v})
    players = []
    for r in P.to_dict("records"):
        u = pid2u.get(str(r["pid"]))
        pts = sea.get(u, {}) if u else {}
        tot = round(sum(pts.values()), 1) if pts else None
        apps = len(pts) if u else None
        b = {k: round(float(r[c]), 2) for k, c in SB.items() if c in r and abs(float(r[c])) > 1e-9}
        b["yellow"] = round(float(r["pts_cards"]), 2) if abs(float(r["pts_cards"])) > 1e-9 else 0
        if abs(float(r["xp_rep"])) > 1e-9: b["safety_net"] = round(float(r["xp_rep"]), 2)
        st = {"expected": "a", "possible": "d", "unexpected": "d", "injured": "i", "suspended": "s"}.get(r["lineup"], "a")
        p = dict(id=int(r["pid"]), n=r["player"], c=r["club"], p={"GK": "GK", "DEF": "DEF", "MID": "MID", "FWD": "FWD"}[r["pos"]],
                 pr=float(r["price"]), opp=r["opp"], st=st, news=("" if st == "a" else r["lineup"]), ps=round(float(r["p_start"]), 2),
                 tot=tot, avg=round(tot / apps, 2) if apps else None, apps=apps,
                 xp=round(float(r["xp"]), 2), xpm=round(float(r["xp"]) / float(r["price"]), 3) if float(r["price"]) else None,
                 ags=round(float(r["p_anytime"]), 2), agsb=None, sg=("props" if r["src_goal"] == "props" else "history"),
                 own=None, cp=None, b=b, fallback=int(r["fallback"]))
        for md in mds: p["u" + md] = pts.get(md)
        players.append(p)
    # fixtures from team lines for the clubs in the pool
    T = pd.read_csv(ROOT / "data/clean/team_lines.csv")
    opp_of = P.groupby("club").opp.first().to_dict()      # club code -> name of its opponent
    code_of = {}                                           # club name -> code: the club whose opponent is that name's rival
    for c, o in opp_of.items(): code_of.setdefault(o, None)
    fixtures = []
    start0 = pd.to_datetime(C.starts)
    for g in T.to_dict("records"):
        ko = pd.to_datetime(g["start"])
        if ko < start0 - pd.Timedelta(minutes=1) or ko > start0 + pd.Timedelta(hours=1): continue
        hc = [c for c, o in opp_of.items() if o == g["away"]]
        ac = [c for c, o in opp_of.items() if o == g["home"]]
        if len(hc) != 1 or len(ac) != 1: continue
        fixtures.append(dict(ko=g["start"], h=hc[0], a=ac[0], hn=g["home"], an=g["away"], xgh=g["lam_h"], xga=g["lam_a"],
                             ph=g["p_h"], pd=g["p_d"], pa=g["p_a"], csh=g["p_cs_h"], csa=g["p_cs_a"], btts=None, o25=None, nt=g["n_totals"],
                             toph=[], topa=[]))
    byc = {}
    for q in players:
        if q["ps"] >= 0.5: byc.setdefault(q["c"], []).append(q)
    top = lambda c: [dict(n=q["n"], ags=q["ags"], xp=q["xp"]) for q in sorted(byc.get(c, []), key=lambda q: -q["ags"])[:4]]
    for g in fixtures: g["toph"], g["topa"] = top(g["h"]), top(g["a"])
    early = C.game_type == "universal_six"
    base = dict(gw="MD" + str(C["round"]), tournament=int(contest), name=C["name"], game_type=C.game_type, budget=budget, lock=lock, max_club=max_club,
                props_utc=(sorted((ROOT / "data/raw/props").glob("ucl_*.json.gz"))[-1].name[4:17] if list((ROOT / "data/raw/props").glob("ucl_*.json.gz")) else "none"),
                built_utc=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), frozen=bool(frozen), kind="ucl", stack_penalty=True,
                max_entries=int(C.entries_per_user), proj_file=f.name)
    if early:   # FanTeam "universal_six": 6 players, no position limits, no captain, tie-break = highest remaining budget (rules screenshot 8 Dec)
        meta = dict(base, squad=6, free_pos=True, captains=0, tiebreak_budget=True, opp_min=99,
                    pos={k: [0, 6] for k in ("GK", "DEF", "MID", "FWD")},
                    notes=["Early Event (6 players, no position limits, no captain). Tie-break: highest remaining budget. Stacking penalty -1/-2/-3 for the 2nd/3rd/4th GK/DEF of a club that keeps a clean sheet."])
    else:
        meta = dict(base, squad=11, free_pos=False, captains=int(float(C.captains)), tiebreak_budget=False, opp_min=1,
                    pos={"GK": [1, 1], "DEF": [3, 5], "MID": [2, 5], "FWD": [1, 3]},
                    notes=["UCL planner: projection from bookmaker props (see METHOD.md). Season columns = UEFA MD1-%d stats scored with the table; display only, not in xP." % len(mds)])
    return dict(meta=meta, players=players, fixtures=fixtures)


def clean(o):
    if isinstance(o, float) and math.isnan(o): return None
    if isinstance(o, dict): return {k: clean(v) for k, v in o.items()}
    if isinstance(o, list): return [clean(v) for v in o]
    return o


def write_slate(c, frozen):
    d = main(c, frozen)
    out = ROOT / "planner" / "slates"; out.mkdir(parents=True, exist_ok=True)
    (out / f"{c}.json").write_text(json.dumps(clean(d), allow_nan=False))
    return d


if __name__ == "__main__":
    args = sys.argv[1:]
    if "--round" in args:
        rnd = args[args.index("--round") + 1]
        fz = set(args[args.index("--frozen") + 1].split(",")) if "--frozen" in args and args.index("--frozen") + 1 < len(args) else set()
        C = pd.read_csv(ROOT / "data/ref/contests.csv", dtype=str)
        mdl, slates = {}, []
        for r in C.sort_values(["starts", "id"]).to_dict("records"):
            has = (ROOT / "data/proj" / f"{r['id']}_latest.csv").exists() or (ROOT / "data/proj" / f"{r['id']}_frozen.csv").exists()
            ent = dict(id=int(r["id"]), name=r["name"], kind="early" if r["game_type"] == "universal_six" else "main", round=int(r["round"]), starts=r["starts"],
                       budget=float(r["budget"]), status="ready" if has else "no_projection", file=None)
            if has:
                past = pd.Timestamp(r["starts"]) < pd.Timestamp.now(tz="UTC")
                is_fz = r["id"] in fz or (past and (ROOT / "data/proj" / f"{r['id']}_frozen.csv").exists()) or (not (ROOT / "data/proj" / f"{r['id']}_latest.csv").exists())
                d = write_slate(r["id"], is_fz)
                ent.update(file=f"slates/{r['id']}.json", frozen=bool(is_fz), built_utc=d["meta"]["built_utc"], props_utc=d["meta"]["props_utc"])
            slates.append(ent)
        mds = {}
        for e in slates: mds.setdefault(e["round"], []).append(e)
        man = dict(matchdays=[dict(round=k, label="MD%d" % k, slates=v) for k, v in sorted(mds.items(), reverse=True)], built_utc=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"))
        (ROOT / "planner" / "manifest.json").write_text(json.dumps(man))
        print("manifest:", [(e["id"], e["status"]) for e in slates])
    else:
        d = write_slate(args[0], "--frozen" in args)
        print(len(d["players"]), "players,", len(d["fixtures"]), "fixtures -> planner/slates/%s.json" % args[0])
