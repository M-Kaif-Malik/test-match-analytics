# Test Cricket dataset — inspection report

| table | rows | columns |
|---|---|---|
| matches | 2,537 | 40 |
| batting | 101,574 | 13 |
| bowling | 49,120 | 16 |
| fow | 78,728 | 7 |
| partnership | 81,223 | 13 |
| players | 6,701 | 11 |


## matches: 2,537 rows × 40 columns

Fully duplicated rows: 0

| column                      | dtype   |   missing % |   hidden missing |   unique | numbers stored as text   | non-numeric examples   | values with *   | examples                                                     |
|:----------------------------|:--------|------------:|-----------------:|---------:|:-------------------------|:-----------------------|:----------------|:-------------------------------------------------------------|
| TEST Match No               | int64   |         0   |                0 |     2537 |                          |                        |                 | 2378, 2383, 2384                                             |
| Match ID                    | int64   |         0   |                0 |     2537 |                          |                        |                 | 1183534, 1212542, 1213062                                    |
| Match Name                  | str     |         0   |                0 |      392 |                          |                        |                 | Australia Vs New Zealand 3Rd Test, Zimbabwe Vs Sri Lanka 2Nd |
| Series ID                   | int64   |         0   |                0 |      768 |                          |                        |                 | 1195334, 1212540, 60425                                      |
| Series Name                 | str     |         0   |                0 |      821 |                          |                        |                 | ICC World Test Championship  - 2019 (2019-2021), Sri Lanka i |
| Match Start Date            | str     |         0   |                0 |     2353 |                          |                        |                 | 2020-01-03, 2020-01-27, 2020-02-07                           |
| Match End Date              | str     |         0   |                0 |     2405 |                          |                        |                 | 2020-01-06, 2020-01-31, 2020-02-10                           |
| Match Format                | str     |         0   |                0 |        1 |                          |                        |                 | TEST                                                         |
| Team1 ID                    | int64   |         0   |                0 |       12 |                          |                        |                 | 2, 9, 25                                                     |
| Team1 Name                  | str     |         0   |                0 |       12 |                          |                        |                 | Australia, Zimbabwe, Bangladesh                              |
| Team1 Captain               | int64   |         0   |                0 |      325 |                          |                        |                 | 34747, 47206, 58225                                          |
| Innings1 Team1 Runs Scored  | int64   |         0   |                0 |      578 |                          |                        |                 | 454, 406, 233                                                |
| Innings1 Team1 Wickets Fell | int64   |         0   |                0 |       10 |                          |                        |                 | 10, 7, 8                                                     |
| Innings1 Team1 Extras Rec   | int64   |         0   |                0 |       61 |                          |                        |                 | 8, 12, 10                                                    |
| Innings2 Team1 Runs Scored  | float64 |        13   |                0 |      481 |                          |                        |                 | 217.0, 247.0, 168.0                                          |
| Innings2 Team1 Wickets Fell | float64 |        13   |                0 |       11 |                          |                        |                 | 2.0, 7.0, 10.0                                               |
| Innings2 Team1 Extras Rec   | float64 |        13   |                0 |       57 |                          |                        |                 | 7.0, 21.0, 2.0                                               |
| Team2 ID                    | int64   |         0   |                0 |       13 |                          |                        |                 | 5, 8, 7                                                      |
| Team2 Name                  | str     |         0   |                0 |       13 |                          |                        |                 | New Zealand, Sri Lanka, Pakistan                             |
| Team2 Captain               | int64   |         0   |                0 |      317 |                          |                        |                 | 59148, 48988, 11475                                          |
| Innings1 Team2 Runs Scored  | float64 |         0.7 |                0 |      582 |                          |                        |                 | 256.0, 293.0, 445.0                                          |
| Innings1 Team2 Wickets Fell | float64 |         0.7 |                0 |       11 |                          |                        |                 | 10.0, 9.0, 8.0                                               |
| Innings1 Team2 Extras Rec   | float64 |         0.7 |                0 |       67 |                          |                        |                 | 11.0, 19.0, 7.0                                              |
| Innings2 Team2 Runs Scored  | float64 |        22.3 |                0 |      419 |                          |                        |                 | 136.0, 204.0, 166.0                                          |
| Innings2 Team2 Wickets Fell | float64 |        22.3 |                0 |       11 |                          |                        |                 | 9.0, 3.0, 4.0                                                |
| Innings2 Team2 Extras Rec   | float64 |        22.3 |                0 |       51 |                          |                        |                 | 4.0, 3.0, 23.0                                               |
| Match Venue (Stadium)       | str     |         0   |                0 |      151 |                          |                        |                 | Sydney Cricket Ground, Harare Sports Club, Rawalpindi Cricke |
| Match Venue (City)          | str     |         0   |                0 |       92 |                          |                        |                 | Sydney, Harare, Rawalpindi                                   |
| Match Venue (Country)       | str     |         0   |                0 |       12 |                          |                        |                 | Australia, Zimbabwe, Pakistan                                |
| Umpire 1                    | str     |         0   |                0 |      340 |                          |                        |                 | Aleem Dar, CB Gaffaney, Daud Khan                            |
| Umpire 2                    | str     |         0   |                0 |      354 |                          |                        |                 | M Erasmus, Nitin Menon, NJ Llong                             |
| Match Referee               | str     |        46.4 |                0 |       52 |                          |                        |                 | RB Richardson, J Srinath, JJ Crowe                           |
| Toss Winner                 | str     |         0   |                0 |       12 |                          |                        |                 | Australia, Zimbabwe, Pakistan                                |
| Toss Winner Choice          | str     |         0   |                0 |        2 |                          |                        |                 | bat, bowl                                                    |
| Match Winner                | str     |        31.1 |                0 |       12 |                          |                        |                 | Australia, Pakistan, New Zealand                             |
| Match Result Text           | str     |         0   |                0 |     1058 |                          |                        |                 | Australia won by 279 runs, Match drawn, Pakistan won by an i |
| MOM Player                  | float64 |        35.6 |                0 |      538 |                          |                        |                 | 78285.0, 52319.0, 103399.0                                   |
| Team1 Playing 11            | str     |         0   |                0 |     2441 |                          |                        |                 | ['48739', '54337', '78285', '50281', '49024', '66190', '3474 |
| Team2 Playing 11            | str     |         0   |                0 |     2466 |                          |                        |                 | ['59148', '61839', '51094', '44930', '80639', '47492', '4723 |
| Debut Players               | str     |         0   |                0 |     1564 |                          |                        |                 | ['80639'], ['55145'], ['80555']                              |

**Values of `Team1 Name`:**
| Team1 Name   |   count |
|:-------------|--------:|
| England      |     552 |
| Australia    |     460 |
| India        |     286 |
| West Indies  |     254 |
| South Africa |     228 |
| New Zealand  |     225 |
| Pakistan     |     214 |
| Sri Lanka    |     161 |
| Bangladesh   |      82 |
| Zimbabwe     |      65 |
| Afghanistan  |       6 |
| Ireland      |       4 |

**Values of `Team2 Name`:**
| Team2 Name   |   count |
|:-------------|--------:|
| England      |     519 |
| Australia    |     406 |
| West Indies  |     321 |
| India        |     293 |
| New Zealand  |     245 |
| Pakistan     |     242 |
| South Africa |     236 |
| Sri Lanka    |     155 |
| Bangladesh   |      60 |
| Zimbabwe     |      52 |
| Ireland      |       4 |
| Afghanistan  |       3 |
| ICC World XI |       1 |

**Values of `Match Venue (Country)`:**
| Match Venue (Country)   |   count |
|:------------------------|--------:|
| England                 |     553 |
| Australia               |     445 |
| India                   |     291 |
| West Indies             |     263 |
| South Africa            |     250 |
| New Zealand             |     232 |
| Pakistan                |     157 |
| Sri Lanka               |     157 |
| Bangladesh              |      85 |
| Zimbabwe                |      65 |
| United Arab Emirates    |      38 |
| Ireland                 |       1 |

**Values of `Toss Winner`:**
| Toss Winner   |   count |
|:--------------|--------:|
| England       |     527 |
| Australia     |     438 |
| West Indies   |     299 |
| India         |     285 |
| New Zealand   |     232 |
| South Africa  |     221 |
| Pakistan      |     215 |
| Sri Lanka     |     173 |
| Bangladesh    |      72 |
| Zimbabwe      |      66 |
| Afghanistan   |       5 |
| Ireland       |       4 |

**Values of `Toss Winner Choice`:**
| Toss Winner Choice   |   count |
|:---------------------|--------:|
| bat                  |    1841 |
| bowl                 |     696 |

**Values of `Match Winner`:**
| Match Winner   |   count |
|:---------------|--------:|
| nan            |     790 |
| Australia      |     414 |
| England        |     392 |
| West Indies    |     183 |
| India          |     178 |
| South Africa   |     178 |
| Pakistan       |     148 |
| New Zealand    |     115 |
| Sri Lanka      |     103 |
| Bangladesh     |      19 |
| Zimbabwe       |      13 |
| Afghanistan    |       3 |
| Ireland        |       1 |

**Numeric summary (after converting text to numbers):**
|                             |   count |   min |   50% |              max |
|:----------------------------|--------:|------:|------:|-----------------:|
| TEST Match No               |    2537 |     1 |  1269 |   2537           |
| Match ID                    |    2537 | 62387 | 63655 |      1.41983e+06 |
| Series ID                   |    2537 | 60260 | 60609 |      1.41607e+06 |
| Team1 ID                    |    2537 |     1 |     4 |     40           |
| Team1 Captain               |    2537 |     3 |  1765 |  79159           |
| Innings1 Team1 Runs Scored  |    2537 |     7 |   310 |    903           |
| Innings1 Team1 Wickets Fell |    2537 |     0 |    10 |     10           |
| Innings1 Team1 Extras Rec   |    2537 |     0 |    15 |     64           |
| Innings2 Team1 Runs Scored  |    2207 |     0 |   233 |    680           |
| Innings2 Team1 Wickets Fell |    2207 |     0 |    10 |     10           |
| Innings2 Team1 Extras Rec   |    2207 |     0 |    13 |     68           |
| Team2 ID                    |    2537 |     1 |     4 |    140           |
| Team2 Captain               |    2537 |     3 |  1765 |  76625           |
| Innings1 Team2 Runs Scored  |    2519 |     0 |   296 |    952           |
| Innings1 Team2 Wickets Fell |    2519 |     0 |    10 |     10           |
| Innings1 Team2 Extras Rec   |    2519 |     0 |    16 |     76           |
| Innings2 Team2 Runs Scored  |    1971 |     0 |   175 |    657           |
| Innings2 Team2 Wickets Fell |    1971 |     0 |     8 |     10           |
| Innings2 Team2 Extras Rec   |    1971 |     0 |    10 |     61           |
| MOM Player                  |    1633 |  1215 |  4376 | 114592           |


## batting: 101,574 rows × 13 columns

Fully duplicated rows: 0

| column     | dtype   |   missing % |   hidden missing |   unique | numbers stored as text   | non-numeric examples   | values with *   | examples                        |
|:-----------|:--------|------------:|-----------------:|---------:|:-------------------------|:-----------------------|:----------------|:--------------------------------|
| Match ID   | int64   |         0   |                0 |     2537 |                          |                        |                 | 1213062, 1198242, 1214666       |
| innings    | int64   |         0   |                0 |        4 |                          |                        |                 | 1, 2, 3                         |
| team       | str     |         0   |                0 |       13 |                          |                        |                 | Bangladesh, Pakistan, Zimbabwe  |
| batsman    | int64   |         0   |                0 |     3176 |                          |                        |                 | 48391, 80555, 70872             |
| runs       | float64 |        11.2 |                0 |      307 |                          |                        |                 | 3.0, 0.0, 44.0                  |
| balls      | float64 |        32.7 |                0 |      515 |                          |                        |                 | 5.0, 2.0, 110.0                 |
| fours      | float64 |        21   |                0 |       48 |                          |                        |                 | 0.0, 6.0, 5.0                   |
| sixes      | float64 |        11.2 |                0 |       13 |                          |                        |                 | 0.0, 1.0, 2.0                   |
| strikeRate | float64 |        11.2 |                0 |     5934 |                          |                        |                 | 60.0, 0.0, 40.0                 |
| isOut      | bool    |         0   |                0 |        2 |                          |                        |                 | True, False                     |
| wicketType | str     |         0   |            11369 |       12 |                          |                        |                 | lbw, caught, bowled             |
| fielders   | str     |        40.4 |                0 |     3149 |                          |                        |                 | ['53493'], ['54018'], ['45170'] |
| bowler     | float64 |        69   |                0 |      748 |                          |                        |                 | 59220.0, 95855.0, 103399.0      |

**Values of `team`:**
| team         |   count |
|:-------------|--------:|
| England      |   21241 |
| Australia    |   17391 |
| West Indies  |   11528 |
| India        |   11297 |
| New Zealand  |    9504 |
| South Africa |    9328 |
| Pakistan     |    9009 |
| Sri Lanka    |    6358 |
| Bangladesh   |    3047 |
| Zimbabwe     |    2475 |
| Afghanistan  |     198 |
| Ireland      |     176 |
| ICC World XI |      22 |

**Values of `wicketType`:**
| wicketType            |   count |
|:----------------------|--------:|
| caught                |   46374 |
| bowled                |   16249 |
| lbw                   |   11575 |
| not out               |   11500 |
| DNB                   |   11369 |
| run out               |    2622 |
| stumping              |    1565 |
| hitwicket             |     164 |
| retired not out       |     145 |
| handled the ball      |       7 |
| retired out           |       2 |
| obstructing the field |       2 |

**Numeric summary (after converting text to numbers):**
|            |   count |   min |      50% |              max |
|:-----------|--------:|------:|---------:|-----------------:|
| Match ID   |  101574 | 62387 | 63666.5  |      1.41983e+06 |
| innings    |  101574 |     1 |     2    |      4           |
| batsman    |  101574 |     1 |  1945    | 114592           |
| runs       |   90205 |     0 |    13    |    400           |
| balls      |   68343 |     0 |    32    |    847           |
| fours      |   80264 |     0 |     1    |     52           |
| sixes      |   90167 |     0 |     0    |     12           |
| strikeRate |   90205 |     0 |    29.41 |    600           |


## bowling: 49,120 rows × 16 columns

Fully duplicated rows: 0

| column     | dtype   |   missing % |   hidden missing |   unique | numbers stored as text   | non-numeric examples   | values with *   | examples                      |
|:-----------|:--------|------------:|-----------------:|---------:|:-------------------------|:-----------------------|:----------------|:------------------------------|
| Match ID   | int64   |         0   |                0 |     2537 |                          |                        |                 | 1198242, 1214666, 1198241     |
| innings    | int64   |         0   |                0 |        4 |                          |                        |                 | 1, 2, 3                       |
| team       | str     |         0   |                0 |       13 |                          |                        |                 | England, Pakistan, Bangladesh |
| opposition | str     |         0   |                0 |       13 |                          |                        |                 | Pakistan, England, Zimbabwe   |
| bowler id  | int64   |         0   |                0 |     2347 |                          |                        |                 | 10829, 48440, 72103           |
| overs      | float64 |         0   |                0 |      488 |                          |                        |                 | 27.0, 27.2, 18.0              |
| balls      | int64   |         0   |                0 |      424 |                          |                        |                 | 162, 164, 108                 |
| maidens    | int64   |         0   |                0 |       46 |                          |                        |                 | 5, 9, 3                       |
| conceded   | int64   |         0   |                0 |      228 |                          |                        |                 | 60, 56, 44                    |
| wickets    | int64   |         0   |                0 |       11 |                          |                        |                 | 3, 4, 1                       |
| economy    | float64 |         0   |                0 |      730 |                          |                        |                 | 2.22, 2.04, 2.44              |
| dots       | float64 |        58.9 |                0 |      299 |                          |                        |                 | 132.0, 135.0, 82.0            |
| fours      | float64 |        58.9 |                0 |       32 |                          |                        |                 | 7.0, 5.0, 3.0                 |
| sixes      | float64 |        58.9 |                0 |       11 |                          |                        |                 | 0.0, 2.0, 1.0                 |
| wides      | int64   |         0   |                0 |       11 |                          |                        |                 | 0, 1, 2                       |
| noballs    | int64   |         0   |                0 |       22 |                          |                        |                 | 1, 0, 2                       |

**Values of `team`:**
| team         |   count |
|:-------------|--------:|
| England      |   10263 |
| Australia    |    8576 |
| West Indies  |    5917 |
| India        |    5574 |
| South Africa |    4509 |
| New Zealand  |    4360 |
| Pakistan     |    4310 |
| Sri Lanka    |    3008 |
| Bangladesh   |    1340 |
| Zimbabwe     |    1094 |
| Afghanistan  |      88 |
| Ireland      |      71 |
| ICC World XI |      10 |

**Values of `opposition`:**
| opposition   |   count |
|:-------------|--------:|
| England      |   10147 |
| Australia    |    8296 |
| India        |    5620 |
| West Indies  |    5480 |
| New Zealand  |    4651 |
| South Africa |    4570 |
| Pakistan     |    4383 |
| Sri Lanka    |    3087 |
| Bangladesh   |    1459 |
| Zimbabwe     |    1234 |
| Afghanistan  |     103 |
| Ireland      |      81 |
| ICC World XI |       9 |

**Numeric summary (after converting text to numbers):**
|           |   count |   min |      50% |              max |
|:----------|--------:|------:|---------:|-----------------:|
| Match ID  |   49120 | 62387 | 63668    |      1.41983e+06 |
| innings   |   49120 |     1 |     2    |      4           |
| bowler id |   49120 |     2 |  1951    | 114592           |
| overs     |   49120 |     0 |    16    |    102.1         |
| balls     |   49120 |     0 |    96    |    588           |
| maidens   |   49120 |     0 |     3    |     56           |
| conceded  |   49120 |     0 |    44    |    298           |
| wickets   |   49120 |     0 |     1    |     10           |
| economy   |   49120 |     0 |     2.79 |     36           |
| wides     |   49120 |     0 |     0    |     12           |
| noballs   |   49120 |     0 |     0    |     21           |


## fow: 78,728 rows × 7 columns

Fully duplicated rows: 0

| column   | dtype   |   missing % |   hidden missing |   unique | numbers stored as text   | non-numeric examples   | values with *   | examples                     |
|:---------|:--------|------------:|-----------------:|---------:|:-------------------------|:-----------------------|:----------------|:-----------------------------|
| Match ID | int64   |         0   |                0 |     2537 |                          |                        |                 | 1225247, 1214666, 1183534    |
| innings  | int64   |         0   |                0 |        4 |                          |                        |                 | 1, 2, 3                      |
| team     | str     |         0   |                0 |       13 |                          |                        |                 | England, Zimbabwe, Australia |
| player   | float64 |         0   |                0 |     3087 |                          |                        |                 | 65480.0, 46925.0, 59611.0    |
| wicket   | float64 |         0   |                0 |       11 |                          |                        |                 | 1.0, 2.0, 3.0                |
| over     | float64 |        53.8 |                0 |     1168 |                          |                        |                 | 1.4, 23.2, 25.4              |
| runs     | float64 |         0   |                0 |      704 |                          |                        |                 | 0.0, 48.0, 51.0              |

**Values of `team`:**
| team         |   count |
|:-------------|--------:|
| England      |   16350 |
| Australia    |   13155 |
| West Indies  |    9011 |
| India        |    8683 |
| New Zealand  |    7443 |
| South Africa |    7224 |
| Pakistan     |    6898 |
| Sri Lanka    |    4952 |
| Bangladesh   |    2609 |
| Zimbabwe     |    2063 |
| Afghanistan  |     162 |
| Ireland      |     154 |
| ICC World XI |      20 |
| nan          |       4 |

**Numeric summary (after converting text to numbers):**
|          |   count |   min |   50% |              max |
|:---------|--------:|------:|------:|-----------------:|
| Match ID |   78728 | 62387 | 63676 |      1.41983e+06 |
| innings  |   78728 |     1 |     2 |      4           |
| player   |   78724 |     1 |  1952 | 114592           |
| wicket   |   78724 |     0 |     5 |     10           |
| runs     |   78724 |     0 |   149 |    924           |


## partnership: 81,223 rows × 13 columns

Fully duplicated rows: 0

| column            | dtype   |   missing % |   hidden missing |   unique | numbers stored as text   | non-numeric examples   | values with *   | examples                       |
|:------------------|:--------|------------:|-----------------:|---------:|:-------------------------|:-----------------------|:----------------|:-------------------------------|
| Match ID          | int64   |           0 |                0 |     2537 |                          |                        |                 | 1214666, 1198242, 1212542      |
| innings           | int64   |           0 |                0 |        4 |                          |                        |                 | 1, 2, 3                        |
| for wicket        | int64   |           0 |                0 |       13 |                          |                        |                 | 1, 2, 3                        |
| team              | str     |           0 |                0 |       13 |                          |                        |                 | Zimbabwe, Bangladesh, Pakistan |
| opposition        | str     |           0 |                0 |       13 |                          |                        |                 | Bangladesh, Zimbabwe, England  |
| player1           | int64   |           0 |                0 |     2373 |                          |                        |                 | 49118, 47205, 45253            |
| player2           | int64   |           0 |                0 |     3074 |                          |                        |                 | 62298, 49118, 47205            |
| player1 runs      | int64   |           0 |                0 |      186 |                          |                        |                 | 4, 45, 10                      |
| player2 runs      | int64   |           0 |                0 |      189 |                          |                        |                 | 2, 60, 6                       |
| player1 balls     | int64   |           0 |                0 |      286 |                          |                        |                 | 24, 113, 11                    |
| player2 balls     | int64   |           0 |                0 |      288 |                          |                        |                 | 24, 128, 4                     |
| partnership runs  | int64   |           0 |                0 |      366 |                          |                        |                 | 7, 111, 16                     |
| partnership balls | int64   |           0 |                0 |      534 |                          |                        |                 | 48, 241, 15                    |

**Values of `team`:**
| team         |   count |
|:-------------|--------:|
| England      |   16873 |
| Australia    |   13600 |
| West Indies  |    9288 |
| India        |    8995 |
| New Zealand  |    7689 |
| South Africa |    7445 |
| Pakistan     |    7144 |
| Sri Lanka    |    5102 |
| Bangladesh   |    2643 |
| Zimbabwe     |    2102 |
| Afghanistan  |     165 |
| Ireland      |     157 |
| ICC World XI |      20 |

**Values of `opposition`:**
| opposition   |   count |
|:-------------|--------:|
| England      |   17552 |
| Australia    |   14955 |
| West Indies  |    9278 |
| India        |    9048 |
| South Africa |    7603 |
| Pakistan     |    7219 |
| New Zealand  |    7024 |
| Sri Lanka    |    4898 |
| Bangladesh   |    1820 |
| Zimbabwe     |    1571 |
| Afghanistan  |     134 |
| Ireland      |     101 |
| ICC World XI |      20 |

**Numeric summary (after converting text to numbers):**
|                   |   count |   min |   50% |              max |
|:------------------|--------:|------:|------:|-----------------:|
| Match ID          |   81223 | 62387 | 63673 |      1.41983e+06 |
| innings           |   81223 |     1 |     2 |      4           |
| for wicket        |   81223 |     1 |     5 |     13           |
| player1           |   81223 |     1 |  1877 | 106855           |
| player2           |   81223 |     3 |  2024 | 114592           |
| player1 runs      |   81223 |     0 |     0 |    309           |
| player2 runs      |   81223 |     0 |     0 |    285           |
| player1 balls     |   81223 |     0 |     0 |    498           |
| player2 balls     |   81223 |     0 |     0 |    452           |
| partnership runs  |   81223 |     0 |    17 |    624           |
| partnership balls |   81223 |     0 |     0 |    950           |


## players: 6,701 rows × 11 columns

Fully duplicated rows: 0

| column           | dtype   |   missing % |   hidden missing |   unique | numbers stored as text   | non-numeric examples   | values with *   | examples                                                     |
|:-----------------|:--------|------------:|-----------------:|---------:|:-------------------------|:-----------------------|:----------------|:-------------------------------------------------------------|
| player_id        | int64   |         0   |                0 |     6701 |                          |                        |                 | 93957, 2182, 48391                                           |
| player_object_id | int64   |         0   |                0 |     6701 |                          |                        |                 | 1046619, 51462, 56194                                        |
| player_name      | str     |         0   |                0 |     6627 |                          |                        |                 | Avinash Pai, Sherwin Campbell, Tamim Iqbal                   |
| dob              | str     |         0.4 |                0 |     5796 |                          |                        |                 | 1982-01-24, 1970-11-01, 1989-03-20                           |
| dod              | str     |        81.2 |                0 |     1231 |                          |                        |                 | 1944-06-26, 2020-04-06, 1954-05-10                           |
| gender           | str     |         0   |                0 |        2 |                          |                        |                 | M, F                                                         |
| batting_style    | str     |         1.4 |                0 |        2 |                          |                        |                 | right-hand bat, left-hand bat                                |
| bowling_style    | str     |        17.2 |                0 |       20 |                          |                        |                 | right-arm offbreak, right-arm medium, legbreak               |
| country_id       | float64 |         0   |                0 |      104 |                          |                        |                 | 18.0, 4.0, 25.0                                              |
| image_url        | str     |        44   |                0 |     3749 |                          |                        |                 | https://img1.hscicdn.com/image/upload/f_auto,t_ds_w_1280,q_8 |
| image_metadata   | str     |        44   |                0 |     3753 |                          |                        |                 | {'id': 326616, 'url': '/db/PICTURES/CMS/326600/326616.4.jpg' |

**Values of `gender`:**
| gender   |   count |
|:---------|--------:|
| M        |    6700 |
| F        |       1 |

**Values of `batting_style`:**
| batting_style   |   count |
|:----------------|--------:|
| right-hand bat  |    5416 |
| left-hand bat   |    1192 |
| nan             |      93 |

**Values of `bowling_style`:**
| bowling_style          |   count |
|:-----------------------|--------:|
| right-arm medium       |    1402 |
| nan                    |    1154 |
| right-arm offbreak     |    1046 |
| right-arm medium-fast  |     636 |
| right-arm fast-medium  |     629 |
| slow left-arm orthodox |     519 |
| legbreak               |     356 |
| right-arm fast         |     265 |
| legbreak googly        |     195 |
| left-arm medium        |     144 |
| left-arm fast-medium   |     115 |
| left-arm medium-fast   |      92 |
| right-arm bowler       |      51 |
| left-arm wrist-spin    |      30 |
| right-arm slow         |      26 |
| left-arm fast          |      22 |
| right-arm slow-medium  |       6 |
| left-arm bowler        |       5 |
| left-arm slow          |       5 |
| left-arm slow-medium   |       2 |
| (unknown arm) slow     |       1 |

**Numeric summary (after converting text to numbers):**
|                  |   count |   min |    50% |              max |
|:-----------------|--------:|------:|-------:|-----------------:|
| player_id        |    6701 |     1 |  49032 | 116530           |
| player_object_id |    6701 |  3931 | 230551 |      1.41189e+06 |
| country_id       |    6699 |     1 |      8 |   6557           |


## Matches: dates, keys and redundant columns

- `Match Start Date`: earliest 1877-03-15 00:00:00, latest 2024-03-30 00:00:00, failed to parse: 0 (examples of raw values: ['2020-01-03', '2020-01-27', '2020-02-07'])
- `Match End Date`: earliest 1877-03-19 00:00:00, latest 2024-04-03 00:00:00, failed to parse: 0 (examples of raw values: ['2020-01-06', '2020-01-31', '2020-02-10'])
- Match length (days): {2: 22, 3: 254, 4: 535, 5: 1088, 6: 561, 7: 66, 8: 7, 9: 2, 10: 1, 12: 1}

**Matches per decade:**
|   Match Start Date |   count |
|-------------------:|--------:|
|               1870 |       3 |
|               1880 |      29 |
|               1890 |      32 |
|               1900 |      41 |
|               1910 |      29 |
|               1920 |      51 |
|               1930 |      89 |
|               1940 |      45 |
|               1950 |     164 |
|               1960 |     186 |
|               1970 |     198 |
|               1980 |     266 |
|               1990 |     347 |
|               2000 |     464 |
|               2010 |     433 |
|               2020 |     160 |

- Duplicate `Match ID`: 0
- Constant column (redundant): `Match Format` = ['TEST']

**All team names (check for inconsistent spellings):**
|              |   count |
|:-------------|--------:|
| England      |    1071 |
| Australia    |     866 |
| India        |     579 |
| West Indies  |     575 |
| New Zealand  |     470 |
| South Africa |     464 |
| Pakistan     |     456 |
| Sri Lanka    |     316 |
| Bangladesh   |     142 |
| Zimbabwe     |     117 |
| Afghanistan  |       9 |
| Ireland      |       8 |
| ICC World XI |       1 |

- Example `Team1 Playing 11`: ['48739', '54337', '78285', '50281', '49024', '66190', '34747', '50781', '64244', '53330', '50724']

- Example `Debut Players`: ['80639']

- Example `Team1 Captain`: 34747

- Example `MOM Player`: 78285.0

**Result text patterns (numbers replaced by N):**
| Match Result Text                                      |   count |
|:-------------------------------------------------------|--------:|
| Match drawn                                            |     788 |
| Australia won by ...                                   |     414 |
| England won by ...                                     |     391 |
| West Indies won by ...                                 |     183 |
| India won by ...                                       |     178 |
| South Africa won by ...                                |     178 |
| Pakistan won by ...                                    |     148 |
| New Zealand won by ...                                 |     115 |
| Sri Lanka won by ...                                   |     103 |
| Bangladesh won by ...                                  |      19 |
| Zimbabwe won by ...                                    |      13 |
| Afghanistan won by ...                                 |       3 |
| Match tied                                             |       2 |
| England awarded the match (opposition refused to play) |       1 |
| Ireland won by ...                                     |       1 |

- Toss Winner values look like: <StringArray>
['Australia', 'Zimbabwe', 'Pakistan', 'England']
Length: 4, dtype: str
- Match Winner values look like: <StringArray>
['Australia', 'Pakistan', 'New Zealand', 'England']
Length: 4, dtype: str


## Linking: Match ID across tables

| table | rows | distinct Match IDs | IDs not found in matches (orphans) | matches with no rows here |
|---|---|---|---|---|
| batting | 101,574 | 2,537 | 0 | 0 |
| bowling | 49,120 | 2,537 | 0 | 0 |
| fow | 78,728 | 2,537 | 0 | 0 |
| partnership | 81,223 | 2,537 | 0 | 0 |


## Linking: which player ID do the other tables use?

players_info: 6,701 player_id values, duplicate player_id: 0

| table.column | example values | % match player_id | % match player_object_id | % match player_name |
|---|---|---|---|---|
| batting.batsman | 48391, 80555, 70872 | 99.8% | 2.0% | 0.0% |
| batting.bowler | 59220.0, 95855.0, 103399.0 | 99.8% | 2.8% | 0.0% |
| batting.fielders | ['53493'], ['54018'], ['45170'] | 0.0% | 0.0% | 0.0% |
| bowling.bowler id | 10829, 48440, 72103 | 99.8% | 1.4% | 0.0% |
| fow.player | 65480.0, 46925.0, 59611.0 | 99.9% | 2.0% | 0.0% |
| partnership.player1 | 49118, 47205, 45253 | 99.9% | 2.1% | 0.0% |
| partnership.player2 | 62298, 49118, 47205 | 99.8% | 1.8% | 0.0% |

→ The column with ~100% in one of the last three columns tells you how to join to players_info.


## Derivable columns (redundant?)

- batting `strikeRate` = runs/balls×100 for 100.0% of rows where both exist
- batting `isOut` values: {True: 78560, False: 23014}
- bowling `economy` = conceded/overs (overs like 12.3 = 12 overs 3 balls) for 91.0% of rows
- bowling `balls` derivable from `overs` (6-ball overs) for 90.9% of rows (old matches may use 8-ball overs!)
- partnership runs = player1 + player2 runs exactly for 26.3% of rows; median difference (extras) = 5.0


## How data detail changes over time (non-missing % by decade)


**batting:**
|   decade |   balls |   fours |   sixes |   strikeRate |
|---------:|--------:|--------:|--------:|-------------:|
|     1870 |      28 |      51 |      91 |           91 |
|     1880 |      19 |      77 |      93 |           93 |
|     1890 |       1 |      46 |      94 |           94 |
|     1900 |       3 |      58 |      92 |           92 |
|     1910 |      35 |      53 |      93 |           93 |
|     1920 |      28 |      57 |      88 |           88 |
|     1930 |      27 |      50 |      87 |           87 |
|     1940 |      26 |      47 |      87 |           87 |
|     1950 |       6 |      53 |      88 |           89 |
|     1960 |      26 |      66 |      88 |           88 |
|     1970 |      61 |      78 |      88 |           88 |
|     1980 |      79 |      81 |      87 |           87 |
|     1990 |      89 |      89 |      89 |           89 |
|     2000 |      89 |      89 |      89 |           89 |
|     2010 |      90 |      90 |      90 |           90 |
|     2020 |      89 |      89 |      89 |           89 |

**bowling:**
|   decade |   maidens |   dots |   wides |   noballs |   balls |
|---------:|----------:|-------:|--------:|----------:|--------:|
|     1870 |       100 |      0 |     100 |       100 |     100 |
|     1880 |       100 |      0 |     100 |       100 |     100 |
|     1890 |       100 |      0 |     100 |       100 |     100 |
|     1900 |       100 |      0 |     100 |       100 |     100 |
|     1910 |       100 |      0 |     100 |       100 |     100 |
|     1920 |       100 |      0 |     100 |       100 |     100 |
|     1930 |       100 |      0 |     100 |       100 |     100 |
|     1940 |       100 |      0 |     100 |       100 |     100 |
|     1950 |       100 |      0 |     100 |       100 |     100 |
|     1960 |       100 |      0 |     100 |       100 |     100 |
|     1970 |       100 |      0 |     100 |       100 |     100 |
|     1980 |       100 |      0 |     100 |       100 |     100 |
|     1990 |       100 |      5 |     100 |       100 |     100 |
|     2000 |       100 |     90 |     100 |       100 |     100 |
|     2010 |       100 |    100 |     100 |       100 |     100 |
|     2020 |       100 |    100 |     100 |       100 |     100 |

**partnership:**
|   decade |   partnership balls |
|---------:|--------------------:|
|     1870 |                 100 |
|     1880 |                 100 |
|     1890 |                 100 |
|     1900 |                 100 |
|     1910 |                 100 |
|     1920 |                 100 |
|     1930 |                 100 |
|     1940 |                 100 |
|     1950 |                 100 |
|     1960 |                 100 |
|     1970 |                 100 |
|     1980 |                 100 |
|     1990 |                 100 |
|     2000 |                 100 |
|     2010 |                 100 |
|     2020 |                 100 |


## players_info: privacy / redundant columns

- `gender`: 100% filled, 2 unique, e.g. ['M', 'F']
- `image_url`: 56% filled, 3749 unique, e.g. ['https://img1.hscicdn.com/image/upload/f_auto,t_ds_w_1280,q_80/lsci/db/PICTURES/CMS/326600/326616.4.jpg', 'https://img1.hscicdn.com/image/upload/f_auto,t_ds_w_1280,q_80/lsci/db/PICTURES/CMS/303100/303166.jpg']
- `image_metadata`: 56% filled, 3753 unique, e.g. ["{'id': 326616, 'url': '/db/PICTURES/CMS/326600/326616.4.jpg', 'slug': 'sherwin-campbell-player-portrait', 'width': 160, 'credit': 'Getty Images', 'height': 254, 'caption': 'Sherwin Campbell, player portrait', 'objectId': 1275842, 'peerUrls': None, 'longCaption': 'Sherwin Campbell, player portrait', 'photographer': None}", "{'id': 303166, 'url': '/db/PICTURES/CMS/303100/303166.jpg', 'slug': 'tamim-iqbal-portrait', 'width': 160, 'credit': 'Getty Images', 'height': 201, 'caption': 'Tamim Iqbal portrait', 'objectId': 1221600, 'peerUrls': None, 'longCaption': 'Tamim Iqbal portrait, April 2020', 'photographer': None}"]
- `dod`: 19% filled, 1231 unique, e.g. ['1944-06-26', '2020-04-06']
- `dob`: 100% filled, 5796 unique, e.g. ['1982-01-24', '1970-11-01']
