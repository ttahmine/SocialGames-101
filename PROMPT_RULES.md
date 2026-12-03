# Prompt rules

These rules turn a study's coded rows (`processed_data/exp*.csv`) into the plain-language records in
`prompts.jsonl.zip`. They are the same for every study. A study adds only its own wording:

- the instructions and screens as participants saw them,
- one response sentence per stage (e.g. "You invest … pennies in RED and … pennies in BLUE."),
- names for numbered labels (`account_1` is RED).

[scripts/render_prompts.py](scripts/render_prompts.py) applies the rules and checks every record against them.
A record is one JSONL line. An event is one game response inside its `text`.

## What goes where

1. **One record per participant session.** `text` is the session as the participant saw it, in the second
   person.
2. **Game responses and guesses are trained.** Each row with a `response_order` is one event, marked with
   `<< >>`, in `response_order` order. A participant's guess about the other player (an expectation or
   belief, e.g. "Sie glauben, dass Spieler B folgenden Betrag an Sie transferiert: <<10>> Taler.") is marked
   too, where it was given, and flagged in `event_meta` with `guess: true`, so it can be left out of training
   without rebuilding the records (tahmineh, 2026-12-01). No answer range is added when the instructions
   already make it clear.
   Nothing else is marked.
3. **Non-game answers go in fields beside the text**: comprehension checks, questionnaires, preferences,
   and estimates. Each answer keeps the question and the options shown. Chat messages are never marked
   either. Whether they appear in the text, unmarked and at the time they were sent, is still open: no
   included study has chat yet.
   Exceptions, shown in the text unmarked where they were given and also kept in their field (a study names
   such stages in `shown_stages`):
   - a guess about the other player (now marked, see rule 2): `dorrough2015_repeated_pd`,
     `dorrough2019_multinational_pd`, `dorrough2021_gender_games`, `dorrough2022_trust_game`,
     `columbus2019_situational_affordances`, `columbus2021_parochial_reciprocity`;
   - answers that assign the participant to a group the later screens refer to (the preference questions in
     `dorrough2023_multcat_pd` and `ugurlar2023_multcat_pd` Experiment 1), printed before the group
     assignment so the text shows where the group came from.
4. **Practice responses are events like any other.** They are flagged in `event_meta`, so they can be left
   out of training without rebuilding the records.

## How an event is written

5. **Fixed order:** the screens shown since the last response, then `feedback`, then `question` as shown,
   then the response sentence. The codebook puts feedback on the row of the response it comes before, so it
   is printed just before that response. A final `stage=result` row becomes an unmarked last line.
   **Page navigation is left out**: sentences that only tell the participant to click, turn the page or get
   ready ("Please click “continue” ...", "On the following page ...", "Get ready for the next."), when the
   screens that follow say the same or are not in the text. Each study lists them in `metadata.omissions`.
   **Every answer and every instruction to the participant is in the second person** ("You invest ...",
   "you would deduct ...", "Sie würden A wählen"), also where the survey's own answer label or option is in the
   first person ("Ich würde A wählen", "If Participant A sends $1 to me, I will send back"); the second-person
   wording is taken from the study's instructions where they have it, and each study lists the change in
   `metadata.worded_by_us`. Messages written by another person (a third party's announcement) keep their words.
   A bare entry field gets an answer sentence ("Your answer: <<10>>.", in the participant's language).
   **Grammar, commas and punctuation are correct everywhere.** `tidy()` in render_prompts.py removes spaces
   before punctuation, doubled full stops and dotted entry lines, fixes known typos of the surveys
   (`TEXT_FIXES`) and English counts of one ("1 penny", "<<1>> point"); a study corrects its own other errors
   and lists them in `metadata`.
   **The game structure is clear from the text.** Lines that only tell the participant to wait ("Now wait for
   the experimenters' instructions") are left out. When a session has a Part 2, Part 1 starts with a "Part 1"
   label. In a game of several rounds, each round starts with its number ("Round 1", "Runde 1"), so the results that
   follow leave the round number out ("Ergebnisse", not "Ergebnisse der Runde 1").
   **Section headings have one short form, in the participant's language** (tahmineh, 2026-12-02): "Part N" for
   each different game or task in a session (also where the screens had none, when a session has several), "Round N"
   for each repeat of a game (also where the instructions say "rounds" but the screens had no number), "Stage N" for
   a step inside a round. Long screen titles are shortened ("Decision task 3" -> "Part 3", "Economic Decision:
   Round 2" -> "Round 2"), a second heading for the same round is left out, and a title repeated on every page of a
   task is printed once. `Study.headings`, `with_rounds()` and `with_parts()` in render_prompts.py do this, and each
   record lists the change in `metadata.headings` / `metadata.headings_added`.
   **Response times go in the text too.** When a study records a response time (`rt`, in milliseconds) for a
   response, the response sentence says how long the participant took, in seconds with one decimal (".0"
   dropped) and outside the marker: "You give <<25>> cents in 3.2 seconds.", "You transfer <<10>> points in
   8 seconds." A blank `rt` adds nothing. The value is also kept in the `rt` field (rule 11).
   **Every question is printed in full each time it is asked.** A repeated question is never shortened or
   replaced by a note such as "Same question as before." (decided with Dirk Wulff, 2026-12-01).
6. **A marker holds the value only.** Units and names stay outside: `<<10>> pennies`. There is always one
   plain space before `<<`, never a line break, because Centaur's training only finds ` <<`.
7. **One marker per part.** `account_1=10; account_2=0` becomes "<<10>> pennies in RED and <<0>> pennies in
   BLUE", in label order.
8. **A blank response gets no marker.** For example, a time-out default, or a strategy-method item left
   empty. The sentence says nothing was entered.
9. **Feedback appears only if it was recorded.** Feedback coded as `unknown` is left out. Labels are written
   with the study codebook's names.

## What the participant knew

10. **Everything the participant knew when deciding is in the text. Labels only the researchers had are not.**
    Evidence that the participant knew something comes from one of three places:
    - the materials show it on screen;
    - the participant gave it earlier in the session;
    - it is a fact about themselves that the design relies on, which no screen states in words.

    In the third case the text adds one plain sentence, for example "You are white and liberal." The
    sentence is listed in `metadata.constructed_text` with its reason. Identifiers, condition codes and
    session-wide partner numbers never appear in the text. A treatment appears only as the instructions or
    message the participant read. When the treatment itself was inferred, metadata says which text depends
    on it.

## Fields beside the text

11. **`event_meta` has one entry per marker:** `response_order`, `game`, `round`, `stage`, `practice`, and
    `part` for multi-part responses. When a study records response times, `rt` has one value per marker too.
12. **Other fields use the shared codebook names.** These are `experiment`, `participant_id`, background
    fields, `comprehension` and questionnaire fields. `metadata` holds the treatment and how it is known,
    the session status, omissions, `constructed_text`, and `training_allowed`.
