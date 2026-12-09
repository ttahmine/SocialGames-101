# Dorrough et al. (2022): trust game with trustees who differ in caring about an issue (Study 4)

Dorrough, Bick, Bring, Brockers, Butz & Schneider (2022). Caring about (COVID-19 related) social issues
signals trustworthiness. *Collabra: Psychology, 8*(1).
https://doi.org/10.1525/collabra.31036. Data and materials: [OSF zagkd](https://osf.io/zagkd/) (CC BY 4.0).

> **ORDER ASSUMED.** The ten trust decisions were shown in random order, and the shared data do not record it.
> The records use the trustees' numbering (Person B1, B2, …, B10) as the order. Each record says so in
> `metadata.decision_order`. In December 2026 a co-author sent the files she still has; they are the same
> cleaned data and do not record the order either, so the guess stays.

**Question:** do people trust someone more who cares strongly about a social issue?

| File | Experiment | Participants | Decisions |
|---|---|---|---|
| `processed_data/exp1.csv` | Study 4, part 2, trustors | 198 | 1,980 |

## Design

- **Sample:** a German online panel, in German. Part 1 (own attitudes) came about a week before part 2.
- **Part 2, first section (not in the text):** ten people (Persons A–J), each described by their stance on one
  social issue and how important it is to them, each rated on six statements (field `ratings`).
- **Game:** a trust game. The participant is in role A (trustor), gets 3 Taler (1 Taler = 30 cents) for each
  decision and sends 0–3 Taler to a person in role B; each Taler sent is tripled, and B decides by the strategy
  method how much to send back. Bonus paid.
- **Within subjects:** ten trustees (Person B1–B10), each with a stance on installing wind turbines in the North
  Sea (legal or illegal) and a caring level from 1 to 5 (`partner_type`). After each transfer the participant
  states how much they expect back.
- **Feedback:** none during the study.

## Records

`text` is in German, from the trustors' Qualtrics survey: the trust game instructions, the trustee page, the
transfer question with the response ("Sie transferieren <<2>> Taler.", the only sentence worded by us), and the
expectation question with its range (worded by us, e.g. "(0 bis 9 Taler)") and the answer, marked `<< >>` as a guess. The ratings of Persons A–J and the expectations are also fields.

## Limitations and guesses

- **Order assumed** (see above).
- **Caring-level word assumed.** Each trustee page ends "Person B1 ist also das Thema … *sehr* wichtig". That
  word came into the survey from outside and was dropped from the clean data. The text uses the words the same
  survey uses for caring levels 1–5 of Persons A–J (überhaupt nicht, ein wenig, etwas, sehr, äußerst); listed in
  `metadata.assumed_text`.
- **Gender coding.** The part 1 survey codes 1 as weiblich and 2 as männlich, and the data follow that here. The
  authors' analysis script treats 1 as male, so this needs confirming.
- **Not included:** the 12 trustees (their return choices are not in the shared data), comprehension answers,
  the later questionnaires, and part 1.
