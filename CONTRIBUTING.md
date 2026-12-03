# Adding a study

## Which studies fit

Economic games whose main question is about social preferences: cooperation,
trust and reciprocity, fairness, and mechanisms such as punishment,
communication and group identity. [SCOPE.md](SCOPE.md) lists example games and
research questions and what is out of scope. If you are unsure, open an issue.

## What you need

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

## Steps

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

## Columns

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

### When a field has more than one value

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

## Plain-language records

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

The rules are the same for every study and are written down in
[PROMPT_RULES.md](PROMPT_RULES.md). In Python, use
[scripts/render_prompts.py](scripts/render_prompts.py): your
`generate_prompts.py` then only supplies the instructions, one response
sentence per stage, and the names of numbered labels.

## Checklist

- [ ] `README.md` with the citation and a data link
- [ ] `original_data/` with a README naming each file's source
- [ ] `processed_data/`, `CODEBOOK.csv`, `prompts.jsonl.zip`
- [ ] `preprocess_data.py` runs from a fresh clone using only files in the repository
- [ ] `python scripts/audit_shared_fields.py` passes
- [ ] Participant and decision counts match the source
- [ ] Permission to share is added to the License table in the main README
