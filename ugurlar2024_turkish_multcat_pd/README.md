# Uğurlar: prisoner's dilemma with two crossed minimal-group categories, Turkish replication (2024)

Unpublished online study by Pınar Uğurlar (Özyeğin University), March–April 2024: a Turkish-language replication of
Experiment 1 of Uğurlar, Dorrough, Isler & Yilmaz (2023) (minimal groups by colour and shape; see
[ugurlar2023_multcat_pd](../ugurlar2023_multcat_pd/)). Preregistration: AsPredicted #166411 ("CSEB_3_280920 -
Turkish"). **Citation to be confirmed.**

> **ORDER ASSUMED.** The four decisions were shown in random order, and the export does not record it. The records
> use the order of the survey flow (Mavi Üçgenler, Yeşil Üçgenler, Yeşil Kareler, Mavi Kareler). Each record says so
> in `metadata.decision_order`. The survey ran on Pınar Uğurlar's current Qualtrics account, so a re-export with the
> viewing order (see below) can replace this guess.

**Question:** does sharing one or two group categories with a partner increase cooperation in a Turkish-speaking
sample?

## Design (from the survey)

The games are hypothetical: participants imagine receiving 1,000 TL in each of four rounds and decide how much to
give the other person; what is given is doubled. They are told that one of the four rounds will be drawn at random
to work out the final allocation, but the instructions say the task is hypothetical, so nothing is paid.

In order: consent; the instructions; a comprehension question about the payoffs (`Q62`; after a wrong answer the
instructions are shown again and `Q65` asks again; the correct option is 4); a preferred shape (`own_shape`: a =
square, b = triangle) and colour (`own_color`: 1 = Yeşil/green, 2 = Mavi/blue), which assign the participant to one
of four groups (Yeşil Kareler, Mavi Kareler, Yeşil Üçgenler, Mavi Üçgenler); four give-some decisions, one with a
member of each group, on a slider from 0 to 1,000 TL (`Contribution_BT`, `_GT`, `_GS`, `_BS`), in random order;
closeness to each group as overlapping circles (`Closeness_*`), also in random order; a self-concept clarity scale
(`SCC_*`); age and gender.

| Study (`original_data/`) | Survey | Rows | Rows with at least one decision |
|---|---|---|---|
| `cseb3_turkish` | CSEB_3_280920 - Turkish | 213 | 204 |

Every row is kept; nobody has been excluded yet.

## Sources and what is missing

| Item | Status |
|---|---|
| Survey participants saw | Available: the `.qsf` file and Word export of "CSEB_3_280920 - Turkish" in `original_data/materials/`, shared by Pınar Uğurlar on 27 November 2026. Its wording matches the question labels in the data word for word (checked for every labelled column) |
| Decision order | **Not recorded; assumed** (survey-flow order). The four decision blocks were randomized ("BlockRandomizer: 4 of 4"); the English study recorded the order of the four partners (`FL_12_DO`), but this export has no display-order columns |
| Group assignment | Confirmed by the survey: the group screen shown follows from `own_shape` and `own_color` (display logic) |

**The order can probably be recovered.** Unlike the Cologne studies, this survey ran on Pınar Uğurlar's current
Özyeğin Qualtrics account: the `.qsf` is the survey itself (ID `SV_883d75ieyyQQI74`, created 9 May 2023, activated
6 March 2024), and the responses date from March 2024. Re-exporting its responses with "Export viewing order data for
randomized surveys" ticked would add the order columns (`FL_…_DO`), as in the English study. The page timers in the
data (one per decision page) record seconds since each page opened, not clock times, so they cannot order the pages.

## Records

`processed_data/exp1.csv` has one row per recorded answer of the 204 participants with at least one decision (202
with all four, one with three, one with one); the 9 rows without any decision are left out. `prompts.jsonl.zip` has
one record per participant. The text is in Turkish and uses the survey's wording: the overview and instructions
(without the "ÖNEMLİ ..." navigation note), the two preference questions with the participant's answers (unmarked),
the group screen and the explanation of the four groups, then each decision page's question and the marked amount.
Pictures are left out (the two shapes of the preference question are named "kare" and "üçgen"). Worded by us, and
listed in `metadata.worded_by_us`: the shape names, the lead words "Seçenekler:" and "Seçiminiz:", and the response
sentence "Partnerinize <<…>> lira gönderiyorsunuz (… saniye)." The response time is the decision page's timer. The
comprehension check, closeness ratings and self-concept clarity answers are fields beside the text.

## Files

| Path | Contents |
|---|---|
| `original_data/cseb3_turkish_source.csv` | De-identified Qualtrics export, one row per response, every row kept; answers as their SPSS value labels; `source_row` is the row in the original file |
| `original_data/cseb3_turkish_question_labels.json` | Question wording (Turkish) and answer labels of every kept column, as stored in the export |
| `original_data/materials/` | The Qualtrics project file (`.qsf`) and Word export of the Turkish survey, and its participant-facing text in flow order (`*_survey.md`, made by [scripts/qsf_to_text.py](../scripts/qsf_to_text.py)). The group symbols are images, in the Word export |
| `original_data/prepare_source.py` | Makes the extract from the raw export (not committed); see [scripts/deidentify_spss.py](../scripts/deidentify_spss.py) |
| `original_data/source_codebook.csv` | Every source column with a provisional role, question and answer labels; made by [scripts/source_codebook.py](../scripts/source_codebook.py) |
| `processed_data/exp1.csv`, `CODEBOOK.csv` | The processed data and what each column means |
| `preprocess_data.py`, `generate_prompts.py` | Build the processed data and the records from `original_data/`, and check them |
| `prompts.jsonl.zip` | One record per participant |

**Removed from the raw export:** IP address, location, response ID, recipient and external-reference fields,
start, end and recorded time (the duration is kept), the feedback comment (`OF`) and the numeric `id` column (a code
per participant whose meaning is not documented). The free-text gender field `gender_3_TEXT` is kept because nobody
filled it in.

**Source:** Google Drive folder "Data_AI_Tahmineh/Bernie/Replication in Turkish - Minimal GP- Two social
categories", shared by Pınar Uğurlar (30 September 2026); downloaded 26 November 2026. The survey files are from
"Data_AI_Tahmineh/Multiple Categorization_PD_Article", added on 27 November 2026 and downloaded that day.
