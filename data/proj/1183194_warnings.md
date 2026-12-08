# Projection warnings, contest 1183194, 20261208T1623Z

- contest 1183194: pool pool_1183194_2026-12-08.csv, 107 players, 2 games, first kick-off 2026-12-08T17:45:00+00:00
- team markets fetched 20261208T1621Z: 18 games fitted
- UEFA MD1-4: 90 games; assists per goal 0.83, SoT per goal 2.87, own-goal share 0.036, yellows per team-game 1.72, bench sub-on rate 0.41
- UEFA link: 96 of 107 pool players linked
- player props fetched 20261208T1621Z
- WARNING FEY: goal anchor factor 1.51 (props v team xG disagree)
- card props calibration k = 0.77 (UEFA yellows per team-game / props sum per team)
- 107 pool players, 107 projected; goals from props 60, UEFA 38, position average 9
- FALLBACK clubs (no player props at all; goals shared by UEFA MD1-4 rates): ['FEY']
- expected starters with no anytime price in a priced game (3): Simen Kvia-Egeskog (VIK), Henrik Falchener (VIK), Umarali Rakhmonaliev (SABA)
- team sums: player goals = team xG for all clubs

## Team anchors

      goals  team_xg  k_goal  k_ast
club                               
FEY    1.71     1.71    1.51   1.50
SABA   0.89     0.89    0.67   0.71
VIK    2.04     2.04    0.74   0.70
VIL    3.06     3.06    0.66   0.66

## Top 30

              player club pos  price  p_start src_goal  lam_goal   xp                                notes
         Ayoze Pérez  VIL FWD   15.5     0.85    props      0.59 6.13                                     
  Georges Mikautadze  VIL FWD   15.7     0.45    props      0.73 6.06                                     
       Zlatko Tripic  VIK MID   11.0     0.85    props      0.36 5.81                                     
    Anis Hadj Moussa  FEY MID   10.8     0.85     uefa      0.37 5.36                       fallback goals
     Alberto Moleiro  VIL MID   14.5     0.85    props      0.35 5.33                                     
          Pape Gueye  VIL MID   14.2     0.85    props      0.33 5.33                                     
        Nicolas Pépé  VIL MID   14.8     0.45    props      0.46 5.26                                     
      Tajon Buchanan  VIL MID   15.2     0.85    props      0.36 5.14                                     
      Tani Oluwaseyi  VIL FWD   15.4     0.85    props      0.41 4.73                                     
  Peter Christiansen  VIK FWD   10.6     0.45    props      0.42 4.49                                     
    Santiago Mouriño  VIL DEF   12.3     0.85    props      0.09 4.44                                     
       Sergi Cardona  VIL DEF   12.1     0.85    props      0.10 4.44                                     
        Renato Veiga  VIL DEF   11.9     0.85    props      0.07 4.35                                     
         Logan Costa  VIL DEF   11.6     0.85    props      0.10 4.25                                     
      Gjivai Zechiël  FEY MID   10.7     0.85     uefa      0.26 4.19                       fallback goals
         Luiz Júnior  VIL  GK   12.4     0.85    props      0.03 4.16                                     
       Péter Gulácsi  VIL  GK   12.5     0.05     uefa      0.00 4.11                 value via safety net
        Erik Botheim  VIK FWD   10.5     0.85    props      0.38 4.08                                     
       Carlos Romero  VIL DEF   11.7     0.05    props      0.16 3.98                 value via safety net
Kristoffer Askildsen  VIK MID   10.0     0.85    props      0.15 3.96                                     
      Henrik Bjørdal  VIK MID    9.1     0.85    props      0.17 3.95                                     
         Pau Navarro  VIL DEF   11.8     0.05    props      0.06 3.92                 value via safety net
        Carlos Macià  VIL MID   11.6     0.85    props      0.13 3.79                                     
      Ilias Akhomach  VIL MID   13.7     0.05    props      0.27 3.78                 value via safety net
      Santi Comesaña  VIL MID   14.0     0.05    props      0.15 3.73                 value via safety net
       Nathan Saliba  VIL MID   13.0     0.00    props      0.24 3.70                 value via safety net
 Shaqueel van Persie  FEY FWD    9.4     0.85     uefa      0.34 3.58                       fallback goals
    Niklas Fuglestad  VIK MID    9.4     0.05    props      0.17 3.58                 value via safety net
          Ola Visted  VIK MID    9.2     0.05     uefa      0.13 3.56 fallback goals; value via safety net
         Nacho Ferri  FEY FWD   10.2     0.45     uefa      0.21 3.50                       fallback goals
