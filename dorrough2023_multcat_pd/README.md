# Dorrough et al.: prisoner's dilemma with three crossed group categories

Principal investigator: Angela Dorrough (University of Cologne). **Citation to be
confirmed.**

**Question:** does sharing more group categories with a partner increase
cooperation?

| File | Experiment | Date | Participants | Decisions |
|---|---|---|---|---|
| `processed_data/exp1.csv` | Study 1b | December 2023 | 248 | 1,984 |
| `processed_data/exp2.csv` | Study 1a | October 2022 | 200 | 1,600 |

## Design

- **Groups:** minimal groups defined by three crossed categories (colour, texture,
  shape), which makes eight groups. Each participant is assigned to one of them.
- **Game:** a give-some prisoner's dilemma, played online. In each decision both
  players get 50 cents and decide how much to give to the other; money given is
  doubled. One decision is randomly chosen for payment.
- **Manipulation (within subjects):** the participant makes one decision with a
  partner from each of the eight groups, so the partner shares 0, 1, 2 or all 3
  categories with them (`participant_type`, `partner_type`).
- **Feedback:** none between decisions.
- **Order:** instructions, a comprehension check (repeated once after a wrong
  answer), three preference questions, the group assignment, then the eight
  decisions in a fixed order. A questionnaire follows: closeness to each group,
  the amount expected from each group, and norm ratings.

## Records

`text` holds the instructions, the three preference questions with the
participant's answers (unmarked, since they produce the group), the group
assignment and the eight decisions. In each decision the partner's group is
named once: the second sentence reads "How many cents do you wish to give this
partner?" instead of repeating the group (listed in `metadata.shortened_text`).
Page navigation is left out: the "Important: Please take your time and read ALL of
the instructions below before you click “Continue” ..." note and the "Get ready
for the next." screen between decisions.
Comprehension answers, closeness, expectations, norm ratings and background
answers (age, gender, education, country of residence) are fields next to the
text; the preference answers are also kept as a field.

## Notes

- There is no `treatment` column: the partner's group is the manipulation, and
  `partner_type` already records it.
- The instructions call the eight decisions "rounds". Each is a separate one-shot
  match, so the data use `game=1` through `8`, `stage=decision`, and no
  `round` column. These are match positions, not invented partner IDs.
- The two studies use the same survey. Study 1a contains completed sessions only.
- 61 participants answered the comprehension check twice; both answers are kept.
- Images of the group symbols are not available; the text names them instead.

## Standardized structure

The study codebook documents `game`, `stage` and `response_order` (the eight
decisions are numbered 0–7; other answers leave it blank). `duration` is in seconds.
Columns follow the shared codebook order. Types are numbered category dimensions (type_1 color, type_2 texture, type_3 shape);
unrecorded partner and group identifiers are omitted. No repeated `round` column
is needed for the independent matches in this study.

## Run

```sh
python dorrough2023_multcat_pd/preprocess_data.py
```

Standard library only.
