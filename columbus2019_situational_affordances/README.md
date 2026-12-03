# Columbus, Thielmann & Balliet: situational affordances and cooperation (Study 2)

Columbus, S., Thielmann, I., & Balliet, D. Situational affordances for prosocial behaviour: on the interaction
between honesty-humility and (perceived) interdependence. Data and materials: OSF project
[br8kf](https://osf.io/br8kf/), Study 2, 2019.

**Question:** does the way a game is framed change how people see it and how much they cooperate?

| File | Participants | Game decisions |
|---|---|---|
| `processed_data/exp1.csv` (Study 2) | 1,000 | 12,000 |

## Design

- Online, in German. A continuous prisoner's dilemma: each player has 10 €, may transfer any part to the other, and
  transfers are doubled.
- Six between-subjects versions: called a stock market game (Börsenspiel) or a community game
  (Gemeinschaftsspiel), with a sentence that stresses conflict, no conflict, or neither.
- Each person read the description, rated the game, made one transfer, gave an interval belief about the other's
  transfer, and then made a conditional transfer for each possible transfer of the other (0 to 10 €).
- 2 in every 50 participants were paid for the game, and 2 in 50 for the belief.

## Records

The text is German, from the authors' Qualtrics file (HTML removed): the description of the person's version, the
decision screen and the transfer ("Sie überweisen: <<4>>€.", the second-person form of the slider label "Ich überweise:"), the belief screen with the person's answer, both bounds marked
as guesses ("Ihre Angabe: Minimum: <<0>>€, Maximum: <<6>>€.", worded by us), and the conditional-transfer screen with eleven lines such as "Die andere Person überweist 3€: Sie
überweisen: <<3>>€." The belief is also kept as a field (`belief_interval`).

## Limitations

- Kept: 1,000 of 1,468 people who started, those with the transfer, both belief bounds and all eleven conditional
  transfers.
- Not in the text: consent, the six game ratings after the description, the Honesty-Humility items and demographics
  at the end, and the reward display that moved with the belief slider. The sentences for the belief and the
  conditional sliders are ours.
- Study 1 of this OSF project is not converted.
- **Permission:** the data owners agreed to sharing, publication and model training. Every record has
  `publication_allowed: true` and `training_allowed: true`.

## Run

```sh
python columbus2019_situational_affordances/preprocess_data.py
```

Standard library only.
