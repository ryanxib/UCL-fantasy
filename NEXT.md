# Next

## State (8 Dec 2026, ~06:45 UTC)
- MD6. Pool done for 4 contests. Props pulled 06:40 UTC (Tuesday games). Main event 1183227 (Tue, 7 games, lock 20:00 UTC) projected, NOT frozen.
- Planner artifact built from `planner/data_1183227.json` (private). Wed main event 1183295 (lock 9 Dec 20:00 UTC): pool done, props not pulled yet.

## Next step
0. After each matchday: push `requests/uefa_stats.txt` and `requests/uefa_team.txt` (add the new matchday), then `python scripts/make_planner_stats.py`, republish with stats.json.
0. REFRESH ROUTINE (needed before each lock; Early 17:45 UTC, Main 20:00 UTC on Tue; Wed same): push `requests/props.txt` (first line read, e.g. `--hours 3`), then
   `python model/daily_proj.py <contest> [--freeze]` per slate, `python scripts/make_planner_data.py --round 6 --frozen <ids>`, copy `planner/` to the artifact and republish.
1. Tue ~19:00 UTC (XIs out): write `data/manual/overrides_1183227.csv` (player,p_start), push `requests/props.txt` (first line is the one read, e.g. `--hours 3`), re-run
   `python model/daily_proj.py 1183227 --freeze`, `python scripts/make_planner_data.py 1183227 --frozen`, republish the planner data. Owner builds lineups in the planner.
2. Wed morning: push `requests/props.txt` with `--hours 36` (or covering 9 Dec 20:00 UTC), project 1183295, planner data, publish.
3. Post-matchday: score frozen projections v actual points (stage 4). MD5 frozen projection (1170340) was never scored: do this first.

## Open items
00. Planner rebuild (rolling page, slates, Early Events as slates): see LOG 8 Dec. Needs: Early Event squad size (6?). Start after Tue 8 Dec lock (20:00 UTC).
0. Domestic season stats: ESPN open API works (LOG 8 Dec). Next if wanted: `fetch_espn_stats.py` (teams -> rosters -> athlete stats for MD6 clubs), link to pool by name + club, show as flag columns in the planner. Not in xP.
1. Early events (`universal_six`, 2 games, no captain) not modelled. Owner to decide if worth it.
2. Roma (Sporting @ Roma): no player props at 06:40 UTC: fallback in use. Re-pull before lock.
3. `tests/test_stage2.py` reads live props and rewrites 1170340 files: pin to saved inputs.
4. Icons P / captain-style / shield on contest screens: TBC. Contest JSON says captain 2x, safety net team for the main events.
5. DEF / MID may run 0.3-0.4 high (24 Nov level check): calibrate in stage 4, not by eye.
6. Stage 3 builder = the planner page (adapted Weekly Special), not `lineup_build.py`. PLAN.md to be updated.
7. Raw prices policy (option A): review at stage 4. UEFA stats MD5 not pulled yet (`requests/uefa_stats.txt`).

- 2026-12-08 14:xx: Stats/Teams tabs are global (all clubs/players). Refresh still needs stats.json rebuilt after each matchday.

- 2026-12-08 16:30 UTC: projections refreshed (pre-XI) for all 4 slates. Next: re-pull pool once XIs are out, set overrides, freeze 1183194 before 17:45 UTC and 1183227 before 20:00 UTC, republish.
