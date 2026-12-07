# Mischkowski, Siol & Thielmann: negotiating public good cooperation

Mischkowski, D., Siol, J., & Thielmann, I. Negotiating public good cooperation (Common Commitment study). Data and
English instructions: OSF project [sx5b2](https://osf.io/sx5b2/), 2022. The German oTree screens of the lab part were
sent by Dorothee Mischkowski (4 December 2026).

**Question:** does a common commitment (the lowest proposal binds every negotiator) lead to higher negotiated
contributions than individual commitments, and how does personality (Honesty-Humility, Agreeableness) shape the
negotiation?

| File | Participants | Game decisions |
|---|---|---|
| `processed_data/exp1.csv` | 248 (128 common commitment, 120 individual commitment; 62 groups of four) | 1,353: 248 participation decisions, 635 negotiation proposals, 222 final proposals, 248 contributions |

## Design

- Lab study at a German decision lab (oTree, German), 2022, the second part of a two-part study. The first part was
  online (personality questionnaires, SVO Slider Measure, a conditional public goods game); it is **not included**
  (see Limitations).
- Groups of four (Person A-D). Each person has 800 cents; contributions to the group project are doubled and shared
  equally among the four.
- Before contributing, the group could negotiate a minimum contribution. Treatment (between groups):
  - **common commitment:** the lowest final proposal binds every negotiator;
  - **individual commitment:** each negotiator is bound by their own final proposal.
- Steps: public goods instructions; negotiation instructions and example; a payoff simulator; comprehension
  questions (up to three tries); a slider for the willingness to negotiate and the decision to join (yes/no); a guess
  how many of the other three join (0-3); for negotiators, the negotiation aim, then three minutes in which every
  proposal is shown to all negotiators at once, then a final proposal; the contribution (at least the binding minimum
  for negotiators); the results. Payment in cash.

## Records

German text from the oTree project (`original_data/otree_T2`), with the page logic filled in for each person:
welcome, public goods instructions and scenarios, negotiation instructions and example, the participation decision
("Ihre Antwort: <<Ja>>."), the guess ("Sie erwarten, dass sich <<2>> der anderen Personen ..."; marked as a guess), the
negotiation screen, the proposals in the order the server logged them (others' proposals as "Vorschlag von Person B:
500 Cent.", own proposals marked: "Der gemeinsame Mindestbeitrag sollte bei <<800>> Cent liegen."), the final
proposal, the contribution and the results screen with the recorded payoffs.

Beside the text: comprehension answers, the payoff simulator entries, the willingness slider, the negotiation aim and
the seriousness check. `metadata.in_authors_analysis_sample` marks the 217 people in the authors' final analysis file
(219 there; two could not be matched because their self-made codes repeat).

## Limitations

- **Only the lab part.** The oTree project of the online part that was sent is a later copy for another study (a
  2 € endowment instead of the 4 € in the data, a different SVO payoff text and slider values), so its screens are not
  the ones these participants saw. The online part waits for the original screens.
- The proposals have time stamps in whole seconds; within a second the server's log order is used.
- Pictures (scenario charts, the negotiation examples with their proposals) are left out; the example text refers to
  them ("die oben dargestellten Verpflichtungen").
- The result screens' euro amounts are written "12,00 €" (oTree's EUR format for German, assumed).
- Four people who stopped before contributing and the three demo sessions are not included. No group had fewer than
  two negotiators, so the pages for that case never occur.
- Free-text answers (reasons for not negotiating, comments) are not shared.
- **Permission:** the data are public on OSF; the first author sent the screens for inclusion. Every record has
  `publication_allowed: true` and `training_allowed: true`.

## Run

```sh
python mischkowski2022_negotiation_pgg/preprocess_data.py
```

Standard library only. `make_original_data.py` made `original_data/` from the OSF files and the oTree project (run
once; see its docstring).
