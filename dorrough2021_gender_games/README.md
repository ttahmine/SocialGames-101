# Dorrough & Glöckner (2021): gender and cooperation in ten countries (prisoner's dilemma, SVO, third-party game)

Dorrough, A. R., & Glöckner, A. (2021). Sex differences concerning prosocial behavior in social dilemmas are
(partially) mediated by risk preferences but not social preferences. *Social Psychology, 52*(2), 61–74.
https://doi.org/10.1027/1864-9335/a000434. The third-party game of part 2 is analysed in Dorrough, Olsson,
Froehlich, Glöckner & Martiny (2021). Does she compensate the victim while he punishes the
perpetrator? No gender differences in anonymous economic games across 11 nations. *Journal of Behavioral Decision
Making, 34*(2), 261–274. https://doi.org/10.1002/bdm.2208.

Not to be confused with Dorrough & Glöckner (2019), "A cross-national analysis of sex differences in prisoner's
dilemma games" (*British Journal of Social Psychology*), a different sample of 12 countries (confirmed by the
authors' team, 23 November 2026). Preregistration: "Gender Stereotypes and Gender Differences in
Cooperation" (with an addendum), in the same OSF project.

Data and materials: OSF project [xjh7z](https://osf.io/xjh7z/) (components 52euz data, dq4fw survey files and
print versions, xq85a Stata code, zd8xb preregistration; no license stated).

**Question:** do men and women cooperate differently, and do people expect more from, or give more to, women than
men? Does a third party compensate victims or punish perpetrators, depending on gender?

| File | Participants | Decisions |
|---|---|---|
| `processed_data/exp1.csv` (part 1) | 3,122 | 18,732 SVO choices |
| `processed_data/exp2.csv` (part 2, a week later) | 1,965 (all also in part 1) | 3,930 PD transfers, 104 role-C transfers, 7,384 role-E divisions |

## Design

- **Setting:** online survey (Unipark), August–September 2018, Toluna panels representative for age and gender in
  the USA, Sweden, Spain, Japan, China, Russia, Chile, Mexico, Colombia and Indonesia, each in its own language.
  Payment in points plus a bonus from one randomly chosen task (Talers; 100 Talers = 100 US cents in the US
  version).
- **Part 1:** demographics, then three blocks in random order: the SVO Slider Measure (six items, a randomly paired
  other participant), ten Holt-Laury lottery choices, and ratings of men and women on three dimensions; then
  attitude questions and general trust.
- **Part 2:** the rules of a continuous prisoner's dilemma (100 Talers each, transfers of 0-100 doubled) and of an
  incentivized expectation, five comprehension questions (a wrong answer ended the survey), then one game with a
  female and one with a male Person B, in random order, each with the expected transfer. After questionnaires,
  each participant got a random role in a third-party game: **C** decides whether to keep 100 or give 50 Talers to
  Person D (one page with a male and one with a female D, random order); **D** is passive; **E** (most
  participants) gets 50 Talers to keep, to give D as compensation (tripled) or to spend on punishing C (tripled),
  for the case where C kept everything and the case where C shared, with a C of the participant's own gender and a
  male and a female D (random order), after two comprehension questions.

## Records

One record per participant and part (`dorrough2021_gender_games_part1`, `_part2`), linked by `participant_id`.
The text is in the participant's language version:

- **Part 1:** the bonus rules, the SVO instructions and the six items, each with its nine options and the choice
  marked `<< >>`. The options are printed as on screen ("85-59"); we add "(you / the other person)" after the
  heading, in the participant's language.
- **Part 2:** the bonus rules and the PD instructions, the two PD decisions in the order shown, each followed by
  the expected transfer with the answer marked `<< >>` as a guess, then the instructions and decisions of the participant's role in the
  third-party game. A role-E answer reads "keep for yourself: <<20>>; compensation Talers for Person D: <<20>>;
  punishment Talers for Person C: <<10>>." The survey labels the first entry "keep for myself" (Spanish
  "Conservarlos para mí.", Indonesian "simpan untuk saya sendiri"); the text uses the second-person wording of the
  same option from the instructions page ("keep for yourself", "guardarlos para usted", "menyimpan untuk diri
  Anda sendiri"). The SVO page's 'Please click "continue" to start with this task.' is left out. Several instruction pages reveal a list one option at a time; only the
  last, fullest page of each run is printed.

Left out of the text (fields beside it): comprehension answers, risk lotteries, ratings and questionnaires. The
questionnaires of part 2 on gender identity, occupations, personality, prosocialness, workplace scenarios, social
status and the attention check are not coded (raw data only).

## Order, sample and checks

Unipark's `page_history` gives the order of pages. A page shown again straight away (an entry rejected by the
survey's check, e.g. third-party entries not adding up to 50) counts once; the answer is the one recorded. Each
panel member appears once per part: the first participation that reached the decisions (as the addendum to the
preregistration says). Nation, sex, age and the four PD answers of all 1,903 participants in the authors' merged
file (`original_data/analysis/Data_clean.csv`) are found in exp2.

## Limitations

- **No response times:** both PD answers (transfer and expectation), all six SVO items and both role-E situations
  share a page, so a per-decision time cannot be told apart.
- The general risk question (Falk et al., 2018), added to part 2 after the preregistration, is not in the survey
  export; its answer is kept without wording.
- In the survey's SVO item 4, the second option reads "54-98" (the standard item has 54-89); kept as shown.
- Role D participants make no decision in the third-party game; their text ends after the prisoner's dilemma.
- **Permission:** the data owners agreed to sharing, publication and model training. Every record has
  `publication_allowed: true` and `training_allowed: true`.

## Run

```sh
python dorrough2021_gender_games/preprocess_data.py
```

Standard library only. `reduce_raw.py` documents the one-off reduction of the raw files (it needs the original
downloads).
