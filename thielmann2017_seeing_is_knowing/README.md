# Thielmann, Zimmermann, Leising & Hilbig (2017): self and informant reports and the dictator game

Thielmann, I., Zimmermann, J., Leising, D., & Hilbig, B. E. (2017). Seeing is knowing: On the predictive accuracy
of self- and informant reports for prosocial and moral behaviours. *European Journal of Personality, 31*(4),
404-418. Data and materials: OSF project [m35b8](https://osf.io/m35b8/) (CC BY 4.0).

**Question:** do self-reports or reports by people who know the participant predict giving in a dictator game (and,
in Study 2, cheating) better?

| File | Participants | Game decisions |
|---|---|---|
| `processed_data/exp1.csv` (Study 1) | 123 | 123 |
| `processed_data/exp2.csv` (Study 2) | 83 | 83 |

## Design

- Both studies in German. At time 1 participants filled in the HEXACO-60; friends or relatives (informants)
  described them on the same scale. At time 2 participants played for real money.
- **Study 1:** dictator game with 10€ and Person X (another participant); 50 participants were paid in cash. It was
  the first of three games in a fixed order; the ultimatum and public goods games are not shared.
- **Study 2 (lab):** dictator game with 5,00€ and "der/die Andere", fully anonymous, and a cheating quiz (15
  brain-teasers; reporting at least 12 solved paid 5€, without any check). Their order was counterbalanced; after the
  quiz, the dictator game said the 5,00€ were a new amount.

## Records

The text is German, typed from the German column of the authors' verbatim materials: the dictator game instructions
and the decision, marked: "Sie geben <<5>>€ an Person X ab." (Study 1), "Sie geben <<2,50>>€ an den/die Andere/n
ab." (Study 2). In Study 2 the reported quiz score is in the field `quiz`.

## Limitations

- The response sentence is ours (`worded_by_us`); how the amount was entered (box or list) is not stated.
- Study 2: the materials say a note was added when the quiz came first; the "Beachten Sie" paragraph is taken as
  that note and the "Selbstverständlich" paragraph as shown to everyone.
- The cheating quiz is not in the text (when it came first, the record starts with the game page).
- The data files have no demographics (withheld by the authors for data protection).
- **Permission:** the OSF project is CC BY 4.0, and the data owner agreed to sharing. Every record has
  `publication_allowed: true` and `training_allowed: true`.

## Run

```sh
python thielmann2017_seeing_is_knowing/preprocess_data.py
```

Standard library only.
