# Original data: Fiedler, Hellmann, Dorrough & Glöckner (2018)

From OSF project [76bzq](https://osf.io/76bzq/), downloaded 12 November 2026. No license is stated.

| Folder | Files | OSF component |
|---|---|---|
| `raw_reduced/` | `rawdata_<country>.csv`: Unipark raw data, one file per country (`;`-separated, UTF-8), with identifying columns removed (below) | mkx9q, "Raw data files for individual countries (csv)" |
| `unipark/` | `IF_<country>.gpx`: the survey of each country as exported from Unipark (gzipped XML; wording, page ids, variable names) | x53ne, "Instructions (unipark versions)" |
| `stata/` | the authors' pre-processing, merging and analysis do-files | mkx9q, xq7pz |
| `analysis/` | `IngroupFavoritism_LatinAmerica.csv` (the authors' long-format analysis file) and its codebook | xq7pz |

Not copied: the print versions of the surveys (PDF, x53ne; same wording as the .gpx files), the Stata .dta file
(same content as the analysis .csv) and the Hofstede values (xq7pz).

## Columns removed from the raw data

The raw files were reduced once, keeping every row and every other column unchanged:
`external_lfdn`, `p_0001` (panel parameter), `browser`, `referer`, `participant_browser`,
`participant_browser_version`, `participant_os`, `participant_device`, `participant_brand`, `participant_model`,
`participant_isbot`, `participant_continent`, `participant_country`, `participant_region`, `participant_city`,
`participant_latitude`, `participant_longitude`, `session_id`, `ats`, `datetime`, `date_of_last_access`,
`date_of_first_mail`.

SHA-256 of the files as downloaded:

| File | SHA-256 |
|---|---|
| rawdata_Chile.csv | 5ce58cc2ec6de76ec68192057b815ba757960e43191a7d4d24a952ae0aab1f8c |
| rawdata_Colombia.csv | 9e4fb0a5e75ef95024e65b7ffc8e0f65b45c323b6d4257f63194f51394c607d8 |
| rawdata_Peru.csv | 640ec8fccbc96b896782b30e744e185f65b5956b4c19cde16eda72ae1116860e |
| rawdata_USA.csv | fd2df4d01b4d78adac950ba1cf18a344afbe35100cb03d8ad5b92b71b815e78a |
| rawdata_Venezuela.csv | 2050a238b01a99c0cac4e5bb7c95f943c89ae16f27327852fcd558bb955172e8 |

`preprocess_data.py` checks the reduced files against their own SHA-256.
