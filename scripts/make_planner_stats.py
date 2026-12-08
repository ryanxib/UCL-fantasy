"""Build planner/stats.json for the planner's Stats and Teams tabs. UCL stats only (UEFA data); display only, not in xP.
Usage: python scripts/make_planner_stats.py
Reads: data/clean/uefa/player_match.csv, data/clean/uefa/team_match.csv, every pool in data/raw/fanteam/pool_*.csv (contests.csv),
       model/scoring.py (points scored with the confirmed FanTeam table; see make_planner_data.season for the approximations).
Writes: planner/stats.json  {players: [{u (UEFA id), n, c (UEFA club), p, pid (FanTeam id or null), apps, ...}] for ALL UEFA players with minutes, teams: [{club, code, ...}], mds, built_utc}
Player link: FanTeam id -> UEFA id via model/daily_proj.link_uefa (saved MD2-4 link, then surname within the mapped club).
Team code map: the club mapping found while linking (FanTeam club code -> UEFA club name). Teams without a pool in any contest have no code."""
import warnings; warnings.filterwarnings("ignore")
import sys, json, glob, math, pathlib, datetime as dt
import pandas as pd
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model")); sys.path.insert(0, str(ROOT / "scripts"))
import make_planner_data as M
from daily_proj import link_uefa
import scoring as S


def num(s): return pd.to_numeric(s, errors="coerce").fillna(0)


def main():
    U = pd.read_csv(ROOT / "data/clean/uefa/player_match.csv", dtype={"player_id": str})
    T = pd.read_csv(ROOT / "data/clean/uefa/team_match.csv").copy()
    pools = {}
    for f in sorted(glob.glob(str(ROOT / "data/raw/fanteam/pool_*.csv"))):
        p = pd.read_csv(f, encoding="utf-8-sig", dtype={"PlayerID": str})
        p = p.rename(columns={"PlayerID": "pid", "FName": "first", "Name": "last", "Club": "club"})
        p["first"] = p["first"].fillna(""); p["last"] = p["last"].fillna("")
        pools[f] = p
    link, cmap = {}, {}
    for f, p in pools.items():
        l, c = link_uefa(p, U, ROOT / "data/clean/points/link_uefa_fanteam.csv")
        link.update(l); cmap.update(c)
    code_of = {v: k for k, v in cmap.items()}
    # ---- players
    Un = U[U.name.fillna("") != ""].copy()
    for c in ("minutes_played_official", "started", "goals", "assists", "attempts", "attempts_on_target", "tackles", "saves", "yellow_cards", "red_cards"):
        Un[c] = num(Un[c])
    pl = Un[Un.minutes_played_official > 0]
    g = pl.groupby("player_id").agg(apps=("md", "size"), starts=("started", "sum"), min=("minutes_played_official", "sum"), g=("goals", "sum"), a=("assists", "sum"),
                                    sh=("attempts", "sum"), sot=("attempts_on_target", "sum"), tk=("tackles", "sum"), sv=("saves", "sum"), yc=("yellow_cards", "sum"), rc=("red_cards", "sum"))
    pts = M.season(set(Un.player_id))   # every UEFA player, not only those in a FanTeam pool
    pid_of = {}
    for pid, uid in link.items(): pid_of.setdefault(str(uid), str(pid))
    meta = Un.sort_values("md").groupby("player_id").agg(n=("name", "last"), c=("club", "last"), pos=("position", "last"))
    players = []
    for uid, row in g.iterrows():
        r = {k: (0.0 if pd.isna(v) else float(v)) for k, v in row.items()}
        m = pts.get(uid, {})
        r["pts"] = round(sum(m.values()), 1); r["m"] = m
        r = {k: (int(v) if isinstance(v, float) and not math.isnan(v) and v == int(v) and k != "pts" else v) for k, v in r.items()}
        r.update(u=str(uid), n=meta.loc[uid, "n"], c=meta.loc[uid, "c"], p=S.UEFA_POS.get(meta.loc[uid, "pos"]), pid=pid_of.get(str(uid)))
        players.append(r)
    # ---- teams
    for c in ("goals", "goals_conceded", "attempts", "attempts_on_target", "corners", "yellow_cards", "red_cards", "ball_possession", "big_chance",
              "attempts_on_target_inside_penalty_area", "attempts_off_target_inside_penalty_area"):
        T[c] = num(T[c]) if c in T else 0
    T["box"] = T.attempts_on_target_inside_penalty_area + T.attempts_off_target_inside_penalty_area
    opp = T[["match_id", "club", "attempts", "attempts_on_target", "box"]].rename(columns={"club": "opponent", "attempts": "sha", "attempts_on_target": "sota", "box": "boxa"})
    T = T.merge(opp, on=["match_id", "opponent"], how="left")
    T["w"] = (T.goals > T.goals_conceded).astype(int); T["d"] = (T.goals == T.goals_conceded).astype(int); T["l"] = (T.goals < T.goals_conceded).astype(int)
    T["cs"] = (T.goals_conceded == 0).astype(int)
    teams = []
    for club, t in T.groupby("club"):
        r = dict(club=club, code=code_of.get(club), p=len(t), w=int(t.w.sum()), d=int(t.d.sum()), l=int(t.l.sum()), pts=int(3 * t.w.sum() + t.d.sum()),
                 gf=int(t.goals.sum()), ga=int(t.goals_conceded.sum()), sh=int(t.attempts.sum()), sot=int(t.attempts_on_target.sum()), box=int(t.box.sum()),
                 big=int(t.big_chance.sum()), sha=int(t.sha.fillna(0).sum()), sota=int(t.sota.fillna(0).sum()), boxa=int(t.boxa.fillna(0).sum()), cs=int(t.cs.sum()),
                 cor=int(t.corners.sum()), yc=int(t.yellow_cards.sum()), rc=int(t.red_cards.sum()), poss=round(float(t.ball_possession.mean()), 1))
        teams.append(r)
    out = dict(built_utc=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), mds=sorted(U.md.unique()), players=players, teams=teams,
               note="UEFA data only, no xG in the UEFA feed. Points = UEFA stats scored with the FanTeam table (display only).")
    def clean(o):
        if isinstance(o, float) and math.isnan(o): return None
        if isinstance(o, dict): return {k: clean(v) for k, v in o.items()}
        if isinstance(o, list): return [clean(v) for v in o]
        return o
    (ROOT / "planner" / "stats.json").write_text(json.dumps(clean(out), allow_nan=False))
    print(len(players), "players,", len(teams), "teams,", sum(1 for t in teams if t["code"]), "with a club code ->", "planner/stats.json")


main()
