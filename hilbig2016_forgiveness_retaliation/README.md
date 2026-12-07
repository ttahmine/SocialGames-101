# Hilbig, Thielmann, Klein & Henninger: the two faces of cooperation (forgiveness versus retaliation)

Hilbig, B. E., Thielmann, I., Klein, S. A., & Henninger, F. The two faces of cooperation: On the unique role of
HEXACO Agreeableness for forgiveness versus retaliation. *Journal of Research in Personality*, 2016. Data, coding
sheet and materials: OSF project [ntmhv](https://osf.io/ntmhv/).

**Question:** does Agreeableness (and not Honesty-Humility) predict whether people forgive or retaliate when
treated unfairly?

| File | Participants | Game decisions |
|---|---|---|
| `processed_data/exp1.csv` (Study 1) | 156: 76 allocators, 80 recipients | 156 |
| `processed_data/exp2.csv` (Study 2) | 104: 52 allocators, 52 recipients | 1,664 (1,560 SVO choices) |

## Design

- **Uncostly retaliation game, one round (both studies).** The allocator has 10 Euro and gives the recipient
  either 5 Euro (fair) or 2,50 Euro (unfair). The recipient then takes 7,50, 5, 2,50 Euro or nothing from the
  allocator's payoff, at no cost to themselves (the money goes back to the experimenters).
- **Study 1:** lab, z-Tree, in German. The HEXACO-60 was answered online before.
- **Study 2:** lab, in German. First the 15 items of the SVO Slider Measure (100 points = 1,00€), then the same
  game. The recipient is also told that the allocator does not know what happens after the split.

## Records

The text is German, copied from the original German materials Isabel Thielmann sent on 2026-12-02: the z-Tree
screenshots of Study 1 and the instructions document of Study 2. Each record has the role's screens, the decision
(marked: "Sie geben <<2,50>> Euro ab und behalten 7,50 Euro für sich.", "Der/dem Anderen sollen <<5,00>> Euro
abgezogen werden.") and, in Study 1, the payoff screen. Study 2 opens with "Teil 1", the SVO instructions and the 15
slider items ("Runde 1" to "Runde 15", "Sie wählen <<85/85>>."); the game is "Teil 2".

## Limitations

- **Study 1, fair branch reconstructed.** The screenshots show the recipient's decision screen and the allocator's
  screen after the split only for an unfair split. For a fair split the same screens are used with the fair-branch
  amounts from the Study 2 document.
- **Study 1 payoff screen:** for 6 allocators the partner is not in the data file, so their record ends with the
  decision.
- **Study 2, ORDER ASSUMED.** The 15 SVO items were shown in random order, and the data do not record it; the
  records use the standard order 1 to 15. The slider pictures are not in the text: the nine allocations of each
  item are written out (ours). The end points of the items are those of the measure; the options between them are
  rounded half up, which matches every choice in the data.
- **Study 2 game options:** the document gives only "Wie entscheiden Sie sich?"; the options are those of the
  Study 1 screens. The Study 2 payoff screen is left out: it adds up the SVO payoffs, which are not in the data, and
  the data do not link partners.
- **Corrections:** "Aufteilug" -> "Aufteilung"; the recipient option "sollen kein Geld abgezogen werden" -> "soll
  kein Geld". The allocator options are in the first person on screen ("Ich gebe 5 Euro ab ...") and in the second
  person in the text.
- Lines that only say to press the space bar, click "Weiter" or wait are left out.
- **Permission:** the data owners agreed to sharing, publication and model training. Every record has
  `publication_allowed: true` and `training_allowed: true`.

## Run

```sh
python hilbig2016_forgiveness_retaliation/preprocess_data.py
```

Standard library only.
