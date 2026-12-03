# Hilbig & Thielmann: dark personality and ten hypothetical games

Materials, data and analysis code accompanying the paper "Pro pluribus unum: A (more) parsimonious account of the
link between 'dark' personality and social decision making in economic games" (B. E. Hilbig, I. Thielmann and
colleagues). OSF project [5vjws](https://osf.io/5vjws/) (2024, CC BY 4.0).

**Question:** does the general dark factor of personality (D) explain antisocial choices across many games better
than the single dark traits?

| File | Study | Game | Participants | Decisions |
|---|---|---|---|---|
| `processed_data/exp1.csv` | 2 | Dictator game, binary (keep 30/10 or give 10€) | 1,043 | 1,043 |
| `processed_data/exp2.csv` | 3 | Ultimatum game, proposer (20/20 or 32/8) | 1,053 | 1,053 |
| `processed_data/exp3.csv` | 4 | Ultimatum game, responder (accept 32/8 or reject) | 1,026 | 1,026 |
| `processed_data/exp4.csv` | 6 | Uncostly retaliation game, binary | 1,077 | 1,077 |
| `processed_data/exp5.csv` | 7 | Faith game (take what X gives or a sure 20€) | 1,050 | 1,050 |
| `processed_data/exp6.csv` | 8 | Prisoner's dilemma (A/B) | 997 | 997 |
| `processed_data/exp7.csv` | 9 | Chicken game (A/B) | 1,100 | 1,100 |
| `processed_data/exp8.csv` | 10 | Stag hunt game (A/B) | 1,061 | 1,061 |

## Design

- Ten online studies in German (residents of Germany, Austria and Switzerland, native or fluent speakers), each with
  a new sample of about 1,000 people. Each person answered the dark-factor questionnaire (D70), the short dark
  tetrad (SD4) and **one hypothetical game** with "Person X", a stranger chosen at random from the population.
- Every game starts with the same heading ("Wie würden Sie entscheiden? Stellen Sie sich kurz folgende Situation
  vor ...") and ends with two options.

## Records

The text is German, typed from the authors' verbatim German materials: the heading, the game description, the
question with its two options, and the choice, marked: "Sie wählen: <<Ich würde A wählen>>."

## Limitations

- **Coding:** the data hold only GAME (1/0). The article (Hilbig & Thielmann, *Judgment and Decision Making* 20,
  e16, 2025, [doi:10.1017/jdm.2025.1](https://doi.org/10.1017/jdm.2025.1)) codes the prosocial option as 1 and
  every other option as 0, so 1 is the prosocial option (giving, the equal split, accepting, not retaliating,
  trusting, A). The share choosing it is 54% to 93% per game.
- **Studies 1 and 5 are left out:** the dictator game (nine options) and the retaliation game (four options) are
  also stored as 1/0 only (the article: any nonzero gift = 1; leaving the other's payoff intact = 1), so the option
  chosen is not known.
- The response sentence is ours (`worded_by_us`).
- Where the questionnaires came relative to the game is not stated; they are not in the text.
- **Permission:** the OSF project is CC BY 4.0, and the data owner agreed to sharing. Every record has
  `publication_allowed: true` and `training_allowed: true`.

## Run

```sh
python hilbig2024_dark_games/preprocess_data.py
```

Standard library only.
