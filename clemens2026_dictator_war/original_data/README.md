# Original data: Clemens et al. (2026), Studies 1 and 3

All files except `display_order_study1.csv` and `display_order_study3.csv` come from the OSF project [c4xhy](https://osf.io/c4xhy/) (no licence; shared pending the data owner's
permission).

| File | Source | Notes |
|---|---|---|
| `Prosociality_Study_1.csv`, `Codebook_Study_1_OSF.pdf` | OSF data component | Study 1, unchanged. One row per participant × partner group (335 × 6). |
| `print/Print Study 1_GER_anonymized_OSF.pdf`, `print/Print Study 1_SR_anonymized_OSF.pdf` | OSF print component | Study 1 German survey (Qualtrics export) and Serbian live run, screenshots (no text layer). |
| `Prosociality_Study_3.csv`, `Codebook_Study_3_OSF.pdf` | OSF data component | Study 3, unchanged. One row per participant × partner group (421 × 4). |
| `print/Print_Study_3_ENG_anonymized_OSF.pdf` | OSF print component | Study 3 English survey, one condition only (Brown nation, Greens attacking, justified), from an earlier version: its Brown nation page has the text the final survey shows to the Purple nation. Reference only. |
| `alien_Study3.qsf` | Sent by Jasper Siol through Constanze Degenring on 9 December 2026 | The Qualtrics file of Study 3 (last modified 2025-10-24 02:42, before the first response). Source of all Study 3 wording. |
| `print/alien_study3_print.pdf` | Sent with it | Print of the same survey from the Qualtrics editor, with the piped fields unfilled. Reference only. |
| `display_order_study1.csv` | Raw Qualtrics export of Study 1, sent by Jasper Siol through Constanze Degenring on 8 December 2026 | One line per OSF participant: the order of the instructions and six games (`DictatorGame_DO`), of the games and identity blocks (`FL_13_DO`), and the survey language. Made by `../make_display_order.py`, which finds each OSF participant in the export by their answers (all 335 match one row). Nothing else from the export is kept. |
| `display_order_study3.csv` | Raw Qualtrics export of Study 3, sent the same way | One line per OSF participant: the order of the four games (`FL_90_DO`), the two check answers and the order of their options, and the condition (own nation, attacking and attacked nation, own position). Made the same way (all 421 match one row). |

The Study 1 wording in `generate_prompts.py` was transcribed from the Study 1 screenshots (OCR, then each
paragraph checked by eye against the page images). The prints show one page per screen; the example sliders are
images.

Study 2 is left out: its eight games were shown in random order, and the raw Qualtrics export with that order is
lost (the authors told us in December 2026). Its data, codebook and prints are on OSF.
