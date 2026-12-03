# Posten et al. (2025): public goods game with punishment

Posten, A.-C., Uğurlar, P., Kube, S., & Lammers, J. (2025). Maintaining cooperation through vertical communication
of trust when removing sanctions. *PNAS, 122*(12), e2415010122. https://doi.org/10.1073/pnas.2415010122.
Materials: [OSF](https://osf.io/duvrc/) (the OSF project is titled "Vertical trust maintains cooperation").

**Question:** once punishment is removed, does an authority's expressed trust keep
people cooperating?

| File | Experiment | Punishment in round 1 | Round-2 treatments | Participants | Decisions |
|---|---|---|---|---|---|
| `processed_data/exp1.csv` | Study 2b | third party | trust, control | 401 | 801 |
| `processed_data/exp2.csv` | Study 3 | peer | trust, distrust, control | 610 | 1,220 |
| `processed_data/exp3.csv` | Study 1 | centralized (the experimenters) | trust, distrust, control | 606 | 1,210 |
| `processed_data/exp4.csv` | Study 2a | third party (a player from another group) | trust, distrust, control | 606 | 1,212 |
| `processed_data/exp5.csv` | Study 4 (3 rounds) | peer; kept in round 2 in control | trust, distrust, control (punishment kept) | 605 | 1,811 |
| `processed_data/exp6.csv` | Study 2b third parties | they are the punishers | message set: trust or keep; remove or keep | 21 | 42 |

## Design

- **Game:** public goods game in groups of four, played online (Prolific). Each
  round, every player splits an endowment of 10 pennies between a
  private account (RED) and a group account (BLUE).
- **Round 1:** contributions can be punished: by the experimenters, who punish one
  randomly chosen player per group by 1.6 pennies for each penny not given to the
  group (Study 1), by a third party (Study 2b), by a player from another group
  (Study 2a) or by the other group members (Study 3).
- **Round 2:** new group, punishment removed. Before deciding, participants get a
  message expressing trust or distrust, or a neutral (control) message.
- **Feedback:** none. Earnings and punishment were revealed only at the end of the
  study.
- **Order:** instructions and worked examples, four comprehension questions,
  round 1, the round-2 message, round 2, then a questionnaire (estimates of others'
  contributions, feelings, a manipulation check, ratings of the authority) and
  background questions. In Study 3, participants also chose deductions for
  co-players at each contribution level (strategy method) after round 2; in
  Study 2a, for players of another group at each contribution from 0 to 10.

## Records

Each record's `text` holds the original instructions for the participant's
treatment, both contributions and, in Studies 3 and 2a, the punishment decisions, for
example:

```
DECISION in ROUND 1

Please make your investment decision for round 1 now. You need to invest all of your 10 pennies.

You invest <<10>> pennies in RED and <<0>> pennies in BLUE.
```

Comprehension, questionnaire and background answers are fields next to the text.
One page-turn sentence before round 2 ("Next, you will engage in a second round of
the economic decision. On the subsequent page, you find the instructions.") is left
out, because the round-2 heading and the new-group line that follow say the same;
every other instruction paragraph is verbatim.

## Notes

- **Study 3 treatment comes from the authors' OSF file.** Our Qualtrics export
  does not record which message a participant saw. The de-identified SPSS file on
  [OSF](https://osf.io/duvrc/) (`Data/Study 3/Study 3_de-identified.sav`) has the
  same 697 rows in the same order and records it (`cond` and the randomizer
  columns `FL_43_DO_*`). `original_data/study3_condition_osf.csv` keeps those
  columns with the four contributions, and the script checks that the
  contributions match the export on every row. Trust 203, distrust 204, control
  203. The manipulation check behaves as expected: 79% of the trust group, 30%
  of the control group and 14% of the distrust group reported trust.
  (Before this, the treatment was inferred from the manipulation check, which
  agreed with the recorded condition for only 422 of 603 participants.)
- **Incomplete sessions:** one Study 2b participant has no second contribution.
  Nine Study 3 participants have an incomplete Finished flag despite recorded
  contributions in both matches. Two (`PG3_630`, `PG3_638`) also answered the
  later questions; seven stopped during the punishment or questionnaire pages
  (before the manipulation check). The flag does not establish where each one
  stopped. Participants with no contribution are not included (49 in Study 2b,
  87 in Study 3).
- Two Study 3 participants entered deductions above the 15-penny maximum; they are
  kept as recorded.
- **Study 1 source.** Study 1 comes from the authors' de-identified SPSS file on
  OSF (`Data/Study 1/Study 1_de-identified.sav`), not a Qualtrics export. The
  file stores the question wording and answer labels, and it records the
  condition (`cond` and `FL_43_DO_*`; 202 per condition) and the display order of
  the feelings items. The authors removed duration, the Finished flag and all
  background questions except gender and age, so those fields are absent.
  `original_data/convert_spss.py` writes `study1_source.csv` and
  `study1_question_labels.json` from the `.sav`; `preprocess_data.py` repeats the
  conversion as a check when `pyreadstat` is installed.
- **Study 1 participants:** 607 made a round-1 decision. One (`PG1_649`) left
  after round 1 before the condition was recorded and is left out. Two
  (`PG1_610`, `PG1_656`) left after round 1 and are kept as `left_after_round_1`.
  The other 604 answered everything to the end. Participants with no
  contribution are not included (63). One participant entered 2.5 pennies as an
  estimate; it is kept as recorded. 72% of the trust group, 42% of the control
  group and 22% of the distrust group reported trust on the manipulation check.
- **Study 2a source.** Like Study 1, Study 2a comes from the authors'
  de-identified SPSS file on OSF (`Data/Study 2a/Study 2a_de-identified.sav`),
  converted by `original_data/convert_spss.py` (which also converts Study 1). It
  records the condition (trust 203, distrust 202, control 201) and the feelings
  display order; it has only gender and age as background, and no duration or
  Finished flag.
- **Study 2a punishment page.** Every participant chose how many pennies (up to 15)
  to deduct from a player of another group for each round-1 contribution from 0
  to 10 (strategy method). The page text comes from the question wording stored
  in the file (the materials print the same text with "number of pennies (up to
  15)"); the eleven item rows come from the materials (pp. 10–11). As in Study 3,
  the page is placed after the round-2 decision, following the order of the
  columns in the file, and its answers use `game=1`.
- **Study 2a participants:** 606 made both decisions. 599 answered everything;
  four left one punishment item blank (kept blank, shown as "___"); three
  (`left_after_round_2`) stopped after round 2, before the punishment page and the
  questionnaire. Participants with no contribution are not included (72). One
  participant entered half pennies (13.5, 1.5); kept as recorded. 73% of the
  trust group, 31% of the control group and 13% of the distrust group reported
  trust on the manipulation check.
- **Overlap with Study 1.** Two Study 2a participants (`PG2A_240`, `PG2A_317`) have
  the same comprehension answers, contributions, estimates, gender and age as a
  Study 1 participant (`PG1_386`, `PG1_335`), but a different condition and
  different feelings answers and display order. They may be the same people
  taking part twice, or a coincidence (all four gave everything to the group);
  the files hold no identifier to tell, so both are kept. No Study 2a participant
  matches anyone in Studies 2b or 3.
- **Study 4 source and design.** From the authors' de-identified SPSS file on OSF
  (`Data/Study 4/Study 4_de-identified.sav`), converted by `convert_spss.py`.
  Three rounds: peer punishment in round 1; before round 2, a trust or distrust
  message (punishment removed, "No monitoring is in place") or the control message
  (rules unchanged, "Monitoring is in place"); before round 3 a second message, and
  no punishment for anyone. After round 3, every participant chose deductions for
  co-players at each round-1 contribution from 0 to 10, and control participants
  did the same for round 2. Then the feelings about round 3. No estimates or
  manipulation check were asked. Records follow the column order of the file:
  the punishment pages come after round 3.
- **Study 4 round-1 instructions are assumed.** The materials give no separate
  Study 4 round-1 page; Study 4 has peer punishment in round 1, so the text uses
  the Study 3 peer-punishment instructions (listed in `metadata.assumed_text`).
  The general instructions use the "[Study 4: three]" alternatives (p. 1).
- **Study 4 participants:** 605 with a recorded condition (trust 202, distrust 201,
  control 202). 601 answered everything; two left after round 1, one after round 3
  (before the punishment pages), one during the punishment pages. One participant
  who left after round 1 before the condition was recorded is left out, and 81
  rows have no contribution. Nine participants entered deductions above 15 (up
  to 100); kept as recorded.
- **Study 2b third parties (punishers).** From the authors' file
  `Data/Study 2b/Punisher data/Study2b_punisher_de-identified.sav`: 21 of 24 rows
  have decisions. They saw the Study 2b instructions plus the third-party note
  (Materials p. 20) before round 1; after their round-1 contribution they chose
  deductions for another group's players (contributions 0 to 10); before round 2
  they chose the message that group would receive, from one of two randomly shown
  pairs (`treatment` `factor_1`: trust message or keep punishment; removal or keep
  punishment); after their round-2 contribution, the nine who kept punishment
  chose deductions again. The message choice is a game response (`stage`
  `message_choice`) and is marked in the text. Assumed: their round-2 page shows no
  third-party message (they are the third party). The page wording is the
  survey's as stored in the file, including "before they make their decisions in
  round." (the materials add "2"). One participant left during the questionnaire.

## Standardized structure

The study codebook documents `game`, `stage` and `response_order` (the game
responses are numbered from 0; other answers leave it blank). `duration` is in seconds (not in Studies 1 and 2a).
Columns follow the shared codebook order. No participant or partner type is added:
the source provides no game-relevant category assignment to encode. Unrecorded
partner and group identifiers are omitted. The materials explicitly assign new
partners in the second match, so the two source "rounds" are `game=1/2`, with no
repeated `round` column. Stage is `contribution`; delayed Study 3 punishment uses
`game=1, stage=punishment` (as does Study 2a), and retrospective estimates identify the match asked
about. `response_order` places the punishment answers after the game-2
contribution, when they were given.

## Run

```sh
python posten2025_public_goods/preprocess_data.py
```

**Reproducibility:** The preprocessing script uses `pypdf` to read the original
experimental materials and checks the extracted instructions and participant and
decision counts against the source files. These automated checks verify the
specific aspects implemented in the script; they do not establish that all
instructions are reproduced perfectly.
