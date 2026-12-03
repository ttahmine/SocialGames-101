# Original data and materials

All files come from the OSF project [Race for Power](https://osf.io/3qp7t/) (Angela R. Dorrough), one folder per
experiment, downloaded 12 November 2026. Contents are unchanged except where noted; SHA-256 sums are in
`SHA256SUMS.json` and are checked by `preprocess_data.py`.

| File | Contents |
|---|---|
| `exp*/race_for_power_study*_clean.xls` | The authors' clean data, one row per participant and round (Experiment 1: part 1 only, 1,000 rows; Experiment 2: 1,280; Experiment 3: 1,920). Used for age and gender and as a check on every round. Also holds the authors' status, dominance, acquisitiveness and competitiveness scales (not used). |
| `exp1/raw/Session*.csv` | BoXS program logs of Experiment 1, one file per session and program part (tab-separated, decimal comma). `Race`/`Raise` files are the unequal parts, `Kontrolle` files the equal parts; files ending in 1 after a name are restarts. Only `Session1Raise1`, `Session3Race1`, `Session5Raise1`, `Session7Raise1` and `Session9Race1` are used (part 1 of the sessions that began with unequal power). |
| `exp1/study1.do` | The authors' Stata code for Experiment 1: which files make up the clean data, and the lab-code fix applied here. |
| `exp2/raw/Race4Power_Datensatz_game.csv` | **Reduced** from the OSF file `Race4Power_Datensatz.csv` (all Experiment 2 sessions merged with the online questionnaire) by `../reduce_raw.py`: only the session, condition, group, role, lab code and per-round game columns are kept. The questionnaire (personality scales, lotteries, digit ratios, job) is dropped. |
| `exp2/raw/R4P*_Session*.csv`, `r4p_session5.csv` | Per-session program logs for some Experiment 2 sessions. Used only to read which equal condition showed positions (`zeigeReihenfolge`). |
| `exp3/raw/S*_R4P*.csv` | BoXS program logs of Experiment 3, one file per session and program version (R4P3–R4P6 = the four treatments). |
| `exp*/materials/*.doc`, `*.docx` | The German paper instructions per treatment, the debriefing and (Experiment 1) the authors' documentation of the clean file. |
| `exp*/materials/converted/*.docx` | LibreOffice conversions of the `.doc` files, so they can be read with the standard library. The text is unchanged; Symbol-font multiplication signs are read as ×. |

Not copied from OSF: the online questionnaires and the digit-ratio files.

The data contain no names or other personal identifiers: participants are identified by a lab code (`VPN`) and a
seat name (`username`), neither of which is used in the processed files.
