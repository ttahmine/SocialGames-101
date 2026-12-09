# Mischkowski, Siol & Thielmann: negotiating public good cooperation

Mischkowski, D., Siol, J., & Thielmann, I. Negotiating public good cooperation (Common Commitment study). Data and
English instructions: OSF project [sx5b2](https://osf.io/sx5b2/), 2022. The German oTree screens of the lab part were
sent by Dorothee Mischkowski (4 December 2026), and screenshots of both parts in German on 7 December 2026.

**Question:** does a common commitment (the lowest proposal binds every negotiator) lead to higher negotiated
contributions than individual commitments, and how does personality (Honesty-Humility, Agreeableness) shape the
negotiation?

| File | Participants | Game decisions |
|---|---|---|
| `processed_data/exp1.csv` (lab part, T2) | 248 (128 common commitment, 120 individual commitment; 62 groups of four) | 1,353: 248 participation decisions, 635 negotiation proposals, 222 final proposals, 248 contributions |
| `processed_data/exp2.csv` (online part, T1) | 287 (241 of them also in exp1) | 10,619: 4,305 SVO allocations, 287 contributions, 6,027 conditional contributions |

## Design

- Two parts, both in oTree and German, 2022. **Online part (T1, exp2):** the HEXACO inventory, a reciprocity
  scale and two decision situations, in a random order per person: the SVO Slider Measure (15 allocations between
  you and another participant, in cents) and a one-shot public goods game in groups of four (400 cents each,
  doubled; Teil A the contribution, Teil B a contribution for each average contribution of the others, 0 to
  400 cents in steps of 20). One of the two situations was paid. **Lab part (T2, exp1),** at a German decision
  lab, described below.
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

**Online part (exp2, ON_ records).** German text transcribed from the screenshots of the original study
(`original_data/ComCom_Study1_Screenshots T1.pdf`): welcome, overview, then "Teil 1" and "Teil 2" for
the two decision situations in the order the person saw them. The SVO sliders are written "1. Optionen (Sie
erhalten / Die andere Person erhält): 595/595, 595/532, ... Sie wählen <<595/532>>."; the contribution and each
strategy-method field "Ihre Antwort: <<200>> Cent.". Beside the text: the comprehension answers (up to three tries)
and the seriousness check. `metadata.lab_part_participant_id` names the person's lab record (matched on the
self-made personal code; 241 of 248), and each lab record names its online record in
`metadata.online_part_participant_id`. The HEXACO and reciprocity answers are not included.

**Lab part (exp1, NG_ records).** German text from the oTree project (`original_data/otree_T2`), with the page logic filled in for each person:
welcome, public goods instructions and scenarios, negotiation instructions and example, the participation decision
("Ihre Antwort: <<Ja>>."), the guess ("Sie erwarten, dass sich <<2>> der anderen Personen ..."; marked as a guess), the
negotiation screen, the proposals in the order the server logged them (others' proposals as "Vorschlag von Person B:
500 Cent.", own proposals marked: "Der gemeinsame Mindestbeitrag sollte bei <<800>> Cent liegen."), the final
proposal, the contribution and the results screen with the recorded payoffs.

Beside the text: comprehension answers, the payoff simulator entries, the willingness slider, the negotiation aim and
the seriousness check. `metadata.in_authors_analysis_sample` marks the 217 people in the authors' final analysis file
(219 there; two could not be matched because their self-made codes repeat).

## Limitations

- **Online part: one order on the screenshots.** The screenshots were taken with the SVO first and the public goods
  game second. For people who saw the public goods game first, two words are filled in by us: "die zweite der
  beiden Entscheidungssituationen" on the SVO page (screenshot: "erste") and the public goods page without
  "erneut" ("bitten wir Sie erneut, einige Entscheidungen zu treffen"). Each such record lists them in
  `metadata.inferred_text`. This keeps the order of the two tasks clear and is kept as is (decided 9 December 2026).
- The screenshots show only the first four SVO sliders; the other eleven are the standard items (Murphy et al.,
  2011) times 7, as in the session's slider file (`SVO_Fullx7.csv`), and the recorded sums match.
- The oTree project of the online part sent on 4 December is a later copy for another study (2 € instead of 4 €,
  other SVO text and values), so it is not used.
- The proposals have time stamps in whole seconds; within a second the server's log order is used.
- Pictures (scenario charts, the negotiation examples with their proposals) are left out; the example text refers to
  them ("die oben dargestellten Verpflichtungen").
- The result screens' euro amounts are written "12,00 €", as on the authors' screenshot of the results page.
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
