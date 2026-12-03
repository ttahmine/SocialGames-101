# Uğurlar, Posten & Zürn: trust games with close and distant partners, and memory for one's decisions (2016–2020)

Online studies (MTurk, US residents) by Pınar Uğurlar with Ann-Christin Posten and Michael Zürn (University of
Cologne), from the project behind Uğurlar, Posten & Zürn (2021), *Social Psychology* 52(2), 125–130,
"Interpersonal closeness impairs decision memory", and related unpublished studies. **Which study belongs to which
publication is to be confirmed.** The cleaned files of that article's Studies 1–4 (OSF
[mn9gh](https://osf.io/mn9gh/), "Trust Recall" in the Drive folder) are not added here.

> **ORDER ASSUMED.** Each participant answered 8 of 15 trust-game rounds, drawn and ordered by Qualtrics block
> randomizers, and the exports have no display-order columns. Which rounds a participant answered is known; the text
> puts them in the order the survey lists the blocks. In `self_recall` the order of the close and distant parts is
> not recorded either, and the text assumes the close part came first (`dw_1` records it in `order`). The rounds
> are one-shot decisions without feedback, so the assumed order changes the position of a decision in the text,
> not what the participant knew when making it. Every record states this in `metadata.decision_order`.

**Question:** do people trust close and distant others differently, and do they remember their own trust
decisions less well when the other person is close?

## Studies

In the trust games the participant is Participant A and decides how much of an endowment to send to Participant B
(a close or a distant person from an imagined list of the 100 people closest to them).
Each round uses a different good (gift cards, books, dollars, candy bars, apples, …): 8 of 15 rounds are drawn at
random per participant. Several studies then ask participants to recall how much they sent in each round.

| Study (`original_data/`) | Survey | Data collected | Rows | Design (from the survey export) | Preregistration |
|---|---|---|---|---|---|
| `trust_project_2_2` | PU_TrustProject2_2_27.09.17 | September 2017 | 505 | Close or distant partner (between subjects); 8 of 15 trust games; recall of the amounts sent | AsPredicted #5720 |
| `trust_project_2_3` | TrustProject2_3_21.02.2018 | February 2018 | 348 | Close partner; 8 of 15 trust games; recall; self-construal scale | AsPredicted #8590 |
| `self_recall` | Self&Recall_25092018 | September 2018 | 350 | Close and distant partner (within subjects, order counterbalanced); 8 of 15 trust games with each, each followed by recall; SVO Slider Measure; verbal fluency tasks | AsPredicted #14331 |
| `trust_to6` | PA_TRUST_TO6_26092018 | September 2018 | 258 | A distant other; me/other allocation task (SI or AL rule); then 8 of 15 trust games with a close partner and recall; identity questionnaire | AsPredicted #14377 |
| `dw_1` | PU_DW_1_090720 | July 2020 | 321 | Close and distant partner (within subjects, order counterbalanced, `order`); 8 of 15 trust games with each; no recall; self-concept clarity, SVO Slider Measure, processing-speed tasks | AsPredicted #44277 |

`Rows` counts every response in the export, including people who stopped early and 120 empty rows in `dw_1`.
Every row is kept; nobody has been excluded yet. The extracts also keep the variables the authors computed
(totals, recall scores, reaction-time summaries); they have no question label and are marked `computed` in
`original_data/source_codebook.csv`.

## What is missing

| Study | Survey participants saw | Decision order | Other |
|---|---|---|---|
| All | Available: Word exports of the Qualtrics surveys in `original_data/materials/` (uploaded by Pınar Uğurlar on 30 September and 5 October 2026). No `.qsf` project file | **Not recorded**: the 8 of 15 trust games (and the allocation-task blocks) were drawn by Qualtrics block randomizers, and the exports have no display-order (`_DO`) or randomizer columns. The text uses the survey order (ORDER ASSUMED) | — |
| `self_recall` | — | Order of the close and distant parts not recorded (assumed: close first). `dw_1` records it (`order`) | — |

## Records

`processed_data/exp1.csv` to `exp6.csv` hold the six studies with a trust game, one row per recorded answer;
participants without any trust-game decision are left out. `prompts.jsonl.zip` has one record per participant:
1,880 records with 22,737 marked responses.

| Experiment | Study | Participants | Game responses in the text |
|---|---|---|---|
| exp1 | `trust_project_2_2` | 424 (81 left out) | 8 rounds with a close or a distant partner |
| exp2 | `trust_project_2_3` | 348 | 8 rounds with a close partner |
| exp3 | `self_recall` | 350 | 8 rounds with a close and 8 with a distant partner (close first, assumed), then the six SVO items |
| exp4 | `trust_to6` | 252 (6 left out) | 8 rounds with someone from daily life (not the closest person) |
| exp5 | `dw_1` | 201 (120 empty rows left out) | 8 rounds with each partner, in the recorded order, then the six SVO items |

The text follows the survey the participant's condition showed, read from the Word export by `generate_prompts.py`.
Not the survey's own text, and listed in each record's metadata:

- `[initials]` stands for the initials the participant typed for the imagined person, which later screens repeat.
  It is not kept, because it could identify a person.
- The lead word "Options:" before the listed amounts, the response sentence "You choose <<…>>.", and the SVO items'
  options, which were pictures ("1. Options (you - the other): 85-85 | …").

The recall answers are in the field `recall`; ratings, scales, the allocation task (`trust_to6`) and background
answers are in `questionnaire` and `questionnaire_text`. The survey's own typos are kept (e.g. "Among 98 dollars,
[initials] :" without "I send"). The authors agreed to publication and training (`training_allowed: true`).

## Files

| Path | Contents |
|---|---|
| `original_data/<study>_source.csv` | De-identified Qualtrics export, one row per response, every row kept; answers as their SPSS value labels; `source_row` is the row in the original file. `trust_project_2_2` is an older Qualtrics export (V-columns); its `duration_in_seconds` is end minus start time |
| `original_data/<study>_question_labels.json` | Question wording and answer labels of every kept column, as stored in the export |
| `original_data/materials/` | The Word exports of the eight Qualtrics surveys, named as in Drive |
| `original_data/prepare_source.py` | Makes the extracts from the raw exports (not committed); see [scripts/deidentify_spss.py](../scripts/deidentify_spss.py) |
| `original_data/source_codebook.csv` | Every column of every extract with a provisional role (game decision, recall, allocation task, …), question and answer labels; made by [scripts/source_codebook.py](../scripts/source_codebook.py) |
| `processed_data/exp1.csv` … `exp6.csv`, `CODEBOOK.csv` | The processed data and what each column means |
| `preprocess_data.py`, `generate_prompts.py` | Build the processed data and the records from `original_data/`, and check them |
| `prompts.jsonl.zip` | One record per participant |

**Removed from the raw exports:** IP address, location, response ID, name, e-mail, recipient and external-reference
fields, start, end and recorded time (the duration is kept) and every free-text answer (comments, the initials of
the imagined close and distant persons, descriptions of the future self, verbal-fluency answers). The removed
columns of each study are listed by `prepare_source.py` when it runs.

**Source:** Google Drive folder "Data_AI_Tahmineh" (top level and the subfolders PA_Trust_TO6_26092018,
SelfRecall_25092018 and PU_ACP_TrustStudy8_20_12), shared by Pınar Uğurlar (30 September 2026); downloaded
26 November 2026.
