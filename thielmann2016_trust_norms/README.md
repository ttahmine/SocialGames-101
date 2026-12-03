# Thielmann & Hilbig (2016): should versus want in the trust game

Thielmann, I., & Hilbig, B. E. Should versus want: On the relative contribution of injunctive norms and
preferences on trust decisions. *Journal of Behavioral Decision Making* (OSF materials posted 2016). Data and materials: OSF project
[7zp4v](https://osf.io/7zp4v/) (CC BY 4.0).

**Question:** do people's trust decisions follow what they think they should do or what they want to do?

| File | Participants | Game decisions |
|---|---|---|
| `processed_data/exp1.csv` (Study 1) | 108 | 108 |
| `processed_data/exp2.csv` (Study 2) | 117: trust game first 47, dictator game first 70 | 234 |

## Design

- **Study 1:** online, German. Trust game as Spieler 1 (trustor): 30 points, any amount in steps of 5 sent and
  tripled, Spieler 2 may return any part. Points counted toward a ranking; the top 25% won a 10€ Amazon voucher.
- **Study 2:** online panel, German. The same trust game with 3,00€ (steps of 0,50€), paid as a bonus by the panel
  provider, and a dictator game with another person (3,00€). The order of the two games was counterbalanced.
- On the trust-game decision screen, participants gave three answers in this order: how much they **should** send,
  how much they **want** to send, and how much they **actually** send.

## Records

The text is German. Study 1 is typed from the authors' verbatim German materials; Study 2 from the survey itself
(`original_data/survey_study2_sosci.pdf`, a print view of the online survey with both game orders, sent by Isabel
Thielmann in December 2026), which differs in places from the cleaned-up materials. The records hold the instructions, the decision screen,
the should and want answers (shown unmarked, "Ihre Antwort: 25 Punkte."), and the transfer, marked:
"Sie geben <<20>> Punkte ab." Study 2 also has the dictator game, before or after the trust game as the person saw
it: "Sie geben <<1,50>>€ an den Anderen ab." The screen headings ("Entscheidungsaufgabe 1", "2") are written as
"Teil 1" and "Teil 2".
The should and want answers are also kept in the field `norm_preference`.

## Limitations

- The page times in the data cover whole pages (the three dropdowns share one page), so no response time is given.
- Questionnaires before the games are not converted.
- **Permission:** the OSF project is CC BY 4.0, and the data owner agreed to sharing. Every record has
  `publication_allowed: true` and `training_allowed: true`.

## Run

```sh
python thielmann2016_trust_norms/preprocess_data.py
```

Standard library only.
