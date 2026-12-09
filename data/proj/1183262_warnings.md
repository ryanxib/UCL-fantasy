# Projection warnings, contest 1183262, 20261209T1436Z

- contest 1183262: pool pool_1183262_2026-12-09.csv, 101 players, 2 games, first kick-off 2026-12-09T17:45:00+00:00
- team markets fetched 20261209T1435Z: 9 games fitted
- UEFA MD1-4: 90 games; assists per goal 0.83, SoT per goal 2.87, own-goal share 0.036, yellows per team-game 1.72, bench sub-on rate 0.41
- UEFA link: 89 of 101 pool players linked
- player props fetched 20261209T1435Z
- WARNING BET: goal anchor factor 0.56 (props v team xG disagree)
- WARNING SLV: goal anchor factor 1.76 (props v team xG disagree)
- card props calibration k = 0.85 (UEFA yellows per team-game / props sum per team)
- 101 pool players, 101 projected; goals from props 54, UEFA 38, position average 9
- FALLBACK clubs (no player props at all; goals shared by UEFA MD1-4 rates): ['SLV']
- expected starters with no anytime price in a priced game (5): Cucho Hernández (BET), Mykola Matvienko (SHK), Luis Milla (COM), Jacobo Ramón (COM), Yegor Nazaryna (SHK)
- team sums: player goals = team xG for all clubs

## Team anchors

      goals  team_xg  k_goal  k_ast
club                               
BET    1.62     1.62    0.56   0.68
COM    1.66     1.66    0.71   0.57
SHK    1.83     1.83    0.70   0.68
SLV    0.94     0.94    1.76   1.82

## Top 30

             player club pos  price  p_start src_goal  lam_goal   xp                                notes
           Nico Paz  COM MID   10.9     0.85    props      0.30 5.08                                     
    Gleiker Mendoza  SHK MID   12.8     0.85    props      0.22 4.46                                     
            Alisson  SHK MID   12.7     0.85    props      0.27 4.39                                     
     Lassina Traoré  SHK FWD   11.9     0.85    props      0.39 4.32                                     
    Abde Ezzalzouli  BET MID   10.3     0.85    props      0.22 4.31                                     
             Antony  BET MID    9.8     0.85    props      0.20 4.20                                     
           Newerton  SHK MID   12.1     0.45    props      0.28 4.10                                     
     Pedro Henrique  SHK DEF   10.2     0.85    props      0.05 4.10                                     
         Kauã Elias  SHK FWD   12.2     0.00     uefa      0.11 4.01 fallback goals; value via safety net
     Oleg Ocheretko  SHK MID   11.4     0.85    props      0.16 3.97                                     
    Vinícius Tobias  SHK DEF   10.4     0.85    props      0.05 3.96                                     
               Isco  BET MID   10.4     0.85    props      0.19 3.94                                     
Anastasios Douvikas  COM FWD   10.7     0.85    props      0.39 3.90                                     
    Cucho Hernández  BET FWD   10.1     0.85     uefa      0.42 3.88                       fallback goals
      Dmytro Riznyk  SHK  GK   10.6     0.85     uefa      0.00 3.74                                     
    Martin Baturina  COM MID   10.2     0.85    props      0.22 3.71                                     
   Maxence Caqueret  COM MID    8.7     0.85    props      0.16 3.69                                     
   Mykola Matvienko  SHK DEF   10.1     0.85  pos_avg      0.05 3.68                       fallback goals
       Marlon Gomes  SHK MID   11.3     0.85    props      0.13 3.68                                     
     Valeriy Bondar  SHK DEF   10.0     0.85    props      0.07 3.52                                     
    Jesús Rodríguez  COM MID    9.2     0.00     uefa      0.17 3.47 fallback goals; value via safety net
     Lucas Da Cunha  COM MID    9.8     0.85    props      0.19 3.46                                     
      Pablo Fornals  BET MID    9.5     0.85    props      0.10 3.44                                     
         Luis Milla  COM MID    9.6     0.85     uefa      0.12 3.31                       fallback goals
      Nino Marcelli  SLV MID    6.6     0.85     uefa      0.16 3.26                       fallback goals
     Robert Sánchez  COM  GK    7.3     0.85     uefa      0.00 3.21                                     
             Isaque  SHK MID   12.6     0.45    props      0.23 3.19                                     
      Álvaro Valles  BET  GK    7.3     0.85     uefa      0.00 3.19                                     
     Máximo Perrone  COM MID    9.9     0.45    props      0.07 3.17                                     
         Jean Butez  COM  GK    7.4     0.05     uefa      0.00 3.17                 value via safety net
