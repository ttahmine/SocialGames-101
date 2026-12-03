# Original data and materials

All files come from the OSF project [The Development of Ingroup Favoritism in Repeated Social Dilemmas](https://osf.io/cygyk/)
(Angela R. Dorrough), downloaded 12 November 2026, except the English instructions, which come from the article's
supplementary material. File names are changed where noted; contents are unchanged (SHA-256 in `preprocess_data.py`).

| File | Source | Contents |
|---|---|---|
| `data_all_clean.csv` | OSF component Data ([kn8d8](https://osf.io/kn8d8/)) | One row per participant and round (168 × 20). Built by the authors from the raw BoXS export with `ingroup_favoritism.do`; the raw export is not shared. |
| `closeness_all.csv` | Data ([kn8d8](https://osf.io/kn8d8/)) | Closeness ratings at three times, one row per participant (Latin-1). |
| `instructions_part1_de.docx` | Materials ([b7jz3](https://osf.io/b7jz3/)), `Kontinuierliches PD_neu.docx` | German instructions for part 1, as handed out, with the written comprehension questions. |
| `closeness_questionnaire_bonn_de.docx` | Materials ([b7jz3](https://osf.io/b7jz3/)), `closeness Fragebogen_Bonn.docx` | Paper closeness questionnaire, Bonn version (the Erfurt version is not shared). |
| `ErfurtExperiment.boxs` | Materials ([b7jz3](https://osf.io/b7jz3/)) | BoXS program, one version (ingroup first). Source of the on-screen wording. |
| `ingroup_favoritism.do` | Analyses ([b6a7s](https://osf.io/b6a7s/)), `Ingroup Favoritism.do` | Stata code: how the clean data were built and analysed. |
| `instructions_part1_en_frontiers_supplement.docx` | [Article](https://doi.org/10.3389/fpsyg.2015.00476), Data Sheet 1 | Authors' English translation of the part 1 instructions (reference only; the records use the German original). |

The data contain no names or other personal identifiers: participants are identified by a lab code (`vpn`).
