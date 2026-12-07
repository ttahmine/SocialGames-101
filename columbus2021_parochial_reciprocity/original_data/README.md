# Original data

All files except `display_order.csv` are from OSF project [f74be](https://osf.io/f74be/) (Study 1). No license is stated. Unchanged except as noted.

| File | What it is |
|---|---|
| `Data Clean.csv` | The authors' cleaned data: one row per part-2 attempt, joined to part 1. Prolific ids are recoded numbers. Removed here: time stamps, Qualtrics response ids and the empty recipient, IP and location columns. |
| `Codebook.csv` | The authors' description of the variables. |
| `Survey 1.qsf`, `Survey 2.qsf` | The Qualtrics files of part 1 and part 2 (all screen texts). |
| `Parochial Reciprocity SUPPLEMENT.pdf` | The authors' supplement. |
| `display_order.csv` | The order each person saw the SVO blocks, the SVO items, the two beliefs and the two allocations (Qualtrics display-order columns FL_9_DO, SVO_DEM_DO, SVO_REP_DO, BELIEFS_DO, IPD-MD_DO), one line per row of `Data Clean.csv`. Taken from the clean data with these columns that Simon Columbus sent by e-mail on 4 December 2026, by `../make_display_order.py`; nothing else from that file is kept. |
