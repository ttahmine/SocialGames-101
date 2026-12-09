# SocialGames-101

SocialGames-101 collects decision-level data from economic games on social
preferences (cooperation, trust, fairness and punishment) and puts every study
in the same format. Each participant's session is also written out in plain
language, so the data can be used to train and test language models of human
decisions.

**Current coverage:** 69 experiments from 26 studies, 35,502 participants and
207,112 allocation decisions and 22,544 recorded punishment responses.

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
| [clemens2026_dictator_war](clemens2026_dictator_war/) | Dictator games with partners from different countries and positions on a war: Study 1, 6 hypothetical games, and Study 2, 8 games, online in Germany and Serbia (German and Serbian); Study 3, 4 games on a fictional planet, UK. Study 2 ORDER ASSUMED: the game order was random and not recorded; Studies 1 and 3 recorded | Partner's country or alien nation and position (Russia's war, weapons deliveries, sanctions, or the fictional war) | 1,178 | 7,070 |
| [dorrough2019_multinational_pd](dorrough2019_multinational_pd/) | Prisoner's dilemma (give-some game) with a randomly chosen person, then one person from each of 6 countries, with expectations; USA, Australia and Austria (English and German). ORDER ASSUMED: the country order was random and not recorded | Partner's country | 600 | 4,200 |
| [ugurlar2016_trust_memory](ugurlar2016_trust_memory/) | Trust game as the sender, 8 of 15 rounds (one good each) per partner, then recall of the amounts sent; in two studies also the SVO Slider Measure (6 items); online, USA (5 studies). ORDER ASSUMED: the rounds were drawn and ordered at random and the order was not recorded | Partner close (#1 on an imagined list) or distant (#100), between or within subjects; in one study a person from daily life | 1,575 | 20,297 |
| [ugurlar2019_trust_closeness](ugurlar2019_trust_closeness/) | Trust game as the returner (strategy method) in five studies, SVO Slider Measure (6 items) in one; online, USA (6 studies). ORDER ASSUMED: the randomized return pages were not recorded (one study has a fixed order) | Partner's closeness (kin, friend, acquaintance, in-group, out-group; or close vs. distant); currency (money vs. time) | 1,793 | 17,234 |
| [ugurlar2024_turkish_multcat_pd](ugurlar2024_turkish_multcat_pd/) | Prisoner's dilemma (give-some game) with four minimal-group partners, in Turkish. ORDER ASSUMED: the partner order was random and not recorded in the export | Partner shares 0–2 of 2 minimal-group categories | 204 | 812 |
| [ugurlar2026_similarity_games](ugurlar2026_similarity_games/) | Trust game as the sender (Similarity Trust), one hypothetical decision; Prolific, USA (English) | Before the decision: list five ways you and Player B might be similar, or might differ | 199 | 199 |
| [ugurlar2026_similarity_games](ugurlar2026_similarity_games/) | Take game (both players take from each other's $10 at once; what is not taken is doubled), one hypothetical decision (Take Similarity); Prolific, USA (English) | Before the decision: list five ways you and Player B might be similar, or might differ | 200 | 200 |
| [thielmann2020_prosocial_personality](thielmann2020_prosocial_personality/) | One of six one-shot games per person, assigned at random: public goods, trust game as trustor or as trustee (strategy method, 6 decisions), spite game as proposer or responder, volunteer's dilemma; wave 6 of a six-wave online panel, Germany (German). ORDER ASSUMED for the trustee's six decisions: as listed in the materials | Which game (between subjects) | 2,651 | 4,936 |
| [thielmann2020_prosocial_personality](thielmann2020_prosocial_personality/) | SVO Slider Measure (6 items), wave 5 of the same panel | None | 2,709 | 16,252 |
| [thielmann2016_trust_norms](thielmann2016_trust_norms/) | Trust game as the trustor, with how much one should and wants to send stated first; Study 2 adds a dictator game; online, Germany (German, 2 studies) | Study 2: trust game or dictator game first | 225 | 342 |
| [thielmann2016_trust_anonymity](thielmann2016_trust_anonymity/) | Binary trust game (keep or pass on 3€); online panel, Germany (German) | Hypothetical vs. incentivized (the randomized-response group is left out) | 641 | 641 |
| [nielsen2020_humans_computers](nielsen2020_humans_computers/) | The same game twice, with a real person and with a computer: dictator game (Study 1), two-person public goods game (Study 2), four-person public goods game (Study 3); Prolific, USA (English) | Partner: human vs. computer; order random and recorded | 1,094 | 2,188 |
| [thielmann2017_seeing_is_knowing](thielmann2017_seeing_is_knowing/) | Dictator game (10€ or 5€); Germany (German, 2 studies); Study 2 also a cheating quiz (kept as a field) | Study 2: game before or after the quiz | 206 | 206 |
| [hilbig2024_dark_games](hilbig2024_dark_games/) | One hypothetical two-option game per study: binary dictator, ultimatum proposer and responder, uncostly retaliation, faith game, prisoner's dilemma, chicken, stag hunt; online, Germany (German, 8 of 10 studies). The data hold only prosocial vs. not | Which game (between studies) | 8,407 | 8,407 |
| [hilbig2016_forgiveness_retaliation](hilbig2016_forgiveness_retaliation/) | Uncostly retaliation game: the allocator gives 5 or 2,50 of 10 Euro, the recipient takes 7,50, 5, 2,50 Euro or nothing from the allocator; German lab studies (German, 2 studies); Study 2 first the 15-item SVO Slider Measure. ORDER ASSUMED in Study 2: the SVO items were shown in random order, not recorded | Role (allocator or recipient) | 260 | 1,820 |
| [columbus2021_parochial_reciprocity](columbus2021_parochial_reciprocity/) | SVO Slider Measure (6 items) with a Democrat and with a Republican; the next day an intergroup game (100 tokens to self, own group, or own group at the other group's cost), with beliefs; Prolific, US Democrats (English). Order of blocks, items and decisions as recorded | Partner's party; whether the other group's harmful allocations count | 983 | 13,762 |
| [columbus2023_outgroup_harm](columbus2023_outgroup_harm/) | Intergroup game (100 tokens to self, own group, or own group at the other group's cost), one decision; Prolific (English, Study 2) | None | 698 | 698 |
| [columbus2019_situational_affordances](columbus2019_situational_affordances/) | Prisoner's dilemma with 10€ (transfers doubled), framed as a stock market or community game, one transfer and eleven conditional transfers; online (German, Study 2) | None | 1,000 | 12,000 |
| [boehm2024_altruism_parochialism](boehm2024_altruism_parochialism/) | Individual and group SVO sliders, then an intergroup game (10 points: keep, own team, or own team at the other team's cost), Democrats vs Republicans (Study 3, English); group and individual SVO sliders with groups the participant identifies with (Study 5, English); the same sliders and a one-project intergroup game with Schalke and Dortmund fans (Study 2, German); group and individual SVO sliders and ten between-group items with business and engineering students (Study 1, first wave, German) | Study 3: individual SVO partner unknown or own party; Studies 2, 3 and 5: group or individual SVO tasks first | 1,175 | 21,232 |
| [mischkowski2022_negotiation_pgg](mischkowski2022_negotiation_pgg/) | Public goods game in groups of four (800 cents each, doubled) after an optional three-minute negotiation of minimum contributions, with a guess how many others join; German lab study (German, lab part of a two-part study) | Common commitment (the lowest proposal binds every negotiator) vs. individual commitments | 248 | 1,353 |
| [mischkowski2022_negotiation_pgg](mischkowski2022_negotiation_pgg/) | SVO Slider Measure (15 items) and a one-shot public goods game in groups of four (400 cents each, doubled) with a contribution for each average contribution of the others (strategy method); German online study (German, online part of the same two-part study) | None; the two tasks in random order | 287 | 10,619 |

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
[How to contribute](#when-a-field-has-more-than-one-value).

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
| `metadata` | Treatment, data source, whether the session is complete, notes on anything missing, and `constructed_text`: any sentence the text adds because the participant knew it but no screen said it. |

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
python ugurlar2026_similarity_games/preprocess_data.py
python thielmann2020_prosocial_personality/preprocess_data.py
python thielmann2016_trust_norms/preprocess_data.py
python thielmann2016_trust_anonymity/preprocess_data.py
python nielsen2020_humans_computers/preprocess_data.py
python thielmann2017_seeing_is_knowing/preprocess_data.py
python hilbig2024_dark_games/preprocess_data.py
python hilbig2016_forgiveness_retaliation/preprocess_data.py
python columbus2021_parochial_reciprocity/preprocess_data.py
python columbus2023_outgroup_harm/preprocess_data.py
python columbus2019_situational_affordances/preprocess_data.py
python boehm2024_altruism_parochialism/preprocess_data.py
python mischkowski2022_negotiation_pgg/preprocess_data.py
python scripts/audit_shared_fields.py   # checks all studies against the shared codebook
```

For two full rebuilds with byte-for-byte CSV/ZIP comparisons, run `python scripts/check_reproducibility.py`.

## How to contribute

### Which studies fit

Economic games whose main question is about social preferences: cooperation,
trust and reciprocity, fairness, and mechanisms such as punishment,
communication and group identity. [SCOPE.md](SCOPE.md) lists example games and
research questions and what is out of scope. If you are unsure, open an issue.

### What you need

1. **Decision-level data:** each participant's choices as they were made, not
   averages or totals (e.g. each punishment target, not only the total spent).
2. **The original instructions** participants saw, including their roles.
3. **Each participant's treatment,** when the design assigns treatments. If the
   data do not record it, explain how you inferred it, and leave out anyone you
   cannot place.
4. **The order of events:** which decisions came first, and in which round.
5. **Permission to share** the data and instructions. Remove participant
   identifiers (e.g. Prolific IDs, IP addresses) before adding the data.

A study that lacks any of these is not added. If only a small point is unclear
(e.g. one variable's unit, or instructions that differ slightly from the data),
ask the authors and document their answer in the study README; until then the
study waits.

### Steps

1. **Open an issue** describing the study, so no one else starts on it.
2. **Fork the repository and create a branch** named after the study folder.
3. **Create the folder** `authorYEAR_game` (first author, year, short game name,
   lowercase, e.g. `posten2025_public_goods`) with:
   - `original_data/`: the de-identified data and instructions, plus a short
     README saying where each file comes from.
   - `preprocess_data.py` (or `.R`): reads `original_data/` and writes
     `processed_data/exp1.csv` (`exp2.csv`, … for more experiments) with one row
     per decision or questionnaire answer, in the order they happened.
   - `CODEBOOK.csv`: one line per column of your processed data, with the
     headers `Field`, `Meaning in this study` and `Source` (the original column
     or material it comes from).
   - `generate_prompts.py` (or `.R`): writes `prompts.jsonl.zip` (see below).
   - `README.md`: citation, link to the data, the design (game, roles, rounds,
     treatments, incentives) and any limitations.
4. **Check your study** with `python scripts/audit_shared_fields.py`.
5. **Open a pull request.** Files of 100 MB or more need [Git LFS](https://git-lfs.com/).

### Columns

Use the column names in the shared [CODEBOOK.csv](CODEBOOK.csv). Include only the
columns your study needs, and don't add a column whose values follow from other
columns. For example, the endowment or multiplier stays in the instructions.
Use the shared codebook's column order: `participant_type` follows `participant_id`,
and `partner_type` follows `partner_id` when that identifier is recorded. Omit
unrecorded partner IDs instead of inventing them. Document the unit of `duration`.
If your game needs a concept the codebook does not have, propose it in your issue
so it can be added for everyone.

A few distinctions matter across games:

- **Response order:** `response_order` is the chronological position of a
  participant's game response within the session, starting at 0, across games,
  stages and rounds. Leave it blank for non-game responses (comprehension
  checks, questionnaires, background questions). Do not use it to infer a
  missing match position.
- **Treatment vs. groups:** `treatment` is the condition assigned to the
  participant or interaction. Variation already shown by another field, such as
  the partner's group, is not repeated in `treatment`. If you had to infer the
  assignment, document how and how certain it is.
- **Game, stage and round:** `game` identifies a distinct match; `stage` names
  the response stage (e.g. contribution, punishment); `round` is used only for
  repeated rounds within that match. Separate one-shot matches get different
  game numbers even if the materials call them rounds. Do not embed match
  numbers in stage labels or duplicate game as round. Delayed punishment and
  retrospective items can refer to an earlier game; response_order retains
  where their responses occur. Use `unknown` for an applicable but unrecorded
  match position, and blank outside a specific game.
- **Question vs. feedback:** `question` holds only what the participant is asked.
  Anything that reports an earlier action is `feedback`: others' contributions,
  payoffs, the offer a responder is deciding on, or a co-player's contribution
  shown next to a punishment input. Hypothetical situations in a strategy-method
  question (e.g. "if someone invested 0 pennies") are part of the question.
  Feedback goes on the row of the next response it precedes. Feedback shown
  after the last response (e.g. the final round's earnings) gets a final row of
  its own, with `response` and `response_order` blank.
- **Answers the participant did not give:** when a participant does not answer
  and the platform records a default instead (e.g. after a time limit), leave
  `response` blank and mark the session as not complete in `session_status`
  (`incomplete`, or `left_after_round_4` if the participant also left).
- **Practice rounds:** an unpaid practice decision is still a game response:
  give it a `response_order` like any other, and a `stage` that starts with
  `practice` (e.g. `practice contribution`), so it can be told apart from paid
  decisions. Comprehension questions are not practice rounds.
- **Chat and other messages:** a message a player writes (chat, free-text
  notes) is not a game response: it has no set of possible answers and does
  not change payoffs. Code it like questionnaire answers: one row per message,
  in the order it happened, with `stage` `chat`, `response_order` blank and
  the text as published in `response`. `round`
  says when it was sent and `partner_id` who could read it. Whether players
  could send messages is part of `treatment`.

#### When a field has more than one value

Any field can hold several values when the game needs it, for example several
treatment factors, several partners, an allocation across accounts, or several
pieces of feedback after one decision. Write them as numbered pairs,
`label=value` separated by `; ` (semicolon and space). The column name never
changes; only the labels inside the cell are numbered. A label made of two parts
numbers both parts, e.g. `partner_1_type_2` (the second type dimension of the
first partner) or `partner_2_account_1`.

| Label | Used for |
|---|---|
| `partner_1`, `partner_2`, … | other players |
| `type_1`, `type_2`, … | dimensions of one player's type |
| `partner_1_type_1`, `partner_1_account_2`, … | two parts, both numbered: a dimension or account of one of several partners |
| `account_1`, `account_2`, … | accounts a decision is split across |
| `factor_1`, `factor_2`, … | treatment factors |
| `item_1`, `item_2`, … | any other piece, such as an outcome shown as feedback |
| `partner_1_item_1`, … | in `feedback`, a piece about one partner (e.g. their contribution); a bare `partner_1` is never used in `feedback` |

| Field | Example |
|---|---|
| `treatment` | `factor_1=limited; factor_2=allowed` (information, communication) |
| `partner_id` | `partner_1=P002; partner_2=P003` |
| `participant_type` | `type_1=white; type_2=liberal` (ethnicity, politics) |
| `partner_type` | `type_1=Blue; type_2=Square` (one partner: color, shape) |
| `partner_type` | `partner_1_type_1=Blue; partner_1_type_2=Square; partner_2_type_1=Green; partner_2_type_2=Square` (two partners) |
| `response` | `account_1=10; account_2=0` (one decision split across two accounts) |
| `feedback` | `partner_1_item_1=5; partner_2_item_1=8; item_1=12` (each partner's contribution, then own payoff) |

- **Numbers** start at 1 and run without gaps (1, 2, 3, …) within each kind, and
  within each first part of a two-part label (`partner_1_type_1`, `partner_1_type_2`, …).
  Partner numbers are the exception: see the next point.
- **The study codebook** says what each number means, e.g. "type_1 is color,
  type_2 is shape" or "account_1 is the private account".
- **One value** stays plain (e.g. `trust`, `7`).
- **Separate answers** are separate rows, not several values in one row. A row
  holds several values only when they belong to one decision or one piece of
  information.
- **Other players** are numbered from the participant's point of view (the
  participant is never numbered), in the order the participant meets them and,
  within a group, in the source's player order. The same person keeps the same
  number in every field and every row of the session. When partners change
  between rounds, later rounds therefore continue the count (`partner_4`,
  `partner_5`, …), and a pair that does not apply is left out, so partner
  numbers in a cell may skip.
- **Missing values:** `unknown` when a value applies but was not recorded; leave
  the pair out when it does not apply.

Two more rules keep fields comparable across games. `treatment` holds only what
the experimenters manipulated; observed characteristics are not treatments. And
`participant_type` and `partner_type` hold each player's own group (e.g.
`liberal`); whether a partner is ingroup or outgroup follows from the two, so it
is not stored unless group similarity itself was manipulated (then it is a
treatment factor, e.g. `ingroup` or `outgroup`).

Example: a dictator game with two recipients (illustrative, not from a current
study). Whether the decision was public or private (`factor_1`), and the second
recipient's stated need (`factor_2`), were manipulated; one row for the
participant, who divides 30 tokens. The partner types have one dimension,
political group (`type_1`); the second recipient's group was not recorded, so it
is `unknown`:

```
participant_id,treatment,role,game,stage,response_order,partner_id,partner_type,question,response_set,response
P001,factor_1=public; factor_2=high,dictator,1,allocation,0,partner_1=P002; partner_2=P003,partner_1_type_1=liberal; partner_2_type_1=unknown,How many of your 30 tokens do you give to each recipient?,whole tokens summing to at most 30,partner_1=10; partner_2=5
```

`scripts/audit_shared_fields.py` checks column names, records and this format, but not
meaning: it cannot tell, for example, whether a factor was manipulated or only
observed. A reviewer checks that your columns follow these definitions.

One row from a public goods game with peer punishment (Posten et al., Study 3,
some columns). The question is a co-player's contribution and the response is
the deduction the participant chose:

```
participant_id,treatment,game,stage,response_order,question_id,question,response_set,response
PG3_004,distrust,1,punishment,2,Q134_1_4,If someone invested 0 pennies in the BLUE (group) investment,"whole pennies, up to 15 as instructed (entry not capped)",10
```

### Plain-language records

`prompts.jsonl` has one line per participant:

- `text`: the original instructions word for word and the game context the
  participant saw, followed by their game responses in order and any feedback
  shown. Mark each game response with `<< >>`, exactly as recorded; nothing else
  is marked. Use the instructions of the participant's own treatment. Keep the
  text under 32,000 tokens.
- `experiment` and `participant_id`.
- Fields next to the text: background answers (`age`, `gender`, …), and
  comprehension and questionnaire answers, each with the question and options
  the participant saw.
- `metadata`: treatment, whether the session is complete, and anything left out.

Don't add anything the participant did not see, such as feedback that was not
shown.

The rules are the same for every study. In Python, use
[scripts/render_prompts.py](scripts/render_prompts.py): your
`generate_prompts.py` then only supplies the instructions, one response
sentence per stage, and the names of numbered labels.

### Checklist

- [ ] `README.md` with the citation and a data link
- [ ] `original_data/` with a README naming each file's source
- [ ] `processed_data/`, `CODEBOOK.csv`, `prompts.jsonl.zip`
- [ ] `preprocess_data.py` runs from a fresh clone using only files in the repository
- [ ] `python scripts/audit_shared_fields.py` passes
- [ ] Participant and decision counts match the source
- [ ] Permission to share is added to the License table in the main README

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
| `ugurlar2016_trust_memory`, `ugurlar2019_trust_closeness`, `ugurlar2024_turkish_multcat_pd`, `ugurlar2026_similarity_games`: de-identified data, Qualtrics survey exports | Shared by the data owner (Pınar Uğurlar) for this project, with permission to share. IP address, location, Prolific and response IDs, clock times and free-text answers were removed from the raw exports (in `ugurlar2026_similarity_games` the listing answers, the manipulation, are kept) |
| `thielmann2020_prosocial_personality`: de-identified wave-6 extract of the PPP data; Items & Materials and data-cleaning overview (OSF project [m2abp](https://osf.io/m2abp/), CC BY 4.0) | Data shared by the data owner (Isabel Thielmann) for this project, with permission to share. The panel pseudonym and all other waves' columns were removed |
| `thielmann2016_trust_norms` (OSF [7zp4v](https://osf.io/7zp4v/)), `thielmann2016_trust_anonymity` (OSF [h7p5t](https://osf.io/h7p5t/)), `nielsen2020_humans_computers` (OSF [hav5c](https://osf.io/hav5c/)), `thielmann2017_seeing_is_knowing` (OSF [m35b8](https://osf.io/m35b8/)), `hilbig2024_dark_games` (OSF [5vjws](https://osf.io/5vjws/)): data, materials, processed files | CC BY 4.0 (the OSF projects' license). In `nielsen2020_humans_computers`, time stamps, response ids and free-text answers were removed from the data |
| `columbus2021_parochial_reciprocity` (OSF [f74be](https://osf.io/f74be/)), `columbus2023_outgroup_harm` (OSF [5d642](https://osf.io/5d642/)), `columbus2019_situational_affordances` (OSF [br8kf](https://osf.io/br8kf/)), `boehm2024_altruism_parochialism` (OSF [rg6vy](https://osf.io/rg6vy/)), `hilbig2016_forgiveness_retaliation` (OSF [ntmhv](https://osf.io/ntmhv/)): data, Qualtrics files, survey files, processed files | Shared with the data owners' permission; public, no license specified. Time stamps, response ids and empty identity columns were removed from the data |
| `mischkowski2022_negotiation_pgg` (OSF [sx5b2](https://osf.io/sx5b2/)): de-identified online and lab data, negotiation proposals, oTree templates and screenshots sent by the authors, processed files | Shared with the data owners' permission. Names, chat text and clock times were removed from the data |
| Article PDFs | Not included; publisher terms apply |
| Raw exports with participant identifiers | Not included |

The data owners agreed to publication and model training, so every record has `publication_allowed: true` and
`training_allowed: true` in its metadata.
