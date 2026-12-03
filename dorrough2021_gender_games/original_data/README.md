# Original data: Dorrough & Glöckner (2019), ten-country gender study

From OSF project [xjh7z](https://osf.io/xjh7z/), downloaded 12 November 2026. No license is stated.

| Folder | Files | OSF component |
|---|---|---|
| `raw_reduced/` | `Data_T1.csv`, `Data_T2.csv`: Unipark raw data of part 1 and part 2 (`;`-separated, UTF-8), reduced by `../reduce_raw.py` (below) | 52euz |
| `unipark/` | `Part1_final.gpx`, `Part2_final.gpx`: the two surveys as exported from Unipark (gzipped XML; wording in all ten languages, page ids, variable names) | dq4fw |
| `analysis/` | `Data_clean.csv`: the authors' merged analysis file (converted from `Data_clean.xls`; two rows per participant, one per PD partner) | 52euz |

Not copied: the print versions (PDF, dq4fw), the Stata files (`data_clean.dta`, the do-file in xq85a, which lists
panel IDs) and the preregistration (zd8xb).

## Reduction of the raw data

`reduce_raw.py` replaced the panel ID `p_0001` (which links the two parts) by `link_id`, a number given to each
panel ID in order of first appearance, and removed: `external_lfdn`, `dupl1_code` and `subject_code` (codes the
participants built from their name and birthday), `browser`, `referer`, `device_type`, `participant_*` (device and
IP-derived location), `session_id`, `ats`, `datetime`, `date_of_last_access`, `date_of_first_mail`, and the
free-text answers `occupation`, `feedback` and `kind_of_office`. Every row and every other column is unchanged.

SHA-256 of the files as downloaded:

| File | SHA-256 |
|---|---|
| Data_T1.csv | c7d8fe0544085b367dfffd4d7232fc4c2256eb81de408ff89727df012af166c2 |
| Data_T2.csv | 793dd87a0ee14026f4b3c6910d7bb625fa4841bc150be0f49af0c25f024a896c |

`preprocess_data.py` checks the reduced files, the survey exports and the analysis file against their own SHA-256.
