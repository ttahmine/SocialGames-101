# Uğurlar et al. (2023): prisoner's dilemma with two crossed group categories

Uğurlar, P., Dorrough, A. R., Isler, O., & Yilmaz, O. (2023). Shared group memberships mitigate intergroup bias in
cooperation. *Social Psychological and Personality Science, 16*(2), 214–223.
https://doi.org/10.1177/19485506231209788 (published online 2023; the OSF project names this article).

Materials: OSF project [ngyxs](https://osf.io/ngyxs/).

**Question:** does sharing one or two group categories with a partner increase
cooperation?

| File | Experiment | Categories | Participants | Decisions |
|---|---|---|---|---|
| `processed_data/exp1.csv` | Experiment 1 | minimal groups: colour × shape | 292 | 1,168 |
| `processed_data/exp2.csv` | Experiment 2 | race × politics | 502 | 2,004 |
| `processed_data/exp3.csv` | Experiment 3 | religion × politics | 299 | 1,192 |

## Design

- **Groups:** two crossed categories make four groups (e.g. white/liberal,
  white/conservative, black/liberal, black/conservative). In Experiment 1 the
  groups are minimal groups; in Experiments 2 and 3 they are the participant's own
  social groups.
- **Game:** a give-some prisoner's dilemma, played online in September 2020. In
  each decision both players get 50 cents and decide how much to give to the other;
  money given is doubled. One decision is randomly chosen for payment.
- **Manipulation (within subjects):** the participant makes one decision with a
  partner from each of the four groups, so the partner shares 0, 1 or 2
  categories with them (`participant_type`, `partner_type`). The partner
  is described by a short profile.
- **Feedback:** none between decisions.
- **Order:** instructions, a comprehension check (repeated once after a wrong
  answer), preference questions (Experiment 1), then the four decisions in an
  order randomized per participant, which the data record. A questionnaire
  follows (closeness to each group; in Experiments 2 and 3 also expected amounts),
  then background questions.

## Records

`text` holds the instructions and the four decisions in the order each
participant made them. In Experiment 1 it also holds the two preference
questions with the participant's answers (unmarked, since they produce the
group) before the group assignment. In each decision the partner is named once:
the second sentence reads "How many cents do you wish to give this partner?"
instead of repeating the group (listed in `metadata.shortened_text`).
Page navigation is left out: the "Important: Please take your time and read ALL of
the instructions below before you click “Continue” ..." note and the "Get ready
for the next." screen between decisions.
Comprehension, questionnaire and background answers (age, gender, education,
country of residence) are fields next to the text; the Experiment 1 preference
answers are also kept as a field.

## Notes

- There is no `treatment` column: the partner's group is the manipulation, and
  `partner_type` already records it.
- The instructions call the four decisions "rounds". Each is a separate one-shot
  match, so the data use `game=1` through `4`, `stage=decision`, and no
  `round` column. These are match positions, not invented partner IDs.
- `participant_type` is the group the authors assigned, not the participant's later
  self-report, which sometimes disagrees.
- Experiment 2 includes one participant who made a single decision before
  leaving; its position is unknown (`game=unknown`, `stage=decision`). Two
  participants who made no decisions are left out.
- A few decisions are missing in the source (one in Experiment 2, four in
  Experiment 3) and are not filled in.
- Images (group symbols, closeness pictures) are not available; the text names
  them instead.

## Standardized structure

The study codebook documents `game`, `stage` and `response_order` (the decisions
are numbered from 0 in display order; other answers leave it blank), including
blank versus unknown game values. `duration` is in seconds.
Columns follow the shared codebook order. Types are numbered category dimensions (see CODEBOOK.csv for what type_1 and type_2 mean in each experiment);
unrecorded partner and group identifiers are omitted. No repeated `round` column
is needed for the independent matches in this study.

## Run

```sh
python ugurlar2023_multcat_pd/preprocess_data.py
```

**Reproducibility:** The preprocessing script uses `pypdf` to read the original
experimental materials and checks the extracted instructions and participant and
decision counts against the source files. These automated checks verify the
specific aspects implemented in the script; they do not establish that all
instructions are reproduced perfectly.
