# Clemens et al. (2026): dictator games with partners from different nations and moral positions (Study 2)

Clemens, Siol, Grigoryan, Glöckner & Dorrough (2026). Prosociality in times of war. *Journal of Experimental
Social Psychology*. Volume and DOI to be confirmed. Data and materials: [OSF c4xhy](https://osf.io/c4xhy/).

> **ORDER ASSUMED.** The eight games were shown in random order, and the shared data do not record it. The records
> use the order of the partner groups 1–8, which is also the order of the German print. Each record says so in
> `metadata.decision_order`. The study waits for the authors' raw export to replace this guess.

**Question:** do people share less with partners from another nation, or with a different position on the war in
Ukraine?

| File | Experiment | Participants | Decisions |
|---|---|---|---|
| `processed_data/exp1.csv` | Study 2 (Germany: 212, in German; Serbia: 210, in Serbian) | 422 | 3,376 |

## Design

- **Sample:** online panels in Germany and Serbia, each in its own language.
- **Before the games:** the participant's country and two questions on which group they identify with: people who
  support or oppose Europe's weapon deliveries to Ukraine, and Europe's economic sanctions against Russia.
- **Game:** eight dictator games. In each, the participant (role A) divides 100 Taler (1 Taler = 0.5 cent) with a
  person in role B, in steps of 10 on a slider. One situation and one role are drawn for the bonus.
- **Within subjects:** the partner is from Germany or Serbia and supports or opposes either the weapon deliveries
  or the sanctions (`partner_type`).
- **After the games (or before; the order of blocks varied):** identity questions, then ratings of how moral and
  how emotional the two issues are.

## Records

`text` is in the participant's language: the country and opinion answers (unmarked), the game instructions, and
for each game the partner description, the transfer request and the transfer, written with the slider's label
("abgegebene Taler: <<20>>", "predati taliri: <<20>>").

## Limitations and guesses

- **Order assumed** (see above). The two opinion questions are also printed in the German print's order; the
  Serbian live run shows the other order.
- **Wording from screenshots.** Neither print has a text layer; the wording was transcribed and checked by eye.
- **Not included:** Study 1 and the pilot (hypothetical decisions) and Study 3 (UK sample, fictional planet).
  Study 3's print shows only one of its eight condition texts (Brown nation, justified, Greens attacking), so the
  others are missing.
