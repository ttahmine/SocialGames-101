# Columbus, Thielmann, Zettler & Böhm: parochial reciprocity

Columbus, S., Thielmann, I., Zettler, I., & Böhm, R. Parochial reciprocity (preprint). Data, materials and
preregistration: OSF project [f74be](https://osf.io/f74be/), Study 1 (component vpufn), 2021.

**Question:** do people harm an out-group because they prefer to, or because they expect the out-group to harm them?

| File | Participants | Game decisions |
|---|---|---|
| `processed_data/exp1.csv` | 983 Democrats | 13,762 (12 SVO choices and 2 allocations each) |

## Design

- Online on Prolific with US Democrats, in English, over two days.
- **Part 1:** personality and morality questionnaires, then the SVO Slider Measure (six items, nine allocations
  each, 10 points = US$0.01) once with a Democrat and once with a Republican.
- **Part 2 (next day):** an intergroup game (IPD-MD). Groups of three Democrats faced groups of three Republicans;
  each person split 100 tokens among a green pool (self only), an orange pool (self and own group) and a purple pool
  (self and own group, and each member of the other group loses 0.5 tokens per token). After comprehension questions,
  people stated beliefs about both groups' average allocations (paid for accuracy) and then allocated twice: once for
  the case that the other group's purple pool counts, once for the case that it does not (a 50% draw). 1 in 10 was
  paid; a token was worth $0.05.

## Records

The text is English, from the authors' Qualtrics files (HTML removed, pictures left out): the SVO instructions and
items ("For you/For other: 85/85, 85/76, ... You choose <<85/68>>."), the end of part 1, "The next day:", the part-2
pages, the two beliefs (marked as guesses: "Your answer: Green pool: <<62>>, Orange pool: <<5>>, Purple pool: <<33>>."), the
reminder, and the two allocations ("Green pool: <<50>>, Orange pool: <<10>>, Purple pool: <<40>>.").

## Limitations

- **Order of events:** Qualtrics randomized the order of the two SVO blocks, the six items in each, the two belief
  questions and the two allocations. The OSF data do not include it, so Simon Columbus sent the clean data with
  Qualtrics' display-order columns (4 December 2026). The text follows each person's recorded order
  (`original_data/display_order.csv`, made by `make_display_order.py`).
- The SVO allocations were shown in a grid; the line "For you/For other: ..." and the response sentences are ours.
- Comprehension questions (up to three tries) are not in the text.
- A few people restarted part 2 (same Prolific id); the first complete attempt in the file is kept. Republicans recruited as
  the out-group and participants with another affiliation are not included.
- The researcher's e-mail address on the part-2 welcome page is replaced by "[e-mail address]".
- **Permission:** the data owners agreed to sharing, publication and model training. Every record has
  `publication_allowed: true` and `training_allowed: true`.

## Run

```sh
python columbus2021_parochial_reciprocity/preprocess_data.py
```

Standard library only.
