# Dorrough et al. (2015): repeated prisoner's dilemma with ingroup and outgroup partners

Dorrough, A. R., Glöckner, A., Hellmann, D. M., & Ebert, I. (2015). The development of ingroup favoritism in
repeated social dilemmas. *Frontiers in Psychology, 6*, 476. https://doi.org/10.3389/fpsyg.2015.00476

Data and materials: OSF project [cygyk](https://osf.io/cygyk/) (no license stated).

**Question:** does favoritism toward one's own group grow or shrink over repeated interactions?

| File | Experiment | Participants | Transfers | Expectations |
|---|---|---|---|---|
| `processed_data/exp1.csv` | Experiment 1 (sessions S2–S4) | 72 | 1,440 | 1,440 |
| `processed_data/exp2.csv` | Experiment 2 (sessions S7–S10) | 96 | 1,920 | 1,920 |

## Design

- **Setting:** laboratories in Bonn and Erfurt at the same time, 12 participants in each per session; BoXS software;
  instructions on paper, in German. A Skype conference of about 2 minutes showed each lab the other.
- **Game:** a give-some prisoner's dilemma. Each round both players receive 10 Taler (1 Taler = €0.05) and choose
  how many (0–10) to transfer to the other; transfers are doubled. All rounds are paid.
- **Rounds and partners:** 20 rounds with a new partner each round (no partner is met twice). Rounds 1–10 are with
  partners from one university, rounds 11–20 with partners from the other.
- **Treatment (by session):** block order, `ingroup_first` or `outgroup_first`. Experiment 1 has one
  outgroup-first session (a second was lost to a technical problem); Experiment 2 has two of each.
- **Experiment 2** named the partners' city and university in the instructions; that version is not shared.
- **Each round:** the participant states how much they expect the partner to transfer, then transfers, then sees the
  results: own transfer, the partner's transfer and own income for the round.
- **Closeness** (paper, seven overlapping-circle pictures): own group vs. other group, self vs. own group and self
  vs. other group, before the experiment, after round 10 and at the end.

## Records

The text is in German, as participants saw it: the part 1 instructions word for word, one sentence naming the
participant's university (listed in `constructed_text`), the announcement of each block, and for each round the
expectation with its range "(0 bis 10 Taler)" (worded by us) and the participant's answer (marked `<< >>` as a guess), the decision screen, the transfer (marked `<< >>`)
and the results screen, all worded as in the experiment program. The expectations are also kept in a field
(`expectations`, with the game number); the closeness ratings (`closeness_before`, `closeness_between`,
`closeness_end`) are fields beside the text.

## Limitations

- **The program file is not exactly the one used.** `ErfurtExperiment.boxs` is one version (Erfurt lab, ingroup
  first) and also asks a second-order belief each round, beliefs about ingroup and outgroup players before each
  part, and shows a reminder line before each decision. The data have one expectation per round, and the authors'
  Stata code reads the raw export as action, belief, round income and total, which fits a program without the
  second-order belief. The text therefore uses only the screens that the data and the article confirm: block
  announcements, the decision prompt and the results screen. The block announcements are taken from the two places
  the program shows them (start of part 1 and of part 2).
- **Partners are not identified.** The matching in the shared program does not reproduce the recorded partner
  transfers, so `partner_id` is omitted; `feedback` numbers each round's partner as `partner_k` for round k.
- **Comprehension answers** (written, on the instruction sheet) and the on-screen check of the announced group were
  not recorded.
- **Closeness:** the pictures are not available, so the direction of the 1–7 scale is not known; 13 Experiment 1
  participants have no `i_them1` answer (also reported in the article). The Erfurt questionnaire is not shared; its
  lab name is assumed to read Erfurt.
- No background variables (age, gender) are shared.
- **Permission:** the data owners agreed to sharing, publication and model training. Every record has
  `publication_allowed: true` and `training_allowed: true`.

## Run

```sh
python dorrough2015_repeated_pd/preprocess_data.py
```

Standard library only.
