# Dorrough & Glöckner: prisoner's dilemma with partners from different countries (USA, Australia, Austria)

Dorrough & Glöckner (2019). A cross-national analysis of sex differences in prisoner's dilemma games. *British
Journal of Social Psychology*. https://doi.org/10.1111/bjso.12287. Data and materials:
[OSF ruj39](https://osf.io/ruj39/). The USA sample was first reported in Dorrough & Glöckner (2016),
Multinational investigation of cross-societal cooperation, *PNAS* ([OSF phgbs](https://osf.io/phgbs/)).

> **ORDER ASSUMED.** The six decisions with partners from different countries were shown in random order, and the
> shared data do not record it. The records use the order of each print version. Each record says so in
> `metadata.decision_order`. The authors told us in December 2026 that the order can no longer be recovered, so
> this guess is final.

**Question:** do people cooperate less with partners from other countries, and which countries?

| File | Experiment | Language | Participants | Decisions |
|---|---|---|---|---|
| `processed_data/exp1.csv` | USA (sample 1) | English | 200 | 1,400 |
| `processed_data/exp2.csv` | Australia (sample 2) | English | 200 | 1,400 |
| `processed_data/exp3.csv` | Austria (sample 2) | German | 200 | 1,400 |

## Design

- **Sample:** online panels, one survey version per country. Only the three countries whose survey is shared are
  included.
- **Game:** a give-some prisoner's dilemma. Both players get one dollar (US Dollar) per decision and may send any
  amount in steps of 10 to the other; amounts sent are doubled. One decision and one partner are drawn for the
  bonus.
- **Within subjects:** seven decisions: first with a randomly chosen person (from another country, in sample 2),
  then with a person from each of six countries (`partner_type`). After each transfer the participant states the
  amount they expect back.
- **Feedback:** none.

## Records

`text` is in the participant's language, from the print version of their survey: the instructions, the game
introduction, and for each partner the partner line, the transfer question with the response ("You transfer <<50>>
pennies.", the only sentence worded by us) and the expectation question with its range (worded by us, e.g. "(0 to 100 pennies, in steps of 10)") and the answer, marked `<< >>` as a guess.

## Limitations and guesses

- **Order assumed** (see above).
- The USA instructions say "Of the 6 decisions" although the survey also has the decision with a randomly chosen
  person; the text keeps the original wording.
- **Not included:** the USA confidence ratings (only in the phgbs files), comprehension answers, later ratings,
  and the nine countries whose survey is not shared.
