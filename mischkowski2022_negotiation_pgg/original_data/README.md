# Original data

| File | What it is |
|---|---|
| `T2_lab_data.csv` | The lab part (T2) from OSF project [sx5b2](https://osf.io/sx5b2/) (`T2_total_raw.csv`, component ryq9k), one row per participant of the non-demo sessions. `row` is the row in the OSF file. De-identified by `../make_original_data.py`: the self-made personal codes, oTree participant codes and labels, page time stamps and free-text answers are dropped; session codes become S01-S09. `in_authors_sample` = 1 if the person's code is in the authors' `comcom_final_processed_data.csv`. |
| `proposals.csv` | Every negotiation proposal (OSF `chat_long.csv`): session, treatment, group, id in group (1-4 = Person A-D), time (whole seconds) and the proposed amount in cents; `line` is the row in the OSF file, in the order the server wrote them. Personal codes dropped; proposals from demo and pilot sessions left out. |
| `otree_T2/` | The German oTree project of the lab part (`ComCom_study 1_T2.otreezip`), sent by Dorothee Mischkowski by e-mail on 4 December 2026: the screens and models of the apps `Beginn` (welcome and public goods instructions; consent and code pages left out), `cc_game` (common commitment), `ic_game` (individual commitment) and `Ende` (seriousness check). Unchanged. |
