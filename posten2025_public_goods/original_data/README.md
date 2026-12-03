# Original data

| File | Contents |
|---|---|
| `study2b_source.csv` | Study 2b responses from the Qualtrics survey, all 450 rows |
| `study2b_question_labels.json` | Question wording for each Study 2b column |
| `study3_source.csv` | Study 3 responses from the Qualtrics survey, all 697 rows |
| `study3_question_labels.json` | Question wording for each Study 3 column |
| `study3_condition_osf.csv` | Recorded round-2 condition for each Study 3 row (`cond`: 1 trust, −1 distrust, 0 control; randomizer columns `FL_43_DO_*`), with the round-1 and round-2 contributions used to check that the rows line up. Taken from `Data/Study 3/Study 3_de-identified.sav` on [OSF](https://osf.io/duvrc/), which has the same 697 rows in the same order |
| `study1_de-identified.sav` | Study 1 data as shared by the authors on [OSF](https://osf.io/duvrc/) (`Data/Study 1/Study 1_de-identified.sav`), 670 rows, unchanged |
| `study1_source.csv` | The same data as CSV, answers written as their SPSS value labels; `source_row` is the row in the `.sav`, from 1 |
| `study1_question_labels.json` | Question wording stored in the `.sav` for each column |
| `study2a_de-identified.sav` | Study 2a data as shared by the authors on [OSF](https://osf.io/duvrc/) (`Data/Study 2a/Study 2a_de-identified.sav`), 678 rows, unchanged |
| `study2a_source.csv` | The same data as CSV, converted like Study 1 |
| `study2a_question_labels.json` | Question wording stored in the `.sav` for each column |
| `study4_de-identified.sav`, `study4_source.csv`, `study4_question_labels.json` | Study 4 (`Data/Study 4/Study 4_de-identified.sav` on [OSF](https://osf.io/duvrc/)), 687 rows, and its conversion |
| `study2b_punisher_de-identified.sav`, `study2b_punisher_source.csv`, `study2b_punisher_question_labels.json` | The Study 2b third parties (`Data/Study 2b/Punisher data/Study2b_punisher_de-identified.sav`), 24 rows, and its conversion |
| `convert_spss.py` | Writes the CSV and labels files of Studies 1, 2a and 4 and the Study 2b punishers from their `.sav` files (needs `pyreadstat`) |
| `Materials.pdf` | Instructions and survey for all studies, from [OSF](https://osf.io/duvrc/) |

Participant identifiers (Prolific IDs, response IDs) and exact timestamps were
removed; responses are otherwise unchanged. Row numbers count from the top of the
original file (two header rows, so the first participant is row 3). The Study 3
export does not record which round-2 message a participant saw; it comes from
the OSF file in `study3_condition_osf.csv` (see the study README).

The article is not included (publisher terms). See the
[License](../../README.md#license) section for the basis for sharing.
