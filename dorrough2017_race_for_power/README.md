# Dorrough, Glöckner & Lee (2017): race for power in public goods games with punishment

Dorrough, A. R., Glöckner, A., & Lee, B. (2017). Race for power in public good games with unequal, unstable
punishment power. *Journal of Behavioral Decision Making, 30*(2), 582–609. https://doi.org/10.1002/bdm.1976

Data and materials: OSF project [3qp7t](https://osf.io/3qp7t/) (no license stated).

**Question:** when the strongest punisher is whoever has earned most so far, do people punish to win that power, and
does this hurt cooperation?

| File | Experiment | Participants | Groups | Contributions | Punishment decisions |
|---|---|---|---|---|---|
| `processed_data/exp1.csv` | Experiment 1, part 1 of sessions 1, 3, 5, 7, 9 | 56 | 14 | 560 | 560 |
| `processed_data/exp2.csv` | Experiment 2 (4 treatments × 32) | 128 | 32 | 1,280 | 1,280 |
| `processed_data/exp3.csv` | Experiment 3 (4 treatments × 48) | 192 | 48 | 1,920 | 1,920 |

## Design

- **Setting:** German lab study, BoXS software, paper instructions in German. 50 Taler = €1, plus a lump sum of
  250 Taler to cover losses.
- **Game:** 10 rounds in a fixed group of four. Stage 1: each player has 20 Taler and contributes 0–20 to a project
  that returns 0.4 × the group total to every member. Stage 2: players see each other's contributions (and, in most
  treatments, everyone's position in the ranking of total earnings) and give each other 0–10 deduction points; each
  point costs the giver 1 Taler.
- **Unequal punishment power:** one player A, whose points take 4 Taler each (at most 5 points per player); the three
  B players' points take 1 Taler each. **Unstable:** from round 2, A is whoever has the highest total so far.
  **Stable:** A is drawn once and keeps the role for 10 rounds. **Equal** (Experiment 2): every point takes 1.75 Taler,
  with or without the ranking shown.
- **Experiment 3** crosses stable/unstable with what the ranking (and so player A) is based on: earnings, or a social
  score (total contributions minus received punishment points).
- Player identification numbers change randomly from round to round, so others can't be followed across rounds.

## Records

German, as participants saw it: the instructions word for word up to the written comprehension questions, then for
each round a header, the contribution question with the response (marked `<< >>`), the stage-1 result, the stage-2
screen (own player type and position, and each other player's contribution and position), the punishment question
with the limit, cost and effect of a point for the player's type in that round, and the three punishment amounts
(marked). The BoXS programs are not shared, so the round screens and questions are worded by us from what the
instructions say the screens show (listed in `worded_by_us`). The contribution question is the same every round, so
from round 2 on it is replaced by "Gleiche Frage wie zuvor."; the punishment question is printed in full every round,
because its limit changes with the player type. Age and gender are fields beside the text.

## How the data were built

- **Raw program logs** (one row per player, per-round arrays such as `contribution[r]`, `position[r]`, `rolle[r]`,
  `punishToB1[r]`) are the source. Every contribution, position, role and punishment amount is checked against the
  authors' clean files: Experiments 2 and 3 match exactly (1,280 and 1,920 player-rounds), Experiment 1 matches after
  the authors' own lab-code fix (908 → 906 in session 9, from `study1.do`).
- **Punishment targets** are the program labels B1–B4; `partner_1..3` are the other three in label order, and the
  same order numbers them Spieler 1–3 on the screen.
- **Experiment 2 treatments** come from the clean file's `Condition` (1–4). Which equal condition showed positions is
  taken from `zeigeReihenfolge` in the per-session program files.
- **Experiment 3 treatments** come from the program version in each file name (R4P3–R4P6). Stable versus unstable is
  confirmed by whether player A ever changes, and earnings versus social ranking by recomputing the positions.

## Limitations

- **Experiment 1 is only partly included.** Each session had two 10-round parts. Sessions 2, 4, 6 and 8 began with
  equal punishment power, and the instructions for that first part (equal, unstable ranking shown) are not shared;
  the shared `Instructions_Equal, stable.docx` is the second-part version. These 44 participants are left out. The
  second part of every session is left out too: the authors analyse part 1 only, and several part-2 groups were
  restarted after program crashes.
- **Treatment codes are inferred** for Experiment 3 and for Experiment 2's two equal conditions (see above). The
  checks agree with them, but the authors have not confirmed them.
- **Screens are not verbatim** (see Records). The end-of-round screen is not described in the instructions, so
  nothing is printed between a punishment decision and the next round.
- **Not used:** the online questionnaire before the lab session (personality scales, social value orientation,
  lotteries, digit ratios), the written comprehension questions (answers not recorded) and the debriefing.
- **Background:** age is missing for 8 participants and gender for 4.
- **Permission:** the data owners agreed to sharing, publication and model training. Every record has
  `publication_allowed: true` and `training_allowed: true`.

## Run

```sh
python dorrough2017_race_for_power/preprocess_data.py
```

Needs `xlrd` to read the authors' clean `.xls` files, which are used only as a check.
