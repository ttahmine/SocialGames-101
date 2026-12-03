# Böhm, Glowacki, Rusch & Thielmann: altruism and parochialism in intergroup conflict (Studies 3 and 5)

Böhm, R., Glowacki, L., Rusch, H., & Thielmann, I. Untangling altruism and parochialism in human intergroup
conflict. Data, codebook and instruction materials: OSF project [rg6vy](https://osf.io/rg6vy/), 2024.

**Question:** is helping one's own group in a conflict about loving the in-group or hurting the out-group?

| File | Participants | Game decisions |
|---|---|---|
| `processed_data/exp1.csv` (Study 3) | 425: neutral partner 212, in-group partner 213; individual SVO first 214, group SVO first 211 | 5,525 |
| `processed_data/exp2.csv` (Study 5) | 472: group SVO first 236, individual SVO first 236 | 11,328 |

## Design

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
- Studies 1, 2 (German) and 4 (Nyangatom) exist only in English translation and are not converted.
- **Permission:** the data owners agreed to sharing, publication and model training. Every record has
  `publication_allowed: true` and `training_allowed: true`.

## Run

```sh
python boehm2024_altruism_parochialism/preprocess_data.py
```

Standard library only.
