# Uğurlar: listing similarities or differences before a trust game or a take game (2026)

Two unpublished online studies by Pınar Uğurlar (Özyeğin University), run on Prolific on 20 November 2026 (USA,
English). Preregistrations: AsPredicted #326101 ("PU_SimilarityTrust_20.11.2026") and #326106
("PU_TakeSimilarity_20.11.2026"), both registered on 20 November 2026 and not public yet. Ethics approval: Özyeğin
University Human Research Ethics Committee, 2026/9/4. **Citation to be confirmed.**

**Question:** when people think about how they are similar to another person, do they think of personal
characteristics (interests, values, traits), and when they think about how they differ, of group memberships (gender,
age, ethnicity)? And does this relate to how much they trust, or take from, that person?

| File | Study | Game | Participants | Game decisions |
|---|---|---|---|---|
| `processed_data/exp1.csv` | Similarity Trust | Trust game, as Player A (the sender) | 199 (98 similarity, 101 dissimilarity) | 199 |
| `processed_data/exp2.csv` | Take Similarity | Take game | 200 (95 similarity, 105 dissimilarity) | 200 |

## Design (from the survey)

Both studies have the same flow: consent; the game instructions; a listing page, assigned at random (between
subjects): "Please list five ways in which you and Player B might be similar" (**similarity**) or "... might differ"
(**dissimilarity**), five text lines; the one decision; how similar and how dissimilar the participant feels to Player
B (1 to 7, the two questions in random order); age, gender, nationality, country of residence, an attention check, a
self-report of attention, comments; debriefing.

- **Trust game (exp1):** Player A receives 10 and sends 0 to 10 to Player B; the amount is tripled and Player B
  decides how much to return. Participants play Player A: "How many dollars do you send to Player B?" ($0 to $10).
- **Take game (exp2):** Player A and Player B each receive $10, and each decides at the same time how much of the
  other's $10 to take (0 to 10); what is not taken is doubled for the other player (Goerg, Rand & Walkowitz, 2020).
  Participants play Player A: "How many dollars do you take from Player B?" ($0 to $10).
- **Incentives:** hypothetical. The consent page and the instructions say so (Player B is not a real participant,
  nothing depends on the decision); the payment is a flat £1. Participants of the trust study were screened out of
  the take study on Prolific (no Prolific ID is in both files).

## Sources and what is missing

| Item | Status |
|---|---|
| Survey participants saw | Available: the Qualtrics Word exports of both surveys in `original_data/materials/`, sent by Pınar Uğurlar on 8 December 2026. Their wording matches the question labels in the data (checked for every question used). No `.qsf` was sent |
| Decision order | Not an issue: one decision, and nothing before it is randomized except the condition. The two ratings after the decision were shown in random order, which the export does not record; they are fields, not in the text |
| Treatment | Recorded (`condition`), and it matches which listing page has answers and a page timer for everyone |

**Not in the survey or data:** the take study's preregistration lists two slider questions before the listing task
(how much other participants would take from the participant and from another person). The survey file and the
data have no such questions.

## Records

`prompts.jsonl.zip` has one record per participant (both experiments in one archive; `experiment` says which). The
text uses the survey's wording: the first paragraph of the consent page's general information (what the session
holds, and that the task is hypothetical); the instructions page; the listing page with the participant's five
answers, unmarked ("1. motivated"); the decision page without its $0-$10 options; and the marked decision with its
response time: "You send <<4>> dollars to Player B in 15.6 seconds." / "You take <<0>> dollars from Player B in 7.3
seconds."

- **Left out of the text** (listed in `metadata.omissions`): the rest of the consent page, the navigation line
  "Please carefully inspect the instructions on the next page about a resource allocation task.", the questions
  after the decision (in the fields `ratings` and `questionnaire`; age, gender and country of residence are
  background fields) and the debriefing.
- **Worded by us** (`metadata.worded_by_us`): the response sentence and "(left blank)" for an empty listing line.
- **Corrected in the trust game's instructions** (`metadata.corrected_in_text`), in the example only: "If Player A
  send $4" → "sends", "Person B" → "Player B" (twice), "PlayerB" → "Player B", "Player A end up" → "ends up". The
  instructions speak of "monetary units" and the decision page of dollars; this is what participants saw and is
  kept.

**Nobody is excluded for attention.** The preregistered exclusions (the participant asks for their data not to be
used, or gives no codable listing answer) can be applied with the fields: one person in the take study asked not to
use their data (`attention_self`), and a few gave answers that are not codable (e.g. "5"). Source row 1 of the take
study is left out: a test run, not started from Prolific (its Prolific ID was the empty link placeholder), with no
listing, demographics or attention answers.

## Files

| Path | Contents |
|---|---|
| `original_data/similarity_trust_source.csv`, `take_similarity_source.csv` | De-identified Qualtrics exports, one row per response, every row kept; answers as their SPSS value labels; `source_row` is the row in the original file |
| `original_data/*_question_labels.json` | Question wording and answer labels of every kept column, as stored in the export |
| `original_data/materials/` | The Word exports of the two Qualtrics surveys |
| `original_data/prepare_source.py` | Makes the extracts from the raw exports (not committed); see [scripts/deidentify_spss.py](../scripts/deidentify_spss.py) |
| `processed_data/exp1.csv`, `exp2.csv`, `CODEBOOK.csv` | The processed data and what each column means |
| `preprocess_data.py`, `generate_prompts.py` | Build the processed data and the records from `original_data/`, and check them |
| `prompts.jsonl.zip` | One record per participant |

**Removed from the raw exports:** Prolific participant, study and session IDs, response ID, start, end and recorded
time (the duration is kept), the free-text comments and the text of "Other" nationalities. The listing answers are
free text but are kept: they are the manipulation and appear in the records. They were checked for names, e-mail
addresses, links and other identifying details; none were found.

**Source:** e-mail from Pınar Uğurlar to Tahmineh Godazgar, 8 December 2026 ("New Data"): the two `.sav` exports
(23 November 2026), the two Word exports and the two preregistrations (not committed: not public yet).

## Run

```sh
python ugurlar2026_similarity_games/preprocess_data.py
```

Standard library only (`original_data/prepare_source.py` also needs pyreadstat and the raw files).
