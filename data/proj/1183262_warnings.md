# Projection warnings, contest 1183262, 20261208T1623Z

- contest 1183262: pool pool_1183262_2026-12-08.csv, 101 players, 2 games, first kick-off 2026-12-09T17:45:00+00:00
- team markets fetched 20261208T1621Z: 18 games fitted
- UEFA MD1-4: 90 games; assists per goal 0.83, SoT per goal 2.87, own-goal share 0.036, yellows per team-game 1.72, bench sub-on rate 0.41
- UEFA link: 89 of 101 pool players linked
- player props fetched 20261208T1621Z
- WARNING BET: goal anchor factor 0.56 (props v team xG disagree)
- WARNING SLV: goal anchor factor 1.76 (props v team xG disagree)
- card props calibration k = 0.86 (UEFA yellows per team-game / props sum per team)
- 101 pool players, 101 projected; goals from props 54, UEFA 38, position average 9
- FALLBACK clubs (no player props at all; goals shared by UEFA MD1-4 rates): ['SLV']
- expected starters with no anytime price in a priced game (5): Cucho Hernández (BET), Mykola Matvienko (SHK), Luis Milla (COM), Jacobo Ramón (COM), Yegor Nazaryna (SHK)
- team sums: player goals = team xG for all clubs

## Team anchors

      goals  team_xg  k_goal  k_ast
club                               
BET    1.61     1.61    0.56   0.68
COM    1.63     1.63    0.70   0.58
SHK    1.98     1.98    0.72   0.70
SLV    1.06     1.06    1.76   1.82

## Top 30

             player club pos  price  p_start src_goal  lam_goal   xp                                notes
           Nico Paz  COM MID   10.9     0.85    props      0.30 5.06                                     
    Gleiker Mendoza  SHK MID   12.8     0.85    props      0.25 4.59                                     
     Lassina Traoré  SHK FWD   11.9     0.85    props      0.41 4.43                                     
            Alisson  SHK MID   12.7     0.85    props      0.29 4.40                                     
    Abde Ezzalzouli  BET MID   10.3     0.85    props      0.22 4.31                                     
             Antony  BET MID    9.8     0.85    props      0.20 4.20                                     
           Newerton  SHK MID   12.1     0.45    props      0.30 4.16                                     
         Kauã Elias  SHK FWD   12.2     0.00     uefa      0.12 4.11 fallback goals; value via safety net
     Oleg Ocheretko  SHK MID   11.4     0.85    props      0.17 4.00                                     
     Pedro Henrique  SHK DEF   10.2     0.85    props      0.06 3.98                                     
               Isco  BET MID   10.4     0.85    props      0.19 3.95                                     
    Cucho Hernández  BET FWD   10.1     0.85     uefa      0.42 3.87                       fallback goals
Anastasios Douvikas  COM FWD   10.7     0.85    props      0.38 3.83                                     
    Vinícius Tobias  SHK DEF   10.4     0.85    props      0.05 3.83                                     
       Marlon Gomes  SHK MID   11.3     0.85    props      0.15 3.78                                     
    Martin Baturina  COM MID   10.2     0.85    props      0.21 3.68                                     
   Maxence Caqueret  COM MID    8.7     0.85    props      0.16 3.67                                     
      Dmytro Riznyk  SHK  GK   10.6     0.85     uefa      0.00 3.65                                     
   Mykola Matvienko  SHK DEF   10.1     0.85  pos_avg      0.05 3.53                       fallback goals
      Pablo Fornals  BET MID    9.5     0.85    props      0.11 3.46                                     
    Jesús Rodríguez  COM MID    9.2     0.00     uefa      0.17 3.45 fallback goals; value via safety net
     Lucas Da Cunha  COM MID    9.8     0.85    props      0.19 3.44                                     
      Nino Marcelli  SLV MID    6.6     0.85     uefa      0.18 3.39                       fallback goals
     Valeriy Bondar  SHK DEF   10.0     0.85    props      0.08 3.37                                     
         Luis Milla  COM MID    9.6     0.85     uefa      0.11 3.30                       fallback goals
             Isaque  SHK MID   12.6     0.45    props      0.24 3.26                                     
     Robert Sánchez  COM  GK    7.3     0.85     uefa      0.00 3.22                                     
      Álvaro Valles  BET  GK    7.3     0.85     uefa      0.00 3.20                                     
         Jean Butez  COM  GK    7.4     0.05     uefa      0.00 3.19                 value via safety net
     Máximo Perrone  COM MID    9.9     0.45    props      0.07 3.16                                     
