# Uğurlar & Posten: trust games with close and distant partners (DFG project, 2019–2020)

An unpublished online study by Pınar Uğurlar and Ann-Christin Posten (University of Cologne), run on MTurk with
US residents. **Citation to be confirmed.**

> **Only ACP_DFG_16 is included.** The project ran six studies. In five of them (ACP_DFG_1, 2, 5, 7 and 12) the
> decisions were shown in random order, the exports do not record that order, and it cannot be recovered (the
> surveys ran on a University of Cologne Qualtrics account that Pınar Uğurlar can no longer reach). Following the SocialGames-101
> rule for such cases, those five studies are left out. ACP_DFG_16 has a fixed order.

**Question:** does closeness to the other player change how much people return and expect to be trusted?

## Study

The game is hypothetical. The participant is Participant B of a trust game (Berg et al., 1995) and states, for each
amount Participant A might send (strategy method), how much to send back; the amount sent is tripled.

| Study (`original_data/`) | Survey | Data collected | Rows | Design (from the survey export or preregistration) |
|---|---|---|---|---|
| `acp_dfg_16` | ACP_DFG_16_180620 | June 2020 | 310 | Close vs. distant partner (`close`: 1 = close, 2 = distant). Participant B ($6 each, amount sent tripled); instructions with example screens (not answered), then perceived trust for $0–$6 sent (one grid), then returns for $1–$6 (one form). AsPredicted #43133 |

`Rows` counts every response in the export, including people who stopped early. Every row is kept; nobody has
been excluded yet.

## Sources

| Study | Survey participants saw | Decision order | Other |
|---|---|---|---|
| `acp_dfg_16` | Available: `.qsf` and Word export | **Fixed**: the survey flow has no active randomizer (two empty ones), so the order is the order of the survey | The example screen shows a $0 row, but the decision form starts at $1 |

The `.qsf` file and Word export were shared by Pınar Uğurlar on 27 November 2026. Their wording matches the question
labels in the data word for word (checked for every labelled column).

## Records

`processed_data/exp6.csv` holds ACP_DFG_16, one row per recorded answer; participants without any game decision are
left out (30). The file keeps the name `exp6.csv` it had when the five left-out studies were `exp1.csv` to
`exp5.csv`. `prompts.jsonl.zip` has one record per participant: 280 records with 1,623 marked responses.

| Experiment | Study | Participants | Game responses in the text |
|---|---|---|---|
| exp6 | ACP_DFG_16 | 280 | 6 returns on one form (fixed order) |

The text follows the survey the participant's condition showed, read from the `.qsf` by
[scripts/qualtrics_flow.py](../scripts/qualtrics_flow.py), HTML and pictures removed. Not the survey's own text,
and listed in each record's metadata:

- `[initials]` stands for the initials the participant typed for the imagined #1 or #100 person, which later screens
  repeat. These are not kept, because they could identify a person.
- The response sentences ("You would send back <<…>> dollars.").

Ratings, expectations, the closeness check and background answers are fields beside the text. Entries are kept as
typed, including amounts above the stated maximum. The authors agreed to publication and training
(`training_allowed: true`).

## Files

| Path | Contents |
|---|---|
| `original_data/acp_dfg_16_source.csv` | De-identified Qualtrics export, one row per response, every row kept; answers as their SPSS value labels; `source_row` is the row in the original file |
| `original_data/acp_dfg_16_question_labels.json` | Question wording and answer labels of every kept column, as stored in the export |
| `original_data/materials/` | The Word export and the Qualtrics project file (`.qsf`) of ACP_DFG_16, and the `.qsf`'s participant-facing text in flow order (`ACP_DFG_16_180620_survey.md`, made by [scripts/qsf_to_text.py](../scripts/qsf_to_text.py)) |
| `original_data/prepare_source.py` | Makes the extracts from the raw exports (not committed); see [scripts/deidentify_spss.py](../scripts/deidentify_spss.py) |
| `original_data/source_codebook.csv` | Every column of the extract with a provisional role (game decision, expectation, …), question and answer labels; made by [scripts/source_codebook.py](../scripts/source_codebook.py) |
| `processed_data/exp6.csv`, `CODEBOOK.csv` | The processed data and what each column means |
| `preprocess_data.py`, `generate_prompts.py` | Build the processed data and the records from `original_data/`, and check them |
| `prompts.jsonl.zip` | One record per participant |

**Removed from the raw export:** IP address, location, response ID, recipient and external-reference fields,
start, end and recorded time (the duration is kept) and every free-text answer (comments, partners' initials). The
removed columns are listed by `prepare_source.py` when it runs.

**Source:** Google Drive folder "Data_AI_Tahmineh/ACP_DFG Studies", shared by Pınar Uğurlar (30 September 2026);
downloaded 26 November 2026. The survey of ACP_DFG_16 was added to the same folder on 27 November 2026 and
downloaded that day.
