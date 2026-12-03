# Nielsen, Thielmann, Zettler & Pfattheicher: sharing money with humans versus computers

Nielsen, Y. A., Thielmann, I., Zettler, I., & Pfattheicher, S. Sharing money with humans versus computers: On
Honesty-Humility and (non-)social preferences. Data and materials: OSF project [hav5c](https://osf.io/hav5c/)
(2020, CC BY 4.0).

**Question:** do people share as much with a computer as with a real person, and does Honesty-Humility predict
sharing only when a person is affected?

| File | Participants | Game decisions |
|---|---|---|
| `processed_data/exp1.csv` (Study 1, dictator game) | 468 | 936 |
| `processed_data/exp2.csv` (Study 2, two-person public goods game) | 313 | 626 |
| `processed_data/exp3.csv` (Study 3, four-person public goods game) | 313 | 626 |

## Design

- Three online studies on Prolific (USA), in English, 2020-2021. All started with the HEXACO-60 (with two attention
  checks), then game instructions and comprehension questions; people who failed were excluded.
- Each person played the same game **twice**: once with a real person (Study 3: three real people) and once with a
  computer (Study 3: three computers), in random order. A page before each game said who the partner was; its
  "next" button read "I understand I am now playing with ...".
- **Study 1:** dictator game, 10 MU to share, 1 MU = 3 US cents.
- **Study 2:** two-person public goods game, 20 MU each, contributions times 1.6 shared equally, 1 MU = 1 US cent.
  The computer contributed a random amount.
- **Study 3:** four-person public goods game, 20 MU each, times 1.6, 1 MU = 5 US cents; comprehension questions
  with payoff sliders. The computers contributed random amounts.

## Records

The text is English, as in the authors' verbatim materials: the game instructions, then for each game in the order
played, the partner page and (Studies 1 and 2) the instructions repeated for that partner, the decision question and
the decision, marked: "You transfer <<3>> MU." / "You contribute <<10>> MU."

## Limitations

- The response sentences are ours (`worded_by_us`); the screen had an entry box.
- Comprehension questions, the HEXACO-60, the "acting as if" ratings (Studies 2 and 3) and demographics are not in
  the text. The Study 3 comprehension answers stay in the source file.
- The "next" button label is shown as a plain line of text.
- Only participants who completed are kept (`response_type` = completed); the pilot of Study 3 is not converted.
- **Permission:** the OSF project is CC BY 4.0, and the data owner agreed to sharing. Every record has
  `publication_allowed: true` and `training_allowed: true`.

## Run

```sh
python nielsen2020_humans_computers/preprocess_data.py
```

Standard library only.
