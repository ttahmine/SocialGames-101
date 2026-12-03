# Thielmann, Heck & Hilbig (2016): anonymity and incentives in the trust game

Thielmann, I., Heck, D. W., & Hilbig, B. E. (2016). Anonymity and incentives: An investigation of techniques to
reduce socially desirable responding in the Trust Game. *Judgment and Decision Making, 11*(5), 527-536.
Data and materials: OSF project [h7p5t](https://osf.io/h7p5t/) (CC BY 4.0).

**Question:** do people trust more when the game is only imagined, or when their answer is hidden by a randomized
response technique, than when the game is played for real money?

| File | Participants | Game decisions |
|---|---|---|
| `processed_data/exp1.csv` | 641: hypothetical 324, incentivized 317 | 641 |

## Design

- Online panel study in German. Each person was randomly given one of three versions of a binary trust game as
  Spieler 1: both players start with 3,00€; Spieler 1 keeps the 3,00€ or passes them on, where they are tripled to
  9,00€ and Spieler 2 may return any part.
- **Hypothetical:** "Stellen Sie sich vor ..."; no payment. A question about the trustee role followed.
- **Incentivized:** the decision was paid as a bonus by the panel provider.
- **Randomized response (left out, 626 people):** people said whether they agreed with both or neither of two
  statements, one about their decision and one about their birth month, so the answer does not reveal the decision.

## Records

The text is German, typed from the authors' verbatim German materials: the instructions of the person's version,
the decision screen, and the decision, marked: "Sie wählen: <<behalten>>." (or `<<weitergeben>>`).

## Limitations

- The response sentence and the short labels behalten / weitergeben are ours (listed in `worded_by_us`); the screen
  showed the two options as full sentences, which are in the text.
- The trustee question in the hypothetical version is not converted: its wording is not in the materials.
- The randomized-response group is left out (see above).
- The PDF text layer splits some words with spaces; these were joined, and bullets are written as "* ".
- **Permission:** the OSF project is CC BY 4.0, and the data owner agreed to sharing. Every record has
  `publication_allowed: true` and `training_allowed: true`.

## Run

```sh
python thielmann2016_trust_anonymity/preprocess_data.py
```

Standard library only.
