# Böhm, Glowacki, Rusch & Thielmann: altruism and parochialism in intergroup conflict (Studies 1, 2, 3 and 5)

Böhm, R., Glowacki, L., Rusch, H., & Thielmann, I. Untangling altruism and parochialism in human intergroup
conflict. Data, codebook and instruction materials: OSF project [rg6vy](https://osf.io/rg6vy/), 2024.

**Question:** is helping one's own group in a conflict about loving the in-group or hurting the out-group?

| File | Participants | Game decisions |
|---|---|---|
| `processed_data/exp1.csv` (Study 3) | 425: neutral partner 212, in-group partner 213; individual SVO first 214, group SVO first 211 | 5,525 |
| `processed_data/exp2.csv` (Study 5) | 472: group SVO first 236, individual SVO first 236 | 11,328 |
| `processed_data/exp3.csv` (Study 2) | 193: BVB fans 153, Schalke fans 40; individual SVO first 98, group SVO first 95 | 2,509 |
| `processed_data/exp4.csv` (Study 1, first wave) | 85 (group SVO first): business (SOWI) 30, engineering (ING) 55 | 1,870 |

## Design

- **Study 1:** online, in German, students of business or social sciences (SOWI) and of engineering (ING) at RWTH
  Aachen; two waves two weeks apart. First wave: the group SVO slider (points between a member of the own field and a
  member of the other field) and the individual SVO slider, six items each, in either order (between subjects), then
  ten items with seven allocations each between a member of the own and of the other field (seven between-group
  orientations); 50 points = 1,00 Euro; 1 in 3 received a bonus. Then questionnaires.
- **Study 2:** online, in German, fans of FC Schalke 04 and Borussia Dortmund. The individual SVO slider (points
  between oneself and an unknown other) and the group SVO slider (a member of the own fan club and a member of the
  other), six items each, in either order (between subjects); 10 points = 1,00 Euro. Decision task 3 was an
  intergroup game between teams of three fans of each club: 10 points split between keeping (1,00 Euro to self) and a
  project (0,50 Euro to each own team member, −0,50 Euro to each member of the other team). 30 of about 180 were paid.

- **Study 3:** online on Prolific, in English, US Democrats and Republicans. Decision tasks 1 and 2 were the
  individual SVO slider (points between oneself and either an unknown other or a member of one's own party, between
  subjects) and the group SVO slider (points between a member of one's own party and a member of the other party),
  six items each, in either order (between subjects); 10 points = $0.10. Decision task 3 was an intergroup game
  (IPD-MD) between a team of three from each party: 10 points split between keeping (1 to self), Project A (0.5 to
  each own team member) and Project B (0.5 to each own team member, −0.5 to each member of the other team); 10 points
  = $1.00. 1 in 3 received a bonus of up to $3.
- **Study 5:** online on Prolific, in English. Participants named their side in five group pairings (gender,
  politics, diet, abortion, religion) and ranked them; the pairings ranked highest and lowest (in conflict or in
  importance, between subjects) were used in four tasks of six SVO slider items: two group SVO tasks (points between
  a member of the own group and a member of the other group) and two individual SVO tasks (points between oneself
  and a member of the own group). 10 points = $0.10; 1 in 5 received a bonus.

## Records

Studies 1 and 2 are German. Study 2 is copied from the SoSci Survey print view
(`original_data/survey_study2_sosci_german.pdf`), which shows both task orders and fills in the participant's club:
welcome, the club, the payment page, the group page, each slider task's instructions and its six sliders ("Sie
wählen <<85/85>>."), then decision task 3 ("Sie behalten <<5>> Punkte für sich selbst. Sie investieren <<5>> Punkte
ins Projekt."). Study 1 is copied from screenshots of the first wave (`original_data/study1_screens_german.pdf`):
welcome and registration, welcome back, the field, the payment page, the group page and the three tasks, with the
slider row labels as on screen.

The text is English. Study 3 is copied from the survey itself (`original_data/survey_study3_sosci.xml`, sent by
Isabel Thielmann), which fills in the participant's party and picks the version of tasks 1 and 2: welcome, group
assignment, each slider task's instructions and its six sliders, written out as nine allocations and marked "You choose
<<85/85>>.", then the instructions and rules of decision task 3 and the allocation, marked in the second person (the
entry labels read "I keep [ ] points for myself." etc.): "You keep <<5>> points for yourself. You invest <<5>> points
in Project A. You invest <<0>> points in Project B." Study 5 (checked against the survey itself, `original_data/survey_study5_sosci.pdf`, which has the
opening lines for both task orders): welcome, then each task's instructions and group,
and the six sliders, each written out as its nine allocations, marked: "You choose <<85/85>>."

## Limitations

- **Study 3** follows the survey file, not the authors' instruction PDF, which differs from what participants saw
  (it says "tokens" for points, prints the overview in € and leaves out the slider tasks). The six slider items were
  shown in the order 1 to 6 to everyone. Some slider pictures read "You reveive"; the text spells it "You receive".
  The group SVO angle in the authors' file (`g_svo`) is 1 degree lower than the angle computed from the sliders, for
  every participant; the individual SVO angle matches.
- Study 5: the six items of a task were always shown in the order 1 to 6 (confirmed by Isabel Thielmann). The slider pictures and group symbols are
  not in the text; the nine allocations and the response sentence are ours.
- **Study 1, one order only.** The screenshots show the group SVO first; the 86 participants with the individual SVO
  first are not converted (their instructions differ). The second wave (no screens) and the coin version are not
  converted either.
- **Study 1, GROUP NAMES ASSUMED for engineering students.** The screenshots show the version for a SOWI student;
  for an ING student the two fields are swapped, as the Study 2 survey does with placeholders (flagged in each
  record's `metadata.assumed`).
- **Study 1 task 3:** the data code each choice by the orientation it stands for (`sevenO1`-`sevenO10`); each of the
  seven allocations of an item stands for one orientation, so the chosen allocation is recovered exactly.
- Studies 1 and 2: navigation lines are left out; typos are corrected and listed in each record's
  `metadata.corrections`. Study 2: the slider pictures are not in the print view, so the row labels of the written-out
  options are ours.
- Study 4 (Nyangatom) exists only in English translation and is not converted.
- **Permission:** the data owners agreed to sharing, publication and model training. Every record has
  `publication_allowed: true` and `training_allowed: true`.

## Run

```sh
python boehm2024_altruism_parochialism/preprocess_data.py
```

Standard library only.
