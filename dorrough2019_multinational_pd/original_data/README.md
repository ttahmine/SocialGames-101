# Original data: the multinational prisoner's dilemma (Dorrough & Glöckner)

All files come from the OSF project [ruj39](https://osf.io/ruj39/) (no licence; shared pending the data owner's
permission), which holds the data and materials of Dorrough & Glöckner (2019).

| File | Source | Notes |
|---|---|---|
| `subsample2_clean.csv` | `Data/subsample2_clean.xls` | Converted to CSV, otherwise unchanged. Sample 1 (Mexico, Japan, Germany, Israel, India, USA), the sample of Dorrough & Glöckner (2016, OSF phgbs), here with the decision with a randomly chosen person (code 13), which the phgbs files leave out. Only the USA (givefrom 6) is used. |
| `subsample1_clean.csv` | `Data/subsample1_clean.xls` | Converted to CSV, otherwise unchanged. Sample 2 (Venezuela, Russia, Chile, Austria, Australia, England). Only Austria (10) and Australia (11) are used. |
| `questionnaires/*.pdf` | `Materials/` | Unipark print versions: Study 1 (USA), Study 2 (Australia), Study 2 German version (Austria). |
| `questionnaires/usa.txt`, `australia.txt`, `austria.txt` | The PDFs above | Their text layer, extracted with pypdf; the source of all wording in the text. One extraction artifact is corrected in `generate_prompts.py` ("The am ount"). |
| `analysis/Gender_revision.do` | `Analysis/` | The authors' script: country codes, sex coding. |

The surveys of the other countries (Mexico, Japan, Germany, Israel, India; Venezuela, Russia, Chile, England) are
not shared, so those participants are not included. Not shared either: the raw exports with the order of the six
country decisions, the comprehension answers and the later ratings.
