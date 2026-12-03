# Uğurlar & Posten: trust games with close and distant partners (DFG project, 2019–2020)

Unpublished online studies by Pınar Uğurlar and Ann-Christin Posten (University of Cologne), run on MTurk with
US residents. **Citation to be confirmed.**

> **ORDER ASSUMED** (five of six studies). The randomized decisions were shown in random order, and the exports do
> not record it: the six partner blocks (ACP_DFG_1), the 36 return pages (ACP_DFG_2), the six SVO items
> (ACP_DFG_5) and the six return pages (ACP_DFG_7, ACP_DFG_12). The records use the order the survey lists them in.
> Each record says so in `metadata.decision_order`. The order cannot be recovered (see below). ACP_DFG_16 has a fixed
> order.

**Question:** does closeness to the other player change how much people trust, return and expect to be trusted?

## Studies

All games are hypothetical. In most studies the participant is Participant B of a trust game (Berg et al., 1995)
and states, for each amount Participant A might send (strategy method), how much to send back; the amount sent
is tripled.

| Study (`original_data/`) | Survey | Data collected | Rows | Design (from the survey export or preregistration) |
|---|---|---|---|---|
| `acp_dfg_1` | ACP_DFG_1_6.3.2019 | March 2019 | 109 | Participant B with six imagined partners, within subjects: immediate kin, close friend, extended kin, acquaintance, a person from one's state, a person from another state. For each, returns for $1–$6 sent; then closeness ratings, the amount each would really send, and how much one would send as Participant A |
| `acp_dfg_2` | ACP_DFG_2_22.04.2019 | April 2019 | 109 | As `acp_dfg_1`, but each of the 36 partner × amount decisions on its own page, in random order. AsPredicted #22508 |
| `acp_dfg_5` | ACP_DFG_5_11142019 | November 2019 | 545 | No trust game. A close (#1 on a list of 100 people) or a distant (#100) person (`close.0`: 1 = close, 2 = distant), crossed with that person's imagined answer to sharing mood results (`trust`: 1 = accepts, 2 = refuses, 3 = no answer shown). PANAS, comfort with sharing one's own results, perceived trust, then the SVO Slider Measure (six items, random order) with that person, closeness, background. Preregistration in Drive (no AsPredicted number) |
| `acp_dfg_7` | ACP_DFG_7_031219 | December 2019 | 351 | Participant B ($6 each, amount sent tripled) with a stranger (`closeness` 1, control) or after listing five similarities (2, labelled `close`) or five differences (3, labelled `distant`) with Participant A, between subjects. Worked example (`Q231`, `Q232_*`), then returns for $1–$6, each on its own page in random order; closeness, expected sending, own sending as Participant A |
| `acp_dfg_12` | ACP_DFG_12_020320 | March 2020 | 399 | Close vs. distant partner (`close`) × money vs. time (`game`: 1 = time, 2 = money), between subjects. Time: everyone has 15 one-minute blocks of a Letter Search Task (mark the words that contain "a"), practised first (`Q106`, `Q110`); A can do 0–5 of B's blocks, which saves B three blocks each, and B can do 0–5 of A's blocks in return. Money: $5 each; A sends $0–$5, tripled; B returns $0–$5 from the own endowment, also tripled. Worked example (`Q118`, `Q122_*` or `Q139`, `Q143_*`), then returns for 0–5 sent, each on its own page in random order, then perceived trust for each amount, also in random order |
| `acp_dfg_16` | ACP_DFG_16_180620 | June 2020 | 310 | Close vs. distant partner (`close`: 1 = close, 2 = distant). Participant B ($6 each, amount sent tripled); instructions with example screens (not answered), then perceived trust for $0–$6 sent (one grid), then returns for $1–$6 (one form). AsPredicted #43133 |

`Rows` counts every response in the export, including people who stopped early. Every row is kept; nobody has
been excluded yet.

## Sources and what is missing

| Study | Survey participants saw | Decision order | Other |
|---|---|---|---|
| `acp_dfg_1` | Available: Word export of the Qualtrics survey in `original_data/materials/`; every question label in the data appears in it word for word | Not recorded: the six partner blocks were randomized ("BlockRandomizer: 6") and the export has no display-order columns | — |
| `acp_dfg_2` | Available: Word export of the Qualtrics survey; every question label in the data appears in it word for word | Not recorded: 36 blocks in random order, no display-order columns | — |
| `acp_dfg_5` | Available: `.qsf` and Word export. The SVO items are images; their amounts are listed below | Not recorded: the six SVO items were randomized ("BlockRandomizer: 6 of 6") | The perceived-trust item has no display logic, so `trust` = 3 participants rated it without the sentence that introduces it. `close` was set by a randomizer without even presentation (266 close, 279 distant) |
| `acp_dfg_7` | Available: `.qsf` and Word export | Not recorded: the six return decisions were randomized ("BlockRandomizer: 6 of 6") | `Q98` ("Please think of Participant A while responding…") requires `closeness` = 2 and = 3 at once, so nobody saw it. The decision pages have no $0 row |
| `acp_dfg_12` | Available: `.qsf` and Word export | Not recorded: the six returns and the six perceived-trust ratings were each randomized | — |
| `acp_dfg_16` | Available: `.qsf` and Word export | **Fixed**: the survey flow has no active randomizer (two empty ones), so the order is the order of the survey | The example screen shows a $0 row, but the decision form starts at $1 |

The `.qsf` files and Word exports of ACP_DFG_5, 7, 12 and 16 were shared by Pınar Uğurlar on 27 November 2026.
Their wording matches the question labels in the data word for word (checked for every labelled column). None of
the six data exports has display-order (`_DO`) or randomizer columns, so each participant's order in the randomized
parts cannot be recovered from the files.

**The order is unavailable.** Qualtrics keeps each participant's viewing order with the responses and exports it only
when "Export viewing order data for randomized surveys" is ticked. The surveys ran on Pınar Uğurlar's University of Cologne Qualtrics account, which she can no longer reach (27 November 2026), so the order cannot be re-exported. It could come only from the University of Cologne's Qualtrics administrators or a co-author who still has the surveys. The `.qsf` files above are copies made in
her Özyeğin account in January 2025 that were never activated, so they hold no responses. The page timers in the data
(`ACP_DFG_1`: one per partner block; `ACP_DFG_5`, `ACP_DFG_12`: practice pages only) record seconds since each page
opened, not clock times, so they cannot order the pages either.

**ACP_DFG_5 SVO items** (from the images in the Word export; regions 1–9 run left to right, checked against the
region coordinates in the `.qsf`). They are the six primary items of the SVO Slider Measure (Murphy, Ackermann &
Handgraaf, 2011):

| Item | Row | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| `SVO_one` | You / other | 85 / 85 | 85 / 76 | 85 / 68 | 85 / 59 | 85 / 50 | 85 / 41 | 85 / 33 | 85 / 24 | 85 / 15 |
| `SVO_two` | You / other | 85 / 15 | 87 / 19 | 89 / 24 | 91 / 28 | 93 / 33 | 94 / 37 | 96 / 41 | 98 / 46 | 100 / 50 |
| `SVO_three` | You / other | 50 / 100 | 54 / 98 | 59 / 96 | 63 / 94 | 68 / 93 | 72 / 91 | 76 / 89 | 81 / 87 | 85 / 85 |
| `SVO_four` | You / other | 50 / 100 | 54 / 89 | 59 / 79 | 63 / 68 | 68 / 58 | 72 / 47 | 76 / 36 | 81 / 26 | 85 / 15 |
| `SVO_five` | You / other | 100 / 50 | 94 / 56 | 88 / 63 | 81 / 69 | 75 / 75 | 69 / 81 | 63 / 88 | 56 / 94 | 50 / 100 |
| `SVO_six` | You / other | 100 / 50 | 98 / 54 | 96 / 59 | 94 / 63 | 93 / 68 | 91 / 72 | 89 / 76 | 87 / 81 | 85 / 85 |

## Records

`processed_data/exp1.csv` to `exp6.csv` hold ACP_DFG_1, 2, 5, 7, 12 and 16, one row per recorded answer; participants
without any game decision are left out (30 in ACP_DFG_16). `prompts.jsonl.zip` has one record per participant:
1,793 records with 23,331 marked responses.

| Experiment | Study | Participants | Game responses in the text |
|---|---|---|---|
| exp1 | ACP_DFG_1 | 109 | worked example (7 fields), then 6 partners × 6 returns |
| exp2 | ACP_DFG_2 | 109 | worked example, then 36 returns, one per page |
| exp3 | ACP_DFG_5 | 545 | the six SVO choices |
| exp4 | ACP_DFG_7 | 351 | worked example, then 6 returns, one per page |
| exp5 | ACP_DFG_12 | 399 | worked example, then 6 returns (dollars or blocks of the letter-search task), one per page |
| exp6 | ACP_DFG_16 | 280 | 6 returns on one form (fixed order) |

The text follows the survey the participant's condition showed, read from the `.qsf` by
[scripts/qualtrics_flow.py](../scripts/qualtrics_flow.py) (ACP_DFG_1 and 2, which have only a Word export: by
[scripts/qualtrics_docx.py](../scripts/qualtrics_docx.py)), HTML and pictures removed. Not the survey's own text,
and listed in each record's metadata:

- `[initials]` stands for the initials the participant typed for the imagined #1 or #100 person, which later screens
  repeat (ACP_DFG_5, 12, 16); `[your answer]` and `[your five answers]` for the descriptions the participants typed
  (ACP_DFG_1, 2, 7). These answers are not kept, because they could identify a person.
- The response sentences ("You would send back <<…>> dollars.", "You would complete <<…>> blocks.", "You enter
  <<…>>." for the worked example, and "You choose <<85-50>>." for an SVO item) and the SVO items' options, which were
  pictures.

The worked example's fields ("Please fill out, if you are Participant A / B") are marked as practice. Ratings,
expectations, the closeness check and background answers are fields beside the text. Entries are kept as typed
(e.g. 1.50, .5, A), including amounts above the stated maximum. The authors agreed to publication and training
(`training_allowed: true`).

## Files

| Path | Contents |
|---|---|
| `original_data/<study>_source.csv` | De-identified Qualtrics export, one row per response, every row kept; answers as their SPSS value labels; `source_row` is the row in the original file |
| `original_data/<study>_question_labels.json` | Question wording and answer labels of every kept column, as stored in the export |
| `original_data/materials/` | The Word exports of all six Qualtrics surveys (`ACP_DFG_<n>_<date>.docx`); the Qualtrics project files (`.qsf`) of ACP_DFG_5, 7, 12 and 16; and, for each `.qsf`, its participant-facing text in flow order (`*_survey.md`, made by [scripts/qsf_to_text.py](../scripts/qsf_to_text.py)) |
| `original_data/prepare_source.py` | Makes the extracts from the raw exports (not committed); see [scripts/deidentify_spss.py](../scripts/deidentify_spss.py) |
| `original_data/source_codebook.csv` | Every column of every extract with a provisional role (game decision, practice example, expectation, …), question and answer labels; made by [scripts/source_codebook.py](../scripts/source_codebook.py) |
| `processed_data/exp1.csv` … `exp6.csv`, `CODEBOOK.csv` | The processed data and what each column means |
| `preprocess_data.py`, `generate_prompts.py` | Build the processed data and the records from `original_data/`, and check them |
| `prompts.jsonl.zip` | One record per participant |

**Removed from the raw exports:** IP address, location, response ID, recipient and external-reference fields,
start, end and recorded time (the duration is kept) and every free-text answer (comments, descriptions of the
imagined people, partners' initials). The removed columns of each study are listed by `prepare_source.py` when it
runs.

**Source:** Google Drive folder "Data_AI_Tahmineh/ACP_DFG Studies", shared by Pınar Uğurlar (30 September 2026);
downloaded 26 November 2026. The surveys of ACP_DFG_5, 7, 12 and 16 were added to the same folder on 27 November
2026 and downloaded that day.
