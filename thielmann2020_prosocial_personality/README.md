# Thielmann & Hilbig: Prosocial Personality Project, waves 5 and 6 (SVO and six economic games)

Thielmann, I., & Hilbig, B. E. The Prosocial Personality Project (PPP), base study, waves T1-T6, 2019-2020.
OSF project [m2abp](https://osf.io/m2abp/) (materials, data cleaning overview; CC BY 4.0). Funded by the German
Research Foundation (HI 1600/1-2). The data were shared by Isabel Thielmann for this project.

**Question:** how do personality traits relate to behaviour in economic games (cooperation, trust,
trustworthiness, strategic fairness, retaliation, volunteering)?

| File | Participants | Game decisions |
|---|---|---|
| `processed_data/exp1.csv` (wave 6) | 2,651: public goods 470, trustor 464, trustee 457, spite proposer 403, spite responder 424, volunteer's dilemma 433 | 4,936 |
| `processed_data/exp2.csv` (wave 5, SVO Slider Measure) | 2,709 | 16,252 |

## Design

- **Setting:** six online waves with a German panel (mingle), November 2019 to April 2020; all participants spoke
  German at least well. Waves 1-5 hold personality questionnaires and, in wave 5, the SVO Slider Measure.
- **Wave 5 (March 2020):** belief and attitude questionnaires and the SVO Slider Measure (six items, each a choice
  among nine allocations of points between oneself and another person).
- **Wave 6 (April 2020):** each person played **one** of six one-shot games, chosen at random, with anonymous
  other participants, for real money:
  - public goods game: 4€ each, groups of four, contributions doubled and shared;
  - trust game as Sender (trustor): 3€ each, the amount sent tripled;
  - trust game as Empfänger (trustee): how much to return for each amount the Sender might send (0.50€ to 3.00€,
    strategy method, six decisions);
  - spite game as Anbietender (proposer): split 5€; a rejection costs only the proposer;
  - spite game as Empfänger (responder): the smallest offer one would accept;
  - volunteer's dilemma: groups of four, volunteering costs 2€, everyone gets 4€ if at least one volunteers.
- One comprehension question followed the instructions; a wrong answer sent the person back to the instructions.
- The same wave held the **mind game** (a cheating task: think of a number from 1 to 8, then say whether it
  matches the number the computer shows, for a 2€ bonus).

## Records

The text is German, in the wording of the authors' materials (`original_data/Items & Materials.xlsx`, sheet
"T6 Cheating + Prosocial Beh", column "Instructions (German)"; the English column is the authors' translation and
has errors). It holds the instructions of the person's game, the decision screen and the decision, marked `<< >>`:
"Sie senden: <<1.50>>€." Each response sentence is the second-person form of the answer label on the screen
("Ich sende:"). The trustee has six decisions; the others one.

The SVO records (exp2) are German, from the wave-5 survey screens (`original_data/ppp_wave5_svo_screens.pdf`, sent by
Isabel Thielmann in December 2026): the instructions, then the six screens in the order shown, each with its question
and its nine options, marked: "Aufteilung 1 ... Optionen (Sie erhalten / Der/Die Andere erhält): 100/50, 98/54, ...
Sie wählen <<85/85>>." The option list and the response sentence are ours.

Beside the text: `comprehension` (question, options, correct option and the number of wrong answers before it) and
`mindgame` (question, options, the number shown and the answer).

## Limitations

- **Trustee order:** the six return decisions are in the order the materials list them (0.50€ to 3.00€ sent). The
  materials give this fixed order and nothing says it was randomized, so it is the order shown. Whether the six
  decisions shared one page is not stated.
- The materials give each screen's text but not the start of the survey, the page that announced the
  comprehension check ("Wie zuvor angekündigt ...") or the dropdown labels. Amounts are written with two decimals
  and a point (1.50), as the instructions write the steps ("in 0.50€ Schritten").
- Whether the mind game came before or after the game is not known, so it is a field, not text.
- The authors set the game answer to missing for people who answered the comprehension question wrongly twice or
  more (280 people; the cleaning document says "more than twice" and n = 105). They have no record here. For 5 people
  `<game>_compr` is missing while the count of wrong answers is given.
- The spite-game comprehension options carry no (x) in the materials; the first option is taken as correct, the only
  one consistent with the instructions.
- **SVO screen order:** the survey showed the six items in a fixed order that is not the standard one: screens 1 to 6
  show items 6, 3, 4, 2, 5 and 1 (the data columns `svo1` to `svo6` follow the standard numbering). The text and
  `response_order` follow the screens. Two items have no answer (-8).
- **Permission:** the data owners agreed to sharing, publication and model training. Every record has
  `publication_allowed: true` and `training_allowed: true`.

## Run

```sh
python thielmann2020_prosocial_personality/preprocess_data.py
```

Standard library only. `extract_source.py` rebuilds `original_data/ppp_t6_source.csv` from the full file, which is
not in the repository.
