# SocialGames-101

SocialGames-101 collects decision-level data from economic games on social
preferences (cooperation, trust, fairness and punishment) and puts every study
in the same format. Each participant's session is also written out in plain
language, so the data can be used to train and test language models of human
decisions.

**Current coverage:** 59 experiments from 23 studies, 33,274 participants and
184,848 allocation decisions and 22,544 recorded punishment responses.

## Datasets

| Folder | Game | Manipulation | Participants | Decisions |
|---|---|---|---|---|
| [posten2025_public_goods](posten2025_public_goods/) | Public goods game, 2 rounds, with third-party punishment (Study 2b) | Message from the authority: trust vs. control | 401 | 801 |
| [posten2025_public_goods](posten2025_public_goods/) | Public goods game, 2 rounds, with peer punishment (Study 3) | Message from the experimenters: trust vs. distrust vs. control | 610 | 1,220 |
| [posten2025_public_goods](posten2025_public_goods/) | Public goods game, 2 rounds, with punishment by the experimenters (Study 1) | Message from the experimenters: trust vs. distrust vs. control | 606 | 1,210 |
| [posten2025_public_goods](posten2025_public_goods/) | Public goods game, 2 rounds, with third-party punishment by a player from another group (Study 2a); participants also choose deductions for another group's players | Message from the experimenters: trust vs. distrust vs. control | 606 | 1,212 |
| [posten2025_public_goods](posten2025_public_goods/) | Public goods game, 3 rounds, with peer punishment in round 1, kept in round 2 only in the control condition, none in round 3 (Study 4); participants also choose deductions for co-players | Message from the experimenters before rounds 2 and 3: trust vs. distrust vs. control (punishment kept) | 605 | 1,811 |
| [posten2025_public_goods](posten2025_public_goods/) | The third parties of Study 2b: 2 rounds of the public goods game, deductions for another group's players, and the choice of the message that group receives | Which pair of messages the third party chooses from (trust or keep punishment; remove or keep punishment) | 21 | 42 |
| [dorrough2023_multcat_pd](dorrough2023_multcat_pd/) | Prisoner's dilemma (give-some game), one decision with each of 8 partner groups (Studies 1a, 1b) | Partner shares 0–3 of 3 minimal-group categories | 448 | 3,584 |
| [ugurlar2023_multcat_pd](ugurlar2023_multcat_pd/) | Prisoner's dilemma (give-some game), one decision with each of 4 partner groups (Experiments 1–3) | Partner shares 0–2 of 2 categories (minimal groups; race × politics; religion × politics) | 1,093 | 4,364 |
| [dorrough2015_repeated_pd](dorrough2015_repeated_pd/) | Prisoner's dilemma (give-some game), 20 rounds with a new partner each round and results after every round; German lab study (Experiments 1, 2) | Partners from the own university in one block of 10 rounds, from another university in the other; block order | 168 | 3,360 |
| [fiedler2018_dictator_svo](fiedler2018_dictator_svo/) | SVO Slider Measure (6 items), then a dictator game with 4 partners from different countries; online panels in Chile, Colombia, Peru, Venezuela and the USA (English and Spanish) | Partner's country; dictator game before or after closeness ratings; partners from Latin America only or also from the USA | 915 | 9,150 |
| [dorrough2021_gender_games](dorrough2021_gender_games/) | Two-part online survey in 10 countries and languages: SVO Slider Measure (6 items); a week later a continuous prisoner's dilemma with a female and a male partner (with expectations), then a third-party game (keep, compensate the victim or punish the taker) | Partner's gender; role in the third-party game; order of part-1 blocks | 3,122 | 30,150 |
| [dorrough2017_race_for_power](dorrough2017_race_for_power/) | Public goods game with peer punishment, 10 rounds in a fixed group of four with results after every stage; German lab study (Experiments 1–3) | Equal vs. unequal punishment power; the strong punisher fixed or the current leader; ranking shown or not; ranking by earnings or by a social score | 376 | 7,520 |
| [dorrough2022_trust_game](dorrough2022_trust_game/) | Trust game, the trustor's transfer (0–3 Taler) to each of 10 trustees, with the expected return; German online study (Study 4, part 2). ORDER ASSUMED: the trustee order was random and not recorded | Trustee's stance (legal or illegal) and how caring the trustee is | 198 | 1,980 |
| [clemens2026_dictator_war](clemens2026_dictator_war/) | Dictator game with 8 partner groups; online study in Germany and Serbia (Study 2, German and Serbian). ORDER ASSUMED: the game order was random and not recorded | Partner's nationality and stance on weapons deliveries or sanctions | 422 | 3,376 |
| [dorrough2019_multinational_pd](dorrough2019_multinational_pd/) | Prisoner's dilemma (give-some game) with a randomly chosen person, then one person from each of 6 countries, with expectations; USA, Australia and Austria (English and German). ORDER ASSUMED: the country order was random and not recorded | Partner's country | 600 | 4,200 |
| [ugurlar2016_trust_memory](ugurlar2016_trust_memory/) | Trust game as the sender, 8 of 15 rounds (one good each) per partner, then recall of the amounts sent; in two studies also the SVO Slider Measure (6 items); online, USA (5 studies). ORDER ASSUMED: the rounds were drawn and ordered at random and the order was not recorded | Partner close (#1 on an imagined list) or distant (#100), between or within subjects; in one study a person from daily life | 1,575 | 20,297 |
| [ugurlar2019_trust_closeness](ugurlar2019_trust_closeness/) | Trust game as the returner (strategy method) in five studies, SVO Slider Measure (6 items) in one; online, USA (6 studies). ORDER ASSUMED: the randomized return pages were not recorded (one study has a fixed order) | Partner's closeness (kin, friend, acquaintance, in-group, out-group; or close vs. distant); currency (money vs. time) | 1,793 | 17,234 |
| [ugurlar2024_turkish_multcat_pd](ugurlar2024_turkish_multcat_pd/) | Prisoner's dilemma (give-some game) with four minimal-group partners, in Turkish. ORDER ASSUMED: the partner order was random and not recorded in the export | Partner shares 0–2 of 2 minimal-group categories | 204 | 812 |
| [thielmann2020_prosocial_personality](thielmann2020_prosocial_personality/) | One of six one-shot games per person, assigned at random: public goods, trust game as trustor or as trustee (strategy method, 6 decisions), spite game as proposer or responder, volunteer's dilemma; wave 6 of a six-wave online panel, Germany (German). ORDER ASSUMED for the trustee's six decisions: as listed in the materials | Which game (between subjects) | 2,651 | 4,936 |
| [thielmann2020_prosocial_personality](thielmann2020_prosocial_personality/) | SVO Slider Measure (6 items), wave 5 of the same panel | None | 2,709 | 16,252 |
| [thielmann2016_trust_norms](thielmann2016_trust_norms/) | Trust game as the trustor, with how much one should and wants to send stated first; Study 2 adds a dictator game; online, Germany (German, 2 studies) | Study 2: trust game or dictator game first | 225 | 342 |
| [thielmann2016_trust_anonymity](thielmann2016_trust_anonymity/) | Binary trust game (keep or pass on 3€); online panel, Germany (German) | Hypothetical vs. incentivized (the randomized-response group is left out) | 641 | 641 |
| [nielsen2020_humans_computers](nielsen2020_humans_computers/) | The same game twice, with a real person and with a computer: dictator game (Study 1), two-person public goods game (Study 2), four-person public goods game (Study 3); Prolific, USA (English) | Partner: human vs. computer; order random and recorded | 1,094 | 2,188 |
| [thielmann2017_seeing_is_knowing](thielmann2017_seeing_is_knowing/) | Dictator game (10€ or 5€); Germany (German, 2 studies); Study 2 also a cheating quiz (kept as a field) | Study 2: game before or after the quiz | 206 | 206 |
| [hilbig2024_dark_games](hilbig2024_dark_games/) | One hypothetical two-option game per study: binary dictator, ultimatum proposer and responder, uncostly retaliation, faith game, prisoner's dilemma, chicken, stag hunt; online, Germany (German, 8 of 10 studies). The data hold only prosocial vs. not | Which game (between studies) | 8,407 | 8,407 |
| [columbus2021_parochial_reciprocity](columbus2021_parochial_reciprocity/) | SVO Slider Measure (6 items) with a Democrat and with a Republican; the next day an intergroup game (100 tokens to self, own group, or own group at the other group's cost), with beliefs; Prolific, US Democrats (English). ORDER ASSUMED: blocks, items and decisions were randomized and not recorded | Partner's party; whether the other group's harmful allocations count | 983 | 13,762 |
| [columbus2023_outgroup_harm](columbus2023_outgroup_harm/) | Intergroup game (100 tokens to self, own group, or own group at the other group's cost), one decision; Prolific (English, Study 2) | None | 698 | 698 |
| [columbus2019_situational_affordances](columbus2019_situational_affordances/) | Prisoner's dilemma with 10€ (transfers doubled), framed as a stock market or community game, one transfer and eleven conditional transfers; online (German, Study 2) | None | 1,000 | 12,000 |
| [boehm2024_altruism_parochialism](boehm2024_altruism_parochialism/) | Individual and group SVO sliders, then an intergroup game (10 points: keep, own team, or own team at the other team's cost), Democrats vs Republicans (Study 3); group and individual SVO sliders with groups the participant identifies with (Study 5); Prolific (English) | Study 3: individual SVO partner unknown or own party; Studies 3 and 5: group or individual SVO tasks first | 897 | 16,853 |

Each folder's README gives the citation, the design and any limitations.

## How the data are organized

Every study folder has the same layout:

| Path | Contents |
|---|---|
| `original_data/` | De-identified source data and the original instructions |
| `processed_data/exp1.csv`, `exp2.csv`, … | One row per decision or questionnaire answer, one file per experiment |
| `CODEBOOK.csv` | What each column means in this study |
| `prompts.jsonl.zip` | One record per participant: the session in plain language plus fields |
| `preprocess_data.py` | Builds `processed_data/` and `prompts.jsonl.zip` from `original_data/` and checks them |
| `generate_prompts.py` | The study's wording (instructions, response sentences, label names); the shared rules in [scripts/render_prompts.py](scripts/render_prompts.py) turn the processed data into the plain-language records |

**Processed data.** All studies use the column names in the shared
[CODEBOOK.csv](CODEBOOK.csv): who the participant is (`participant_id`,
`participant_type`, `session_id`), which treatment they were in (`treatment`), what they were asked
(`question`, `response_set`), what they chose (`response`), when it happened
(`game`, `stage`, `round` where applicable, `response_order`), the game structure where relevant (`role`,
`partner_id`, `partner_type`, `group_id`), what they were told (`feedback`)
and their background (`age`, `gender`, …). A study uses only the columns it
needs. A field with several values (e.g. two partners, or an allocation across
accounts) numbers its values from 1, such as `account_1=10; account_2=0`; see
[CONTRIBUTING.md](CONTRIBUTING.md#when-a-field-has-more-than-one-value).

**Plain-language records.** Each line of `prompts.jsonl` is one participant.
`text` is a reconstruction of the game from the original materials and the
recorded responses: what the participant saw and did, in order, as far as the
sources show. Where that is uncertain (for example, whether a participant who
left early saw all the instructions), the record's `metadata` says so. All other fields are for analysis and are not part of `text`.

| Field | Description |
|---|---|
| `text` | The session in plain language: the original instructions and game context, followed by each game response in the order the participant made it, marked `<< >>`. |
| `event_meta` | One entry per `<< >>` marker: its `response_order`, `game`, `round`, `stage`, whether it is a practice response, and which part (`account_1`, `partner_2`, …) it marks. |
| `experiment` | Name of the study and experiment, e.g. `posten2025_public_goods_study2b`. |
| `participant_id` | Same code as in the processed data. |
| `age`, `gender`, … | Background answers, as in the processed data. |
| `comprehension`, questionnaire fields | Comprehension-check and questionnaire answers, each with the question and options the participant saw. |
| `metadata` | Treatment, data source, whether the session is complete, notes on anything missing, and `constructed_text`: any sentence the text adds because the participant knew it but no screen said it (see [PROMPT_RULES.md](PROMPT_RULES.md)). |

A shortened example from the public goods game:

```
DECISION in ROUND 1

Please make your investment decision for round 1 now. You need to invest all of your 10 pennies.

You invest <<10>> pennies in RED and <<0>> pennies in BLUE.
```

**Reproducibility:** The preprocessing scripts check instructions and participant
and decision counts against the source files. The Posten and Ugurlar scripts use
`pypdf` to read the original experimental materials. These automated checks verify
the specific aspects implemented in each script; they do not establish that all
instructions are reproduced perfectly.

`game` identifies a match, `stage` identifies the response type, and
`response_order` numbers each participant's game responses in the order they
were made (blank for other answers). Most studies use separate one-shot matches,
even where their materials call them "rounds". The race-for-power study is the
exception: one game of 10 rounds in a fixed group, numbered by `round`.
A known partner type does not identify an actual partner.

To rebuild all studies and run their checks (install `pypdf` first):

```sh
python posten2025_public_goods/preprocess_data.py
python dorrough2023_multcat_pd/preprocess_data.py
python ugurlar2023_multcat_pd/preprocess_data.py
python dorrough2015_repeated_pd/preprocess_data.py
python fiedler2018_dictator_svo/preprocess_data.py
python dorrough2021_gender_games/preprocess_data.py
python dorrough2017_race_for_power/preprocess_data.py   # needs xlrd
python dorrough2022_trust_game/preprocess_data.py
python clemens2026_dictator_war/preprocess_data.py
python dorrough2019_multinational_pd/preprocess_data.py
python ugurlar2016_trust_memory/preprocess_data.py
python ugurlar2019_trust_closeness/preprocess_data.py
python ugurlar2024_turkish_multcat_pd/preprocess_data.py
python thielmann2020_prosocial_personality/preprocess_data.py
python thielmann2016_trust_norms/preprocess_data.py
python thielmann2016_trust_anonymity/preprocess_data.py
python nielsen2020_humans_computers/preprocess_data.py
python thielmann2017_seeing_is_knowing/preprocess_data.py
python hilbig2024_dark_games/preprocess_data.py
python columbus2021_parochial_reciprocity/preprocess_data.py
python columbus2023_outgroup_harm/preprocess_data.py
python columbus2019_situational_affordances/preprocess_data.py
python boehm2024_altruism_parochialism/preprocess_data.py
python scripts/audit_shared_fields.py   # checks all studies against the shared codebook
```

For two full rebuilds with byte-for-byte CSV/ZIP comparisons, run `python scripts/check_reproducibility.py`.
Run the structural regression tests with `python -m unittest discover -s tests -v`.

## Adding your data

We welcome decision-level data from any economic game on social preferences.
[SCOPE.md](SCOPE.md) describes which games and research questions fit, and
[CONTRIBUTING.md](CONTRIBUTING.md) explains what is needed and how to add a study.

## License

The repository (code, processed data and the records in `prompts.jsonl.zip`) is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) ([LICENSE.txt](LICENSE.txt)): it may be
shared and adapted for non-commercial use, with attribution, under the same license. Each study's source data and
materials also keep the terms below:

| Component | Basis |
|---|---|
| `posten2025_public_goods`: data, Materials.pdf, processed files | Shared with the data owners' permission; no license specified |
| `dorrough2023_multcat_pd`: data, survey wording, processed files | Shared with the data owner's permission; no license specified |
| `ugurlar2023_multcat_pd`: data, survey prints (OSF project [ngyxs](https://osf.io/ngyxs/)), processed files | Shared with the data owner's permission; no license specified |
| `dorrough2015_repeated_pd`: data, materials (OSF project [cygyk](https://osf.io/cygyk/)), processed files | Shared with the data owners' permission; no license specified. The English instructions are the article's supplementary material (CC BY 4.0) |
| `fiedler2018_dictator_svo`: data, survey exports, analysis files (OSF project [76bzq](https://osf.io/76bzq/)), processed files | Shared with the data owners' permission; no license specified. Identifying columns (location, browser, panel and session codes, time stamps of day) were removed from the raw data |
| `dorrough2021_gender_games`: data, survey exports, analysis file (OSF project [xjh7z](https://osf.io/xjh7z/)), processed files | Shared with the data owners' permission; no license specified. The panel ID was replaced by a number; participant-made codes, device and location columns, time stamps of day and free-text answers were removed from the raw data |
| `dorrough2017_race_for_power`: data, program logs, instructions (OSF project [3qp7t](https://osf.io/3qp7t/)), processed files | Shared with the data owners' permission; no license specified. The Experiment 2 raw file was reduced to the game columns; the online questionnaires were not copied |
| `dorrough2022_trust_game`: data, survey exports, analysis files (OSF project [zagkd](https://osf.io/zagkd/)), processed files | CC BY 4.0 (the OSF project's license). The panel ID column was removed from the data |
| `clemens2026_dictator_war`: data, codebook, survey prints (OSF project [c4xhy](https://osf.io/c4xhy/)), processed files | Shared with the data owners' permission; no license specified |
| `dorrough2019_multinational_pd`: data, survey prints, analysis file (OSF project [ruj39](https://osf.io/ruj39/)), processed files | Shared with the data owners' permission; no license specified |
| `ugurlar2016_trust_memory`, `ugurlar2019_trust_closeness`, `ugurlar2024_turkish_multcat_pd`: de-identified data, Qualtrics survey exports | Shared by the data owner (Pınar Uğurlar) for this project, with permission to share. IP address, location, response IDs, clock times and free-text answers were removed from the raw exports |
| `thielmann2020_prosocial_personality`: de-identified wave-6 extract of the PPP data; Items & Materials and data-cleaning overview (OSF project [m2abp](https://osf.io/m2abp/), CC BY 4.0) | Data shared by the data owner (Isabel Thielmann) for this project, with permission to share. The panel pseudonym and all other waves' columns were removed |
| `thielmann2016_trust_norms` (OSF [7zp4v](https://osf.io/7zp4v/)), `thielmann2016_trust_anonymity` (OSF [h7p5t](https://osf.io/h7p5t/)), `nielsen2020_humans_computers` (OSF [hav5c](https://osf.io/hav5c/)), `thielmann2017_seeing_is_knowing` (OSF [m35b8](https://osf.io/m35b8/)), `hilbig2024_dark_games` (OSF [5vjws](https://osf.io/5vjws/)): data, materials, processed files | CC BY 4.0 (the OSF projects' license). In `nielsen2020_humans_computers`, time stamps, response ids and free-text answers were removed from the data |
| `columbus2021_parochial_reciprocity` (OSF [f74be](https://osf.io/f74be/)), `columbus2023_outgroup_harm` (OSF [5d642](https://osf.io/5d642/)), `columbus2019_situational_affordances` (OSF [br8kf](https://osf.io/br8kf/)), `boehm2024_altruism_parochialism` (OSF [rg6vy](https://osf.io/rg6vy/)): data, Qualtrics files, processed files | Shared with the data owners' permission; public, no license specified. Time stamps, response ids and empty identity columns were removed from the data |
| Article PDFs | Not included; publisher terms apply |
| Raw exports with participant identifiers | Not included |

The data owners agreed to publication and model training, so every record has `publication_allowed: true` and
`training_allowed: true` in its metadata.
