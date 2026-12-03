# Fiedler et al. (2018): SVO and dictator games with partners from five countries

Fiedler, S., Hellmann, D. M., Dorrough, A. R., & Glöckner, A. (2018). Cross-national in-group favoritism in
prosocial behavior: Evidence from Latin and North America. *Judgment and Decision Making, 13*(1), 42–60.
https://doi.org/10.1017/S1930297500008810

Data and materials: OSF project [76bzq](https://osf.io/76bzq/) (components mkx9q, x53ne, xq7pz; no license stated).

**Question:** do people give more to partners from their own country than to partners from other countries, and
does this depend on cultural values?

| File | Participants | SVO choices | Dictator transfers |
|---|---|---|---|
| `processed_data/exp1.csv` | 915 (Chile 201, Colombia 207, Peru 202, USA 99, Venezuela 206) | 5,490 | 3,660 |

## Design

- **Setting:** online survey (Unipark), September 2015, Toluna panels in Chile, Colombia, Peru, Venezuela and the
  USA; English in the USA, Spanish elsewhere. Only nationals who had lived most of their life in the country took
  part. Fixed payment plus a bonus from one randomly chosen task.
- **Task 1, SVO Slider Measure:** six items, each a choice among nine allocations of points between oneself and one
  randomly paired other participant.
- **Task 2, dictator game:** four games as Player A with 100 points, each with a participant from a named country;
  the first is always with someone from the own country, the other three come in random order. Three
  comprehension questions, with up to three attempts each, come first.
- **Closeness ratings** (overlapping circles) toward people from each country, and a short symbol-memory distractor
  task, come either before the dictator game or after it.
- **Treatments (random):** dictator game first or closeness first; in the Latin American versions, partners only
  from Latin America or possibly also from the USA.
- **Afterwards:** contact with each other country (family, travel, work, residence).

## Records

The text is in the participant's language, from their own survey version: the two nationality questions with the
participant's answers (they establish the participant's own country, unmarked), the SVO instructions
and the six items (options listed as you/other points), the dictator-game instructions and the four decisions.
Each SVO choice and each transfer is marked `<< >>`; each transfer sentence ends with the time the participant took
(whole seconds, as recorded): "Usted transfiere <<100>> puntos en 26 segundos." The welcome page is left out, and so is the sentence on the dictator-game instructions page that
announces the comprehension questions on the next page ("On the following page you will be presented with three
comprehension questions ..."), since those questions are fields, not text.
Comprehension attempts (`comprehension`), closeness ratings (`closeness`) and contact answers (`contact`) are
fields beside the text.

## Order and response times

Unipark's `page_history` gives the order of the pages each participant saw; the per-page time stamps
(`rts<page>`, seconds since the start) give the time on each page. The partner order and the transfers derived
this way agree with the authors' analysis file for all 915 participants, and the response times agree with the
authors' `rt_DG` for every Latin American participant (the authors did not compute them for the USA).
A page logged twice in a row (a reload) counts once. One participant went back to two earlier decision pages and
one participant revisited a comprehension page: the order uses the first visit, the answer is the one recorded, and
the time of a revisited page is left blank.

## Limitations

- The circle pictures of the closeness scale are not shared, so the direction of the 1–7 scale is not known.
  Four participants have three or five closeness ratings instead of four, as recorded.
- The SVO items were sliders shown as pictures; the text lists the nine options in words.
- The survey export names the Venezuelan income brackets "in CLP"; the brackets are kept without a currency.
- The raw files hold every survey start; the sample is the authors' (those who answered the last question,
  `live_None`), which gives the 915 of the article.
- **Permission:** the data owners agreed to sharing, publication and model training. Every record has
  `publication_allowed: true` and `training_allowed: true`.

## Run

```sh
python fiedler2018_dictator_svo/preprocess_data.py
```

Standard library only.
