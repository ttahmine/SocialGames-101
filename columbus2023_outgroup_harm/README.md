# Columbus, Böhm, Thielmann & Zettler: personality and out-group harm (Study 2)

Columbus, S., Böhm, R., Thielmann, I., & Zettler, I. Personality correlates of out-group harm. Data, materials and
preregistration: OSF project [5d642](https://osf.io/5d642/), Study 2 (component sc9hv), 2023.

**Question:** which personality traits predict harming an out-group in an intergroup game?

| File | Participants | Game decisions |
|---|---|---|
| `processed_data/exp1.csv` (Study 2) | 698 | 698 |

## Design

- Online on Prolific, in English, in two parts. Part 1: HEXACO and dark-factor questionnaires. Part 2: an
  intergroup game (IPD-MD) between two groups of three (no group identity given).
- Each person split 100 tokens among a green pool (+1 token to self), an orange pool (+0.5 to self and to each own
  group member) and a purple pool (+0.5 to self and to each own group member, −0.5 to each member of the other
  group). An extra 100 tokens kept earnings positive; 1 in 10 groups was paid, 1 token = $0.05.

## Records

The text is English, from the authors' Qualtrics file in survey-flow order (HTML removed): welcome, group formation,
payment, the instructions, the reminder, the decision screen and the allocation, marked: "Green pool: <<40>>,
Orange pool: <<30>>, Purple pool: <<30>>."

## Limitations

- **Study 1 of this OSF project is not converted:** it is the same sample as
  [columbus2021_parochial_reciprocity](../columbus2021_parochial_reciprocity/).
- Comprehension questions (up to three tries) are not in the text; the response sentence is ours.
- The researcher's e-mail address on the welcome page is replaced by "[e-mail address]".
- **Permission:** the data owners agreed to sharing, publication and model training. Every record has
  `publication_allowed: true` and `training_allowed: true`.

## Run

```sh
python columbus2023_outgroup_harm/preprocess_data.py
```

Standard library only.
