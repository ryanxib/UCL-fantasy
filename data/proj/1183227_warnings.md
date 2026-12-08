# Projection warnings, contest 1183227, 20261208T1916Z

- contest 1183227: pool pool_1183227_2026-12-08.csv, 355 players, 7 games, first kick-off 2026-12-08T20:00:00+00:00
- team markets fetched 20261208T1914Z: 7 games fitted
- UEFA MD1-4: 90 games; assists per goal 0.83, SoT per goal 2.87, own-goal share 0.036, yellows per team-game 1.72, bench sub-on rate 0.41
- UEFA link: 344 of 355 pool players linked
- player props fetched 20261208T1914Z
- WARNING BAR: goal anchor factor 0.59 (props v team xG disagree)
- WARNING FCB: goal anchor factor 0.55 (props v team xG disagree)
- WARNING MUN: goal anchor factor 0.57 (props v team xG disagree)
- WARNING NAP: goal anchor factor 0.57 (props v team xG disagree)
- WARNING SLA: goal anchor factor 0.54 (props v team xG disagree)
- card props calibration k = 0.77 (UEFA yellows per team-game / props sum per team)
- 355 pool players, 355 projected; goals from props 244, UEFA 103, position average 8
- FALLBACK clubs (no player props at all; goals shared by UEFA MD1-4 rates): ['ROM']
- expected starters with no anytime price in a priced game (10): Aleksey Batrakov (GAL), Dereck Kutesa (AEK), Luís Guilherme (SCP), Silas Andersen (SCP), Sergi Altimira (SCP), Issa Doumbia (SCP), Ismail Jakobs (GAL), Taylor Harwood-Bellis (AVL), Eduardo Felicissimo (SCP), Ibrahima Ba (SCP)
- team sums: player goals = team xG for all clubs

## Team anchors

      goals  team_xg  k_goal  k_ast
club                               
AEK    1.53     1.53    0.65   0.61
AVL    1.47     1.47    0.64   0.66
BAR    2.10     2.10    0.59   0.58
BRU    1.54     1.54    0.63   0.60
FCB    3.17     3.17    0.55   0.62
GAL    1.45     1.45    0.61   0.76
MCI    1.65     1.65    0.66   0.56
MUN    2.14     2.14    0.57   0.58
NAP    2.21     2.21    0.57   0.55
PSG    1.94     1.94    0.63   0.61
RBL    1.72     1.72    0.61   0.61
ROM    2.31     2.31    0.78   0.83
SCP    1.12     1.12    0.68   0.75
SLA    0.87     0.87    0.54   0.50

## Top 30

             player club pos  price  p_start src_goal  lam_goal   xp                                    notes
      Michael Olise  FCB MID   15.6      1.0    props      0.50 7.46                                         
      Donyell Malen  ROM FWD   13.3      1.0     uefa      0.78 7.14                           fallback goals
          Luis Díaz  FCB MID   15.0      1.0    props      0.48 6.56                                         
       Lamine Yamal  BAR MID   13.8      0.3     uefa      0.38 5.96 lineup 'refuted' unknown; fallback goals
           Raphinha  BAR MID   13.4      1.0    props      0.49 5.68                                         
       Lennart Karl  FCB MID   14.9      1.0    props      0.35 5.59                                         
       Matías Soulé  ROM MID   13.0      1.0     uefa      0.27 5.58                           fallback goals
     Erling Haaland  MCI FWD   10.4      1.0    props      0.51 5.49                                         
       Serge Gnabry  FCB MID   14.2      0.3    props      0.41 5.31                 lineup 'refuted' unknown
    Kevin De Bruyne  NAP MID   12.2      1.0    props      0.22 5.19                                         
        Tom Bischof  FCB MID   13.5      1.0    props      0.20 5.19                                         
    Bruno Fernandes  MUN MID   12.8      1.0    props      0.30 5.18                                         
      Mario Hermoso  ROM DEF   10.4      1.0     uefa      0.27 5.12                           fallback goals
     Rasmus Højlund  NAP FWD   12.4      1.0    props      0.38 5.03                                         
       Rodrigo Mora  ROM MID   12.4      1.0     uefa      0.18 5.00                           fallback goals
      Konrad Laimer  FCB DEF   12.9      0.3    props      0.18 4.97                 lineup 'refuted' unknown
       Bryan Mbeumo  MUN MID   12.1      1.0    props      0.32 4.93                                         
    Scott McTominay  NAP MID   12.7      1.0    props      0.28 4.88                                         
         Hiroki Ito  FCB DEF   12.0      1.0    props      0.08 4.87                                         
    Alphonso Davies  FCB DEF   12.8      0.0    props      0.31 4.84                     value via safety net
     Josip Stanisic  FCB DEF   12.5      1.0    props      0.08 4.84                                         
     Joshua Kimmich  FCB MID   13.6      1.0    props      0.13 4.84                                         
Aleksandar Pavlovic  FCB MID   12.0      1.0    props      0.15 4.73                                         
       Fermín López  BAR MID   12.6      1.0    props      0.23 4.64                                         
    Dayot Upamecano  FCB DEF   12.3      1.0    props      0.11 4.63                                         
    Nathaniel Brown  FCB DEF   12.4      0.0    props      0.23 4.63                     value via safety net
      Karim Adeyemi  BAR MID   12.9      1.0    props      0.23 4.62                                         
    Ousmane Dembélé  PSG FWD   12.0      1.0    props      0.39 4.62                                         
     Marten de Roon  ROM MID   11.9      0.0     uefa      0.20 4.61     fallback goals; value via safety net
       Paulo Dybala  ROM MID   12.1      0.0     uefa      0.19 4.61     fallback goals; value via safety net
