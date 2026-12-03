"""Shared prompt rules: turn a study's coded rows (processed_data/exp*.csv) into participant records.

Every study uses the same rules (see PROMPT_RULES.md). A study's generate_prompts.py supplies only what is
specific to it, as a `Study`:

- the participant-facing wording: instructions before the first game response, and the screens shown
  between responses (`preamble`, `before`, `after`);
- one response sentence per stage (`sentences`), built with `mark()`;
- names for labelled parts (`account_1` -> RED) and any study fields beside the text (`fields`, `metadata`).

The rules applied here, for every study:

1. One record per participant session; `text` is the session as the participant saw it.
2. Game responses (rows with a response_order) are marked with << >>, in response_order order. A participant's
   guess about the other player (an expectation or belief a study prints with `guess()`) is marked too, where it
   was given, and flagged in `event_meta` with guess: true.
3. Comprehension, questionnaire and other non-game answers stay out of `text` (fields beside it), except
   stages a study lists in `shown_stages`, which appear unmarked where they were given.
4. Practice responses are marked like any other and flagged in `event_meta`.
5. Inside an event: the screens before it, its feedback, the question as shown, the response sentence; a
   recorded response time joins that sentence ("You give <<25>> cents in 3.2 seconds.").
6. A marker holds the value only, with one plain space before `<<`.
7. A response with labelled parts gets one marker per part, in label order.
8. A blank response gets no marker.
9. Feedback is shown only when recorded; `unknown` is left out.
10. Identifiers and researcher-only labels (treatment, codes) never appear in `text`; what the participant
    knew but the screen did not say in words (e.g. their own social group) is added as a plain sentence and
    listed in metadata['constructed_text'].
11. `event_meta` (and `rt`, when the study records it) hold one entry per marker.
12. Field names come from the root CODEBOOK.csv.

Standard library only. Never trains a model.
"""
import csv
import json
import re
import zipfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Optional

MARK = re.compile(r'<<([^<>]*)>>')
BACKGROUND = ['age', 'gender', 'ethnicity', 'education', 'income', 'political_party', 'political_orientation',
              'country_of_residence', 'duration']
INTEGER_FIELDS = ('age', 'duration')


def mark(value):
    """Rule 6: the value only, between markers. The caller writes the space before it."""
    value = str(value)
    if not value or '<' in value or '>' in value:
        raise ValueError(f'Cannot mark {value!r}')
    return f'<<{value}>>'


_GUESSES = []


def guess(row, label=None):
    """Rule 2: a participant's guess about the other player (expectation, belief), printed where it was given
    and marked like a decision. `label` picks one part of a labelled response ('min=2; max=5'). The renderer
    records it in event_meta (guess: true) in the order the markers appear."""
    value = row['response'] if label is None else parts(row['response'])[label]
    _GUESSES.append((row, label, value))
    return mark(value)


def take_guesses():
    """The guesses printed since the last call: (event_meta entry, value) in print order."""
    out = [(dict(event_meta(row, [label])[0], guess=True), value) for row, label, value in _GUESSES]
    _GUESSES.clear()
    return out


def parts(value):
    """'account_1=10; account_2=0' -> {'account_1': '10', 'account_2': '0'}; a plain value -> None."""
    if '=' not in value:
        return None
    return dict(p.split('=', 1) for p in value.split('; '))


def item(row, answer=None):
    """A non-game answer with the wording and options the participant saw."""
    return {'question': row['question'], 'options': row['response_set'],
            'answer': answer if answer is not None else (row['response'] or None)}


def read_csv(path):
    with Path(path).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def source_row(participant_id):
    """One-based source row, encoded in the pseudonym (<prefix>_<source_row>)."""
    return int(participant_id.rsplit('_', 1)[1])


def sessions(path):
    """{participant_id: rows in file order}, ordered by source row."""
    by_pid = {}
    for row in read_csv(path):
        by_pid.setdefault(row['participant_id'], []).append(row)
    return {pid: by_pid[pid] for pid in sorted(by_pid, key=source_row)}


def game_responses(rows):
    """Rule 2: rows with a response_order, which must run 0..n-1 in file order."""
    game = [r for r in rows if r.get('response_order', '') != '']
    if [r['response_order'] for r in game] != [str(i) for i in range(len(game))]:
        raise ValueError('response_order numbers the game responses 0..n-1 and is blank otherwise')
    return game


def questionnaire_text(items, heading='After the game, the participant answered:'):
    """Non-game answers after the game as readable text (a field, never part of `text`).
    items: (question, options, answer) in order. Items of one question ("Question - Item") are grouped.
    heading=None: no heading line, for studies not run in English (the heading would be our English wording)."""
    if not items:
        return None
    blocks = []
    for question, options, answer in items:
        stem, label = question.rsplit(' - ', 1) if ' - ' in question else (question, None)
        answer = answer or 'no answer'
        line = f'- {label}: {answer}' if label else f'- {answer}'
        if blocks and blocks[-1][0] == (stem, options) and label:
            blocks[-1][1].append(line)
        else:
            blocks.append(((stem, options), [line]))
    body = '\n\n'.join(f'{stem}\n({options})\n' + '\n'.join(lines) for (stem, options), lines in blocks)
    return body if heading is None else heading + '\n\n' + body


@dataclass
class Study:
    """What one study supplies; everything else is shared."""
    experiment: str
    # stage -> function(row) returning the response sentence, built with mark(); called for blank responses too.
    sentences: dict
    # Instructions before the first game response: function(rows) -> paragraphs.
    preamble: Callable
    # Screens between responses: function(event, previous_event_or_None, rows) -> paragraphs.
    before: Callable = lambda event, previous, rows: []
    after: Callable = lambda event, rows: []
    # How the question and the response sentence are joined, per stage (default: one space).
    question_sep: dict = field(default_factory=dict)
    # The question as printed in the text: function(row) -> str (default: row['question'] verbatim). Rule 5:
    # every question is printed in full each time it is asked, never shortened or replaced by a note.
    question: Optional[Callable] = None
    # Rule 5: function(value) -> the answer as printed, for a study whose answer labels are worded in the first
    # person on screen and are put in the second person in the text ('Ich würde A wählen' -> 'Sie würden A
    # wählen'). The marker then holds the printed form; the field keeps the original.
    answer_text: Optional[Callable] = None
    # Rule 5 (structure): section headings as printed. A list of (regex, replacement) pairs; a line of the text
    # that fully matches a regex becomes the replacement (re.Match.expand, so \\1 works), or is left out when the
    # replacement is None. Headings use one short form: "Part N" for each game or task, "Round N" for each repeat
    # of a game, "Stage N" for a step inside a round. A heading that repeats the heading printed just before it
    # (the same screen title on every page) is printed once.
    headings: list = field(default_factory=list)
    # Rule 10: function(rows) -> list of (sentence, why) the participant knew but the screen did not say.
    constructed: Callable = lambda rows: []
    # Rule 9: names for feedback labels (item_k -> 'group total'); feedback line lead.
    feedback_names: dict = field(default_factory=dict)
    feedback_lead: str = 'You see:'
    # Optional: function(row) -> the feedback screen as the participant saw it (verbatim wording), used instead
    # of the generic 'lead name: value' line when a study has the original screen text.
    feedback_text: Optional[Callable] = None
    # Extra study fields and metadata: function(rows) -> dict.
    fields: Callable = lambda rows: {}
    metadata: Callable = lambda rows: {}
    # Study-specific validation: function(rows) -> None (raises).
    validate: Callable = lambda rows: None
    # Words that must never appear in the text besides the participant_id (e.g. condition codes).
    private_values: Callable = lambda rows: []
    # Rule 3 exception: non-game stages whose answers the study shows in the text, unmarked, where they were
    # given (e.g. an expectation stated before each decision, or the preference answers that assign the
    # participant's group). They are still kept in fields.
    shown_stages: tuple = ()
    # Rule 5: optional function(ms) -> the response-time phrase joined to the response sentence
    # (default rt_phrase: 'in 3.2 seconds').
    rt_text: Optional[Callable] = None


def feedback_line(row, study):
    """Rule 9: the recorded feedback before this response, with the study's names for its labels."""
    value = row.get('feedback', '')
    if not value or value == 'unknown':
        return None
    if study.feedback_text is not None:
        return study.feedback_text(row)
    labelled = parts(value)
    if labelled is None:
        return f'{study.feedback_lead} {value}'
    return study.feedback_lead + ' ' + '; '.join(f'{study.feedback_names.get(k, k)}: {v}'
                                                  for k, v in labelled.items()) + '.'


def render_event(row, study):
    """Rule 5: feedback, question as shown, response sentence. Returns (paragraphs, markers)."""
    sentence = study.sentences[row['stage']](row)
    found = MARK.findall(sentence)
    expected = [] if row['response'] == '' else list((parts(row['response']) or {'': row['response']}).values())
    if study.answer_text is not None:
        expected = [study.answer_text(v) for v in expected]
    if found != expected:   # rules 6-8: every part marked once, in order; nothing marked when blank
        raise ValueError(f'Markers {found} do not match the response {row["response"]!r}')
    out = []
    feedback = feedback_line(row, study)
    if feedback:
        out.append(feedback)
    sentence = with_rt(sentence, row, study)
    question = study.question(row) if study.question else row['question']
    sep = study.question_sep.get(row['stage'], ' ')
    if sep == '\n\n':
        out += [question, sentence]
    else:
        out.append(f"{question}{sep}{sentence}" if question else sentence)
    return out, found


def rt_phrase(ms):
    """'in 3.2 seconds' (one decimal; '.0' dropped, '1 second' singular)."""
    seconds = f'{ms / 1000:.1f}'.removesuffix('.0')
    return f"in {seconds} second{'' if seconds == '1' else 's'}"


def with_rt(sentence, row, study=None):
    """Rule 5: the recorded response time (rt, milliseconds) joins the response sentence, outside the marker:
    'You give <<25>> cents.' -> 'You give <<25>> cents in 3.2 seconds.' A blank rt changes nothing. A study can
    word the phrase itself (its language, or whole seconds) with Study.rt_text(ms) -> phrase."""
    value = row.get('rt', '')
    if value == '':
        return sentence
    phrase = study.rt_text(int(value)) if study is not None and study.rt_text else rt_phrase(int(value))
    if sentence.endswith('.'):
        return f'{sentence[:-1]} {phrase}.'
    return f'{sentence} {phrase}'


SINGULAR = {'pennies': 'penny', 'points': 'point', 'cents': 'cent', 'tokens': 'token', 'dollars': 'dollar',
            'Talers': 'Taler', 'blocks': 'block', 'deduction points': 'deduction point'}


# Typos in the survey wording, corrected wherever they occur (rule 5: grammar and punctuation are correct).
TEXT_FIXES = [('an hypothetical', 'a hypothetical'), ('be payed', 'be paid'),
              ('the other participants investment decisions', "the other participants' investment decisions"),
              ('the the ', 'the '), ('partcipants', 'participants'), ('can at most sent back', 'can at most send back'),
              ('after you respond all', 'after you respond to all'),
              ('Acquiantance', 'Acquaintance'), ('Please remember, that', 'Please remember that'), ('Please fill out, if you are', 'Please fill out if you are')]


def tidy(text):
    """Rule 5: punctuation tidied everywhere in the text: no space before , . ; ? ! (outside markers), no doubled
    full stop or comma, no zero-width spaces, no trailing dotted entry line (' ....') left from the survey."""
    text = text.replace('\u200b', '')
    for old, new in TEXT_FIXES:
        text = text.replace(old, new)
    text = re.sub(r'(?<=\S)[ \t]+([,.;?!])(?=\s|$)', r'\1', text)
    text = re.sub(r'(?<!\.)\.\.(?!\.)', '.', text)
    text = re.sub(r',,', ',', text)
    text = re.sub(r'(?<=:)[ \t]*\.{3,}(?=\s|$)', '', text)
    text = re.sub(r'[ \t]+(?=\n|$)', '', text)
    # English counts of one: "1 pennies" -> "1 penny", "<<1>> points" -> "<<1>> point" (the marker is unchanged).
    for plural, singular in SINGULAR.items():
        text = re.sub(rf'(?<![\d.,$])\b1 {plural}\b', f'1 {singular}', text)
        text = re.sub(rf'<<1>> {plural}\b', f'<<1>> {singular}', text)
    return text


def is_last_response(row, rows):
    """True for the last game response of the session (nothing follows it, so no 'next' screen is printed)."""
    return game_responses(rows)[-1] is row


def shown_answer(row, options_text):
    """A non-game answer printed in the text, unmarked: question, options, choice (rule 3 exception)."""
    if not row['response']:
        return f"{row['question']} {options_text(row['response_set'].split(' | '))} No answer is recorded."
    return f"{row['question']} {options_text(row['response_set'].split(' | '))} You chose {row['response']}."


def event_meta(row, labels):
    """Rule 11: one entry per marker."""
    base = {k: row[k] for k in ('response_order', 'game', 'round', 'stage') if row.get(k, '') != ''}
    for k in ('response_order', 'game', 'round'):
        if k in base and base[k].isdigit():
            base[k] = int(base[k])
    base['practice'] = row['stage'].startswith('practice')
    return [dict(base, **({'part': label} if label else {})) for label in labels]


def with_rounds(before, label, stages, key=None, anchor=None):
    """Rule 5 (structure): `before` with a round heading (label.format(k)) in front of the k-th round, for a study
    whose instructions call these decisions rounds. A round is one game response of `stages`, or, with `key`, the
    run of responses that share key(row) (one partner). The heading goes before the last screen that starts
    with `anchor` (a regex), if any, else before all screens since the last response; anchor='end' puts it
    just before the question."""
    def wrapped(event, previous, rows):
        out = list(before(event, previous, rows))
        if event['stage'] not in stages:
            return out
        seq = sorted((r for r in game_responses(rows) if r['stage'] in stages), key=lambda r: int(r['response_order']))
        blocks, starts = [], []
        for r in seq:
            k = key(r) if key else id(r)
            if not blocks or blocks[-1] != k:
                blocks.append(k)
                starts.append(r['response_order'])
        if event['response_order'] in starts:
            at = len(out) if anchor == 'end' else max((i for i, p in enumerate(out) if anchor and re.match(anchor, p)),
                                                     default=0)
            out.insert(at, label.format(starts.index(event['response_order']) + 1))
        return out
    wrapped.round_heading = label
    return wrapped


def _part_starts(rows, part_of):
    seq = sorted(game_responses(rows), key=lambda r: int(r['response_order']))
    starts, last = [], object()
    for r in seq:
        if part_of(r) != last:
            starts.append(r['response_order'])
            last = part_of(r)
    return starts


def with_parts(before, label, part_of=lambda r: r['stage'], first_in_preamble=False, anchor=None):
    """Rule 5 (structure): `before` with a part heading (label.format(k)) in front of the k-th game or task of a
    session that has more than one (a new part starts where part_of(row) changes). With first_in_preamble, Part 1
    is printed by parts_preamble() instead, because its instructions are in the preamble. With `anchor` (a regex),
    the heading goes before the last screen that starts with it."""
    def wrapped(event, previous, rows):
        out = list(before(event, previous, rows))
        starts = _part_starts(rows, part_of)
        if len(starts) > 1 and event['response_order'] in starts:
            k = starts.index(event['response_order']) + 1
            if not (k == 1 and first_in_preamble):
                at = max((i for i, p in enumerate(out) if anchor and re.match(anchor, p)), default=0)
                out.insert(at, label.format(k))
        return out
    wrapped.round_heading = label
    return wrapped


def parts_preamble(preamble, label, part_of=lambda r: r['stage']):
    """The preamble with "Part 1" (label.format(1)) in front, when the session has more than one part."""
    def wrapped(rows):
        out = list(preamble(rows))
        return [label.format(1)] + out if len(_part_starts(rows, part_of)) > 1 else out
    return wrapped


def apply_headings(paragraphs, headings):
    """Rule 5: short section headings (see Study.headings)."""
    if not headings:
        return paragraphs
    compiled = [(re.compile(pattern), repl) for pattern, repl in headings]
    out, last = [], None
    for paragraph in paragraphs:
        lines = []
        for line in paragraph.split('\n'):
            for pattern, repl in compiled:
                m = pattern.fullmatch(line)
                if m:
                    if repl is None:
                        line = None
                    else:
                        line = m.expand(repl)
                        if line == last:
                            line = None
                        else:
                            last = line
                    break
            if line is not None:
                lines.append(line)
        if lines:
            out.append('\n'.join(lines))
    return out


def render(rows, study):
    """One participant's rows (file order) -> (text, per-marker meta, constructed sentences)."""
    game = game_responses(rows)
    _GUESSES.clear()
    study.validate(rows)
    meta, rts, values, previous = [], [], [], None

    def add_guesses():
        for entry, value in take_guesses():
            meta.append(entry)
            rts.append(None)
            values.append(value)

    paragraphs = list(study.preamble(rows))
    constructed = study.constructed(rows)
    paragraphs += [sentence for sentence, _ in constructed]
    add_guesses()
    for row in game:
        paragraphs += study.before(row, previous, rows)
        add_guesses()
        event, found = render_event(row, study)
        add_guesses()   # a guess on the feedback screen or in the question comes before the decision
        paragraphs += event
        labels = list(parts(row['response']) or {None: 0}) if found else []
        meta += event_meta(row, labels)
        values += found
        rts += [int(row['rt']) if row.get('rt') else None] * len(found)
        paragraphs += study.after(row, rows)
        add_guesses()
        previous = row
    # A final row with feedback only (stage=result) closes the session.
    for row in rows:
        if row.get('stage') == 'result' and not row.get('response_order'):
            line = feedback_line(row, study)
            if line:
                paragraphs.append(line)
    add_guesses()
    text = tidy('\n\n'.join(apply_headings(paragraphs, study.headings)))
    if MARK.findall(text) != values:
        raise ValueError('The markers in the text do not match the decisions and guesses, in order')
    check_text(text, rows, game, meta, study)
    return text, meta, (rts if any('rt' in r for r in rows) else None), constructed


def check_text(text, rows, game, meta, study):
    """The shared checks every record must pass."""
    if text.count('<<') != len(meta) or text.count('>>') != len(meta):
        raise ValueError('Every game response part and guess, and nothing else, is marked')
    if re.search(r'(?<! )<<', text):
        raise ValueError('Every << needs one plain space before it (Centaur trains only " <<")')
    pid = rows[0]['participant_id']
    for private in [pid, *study.private_values(rows)]:
        if private and private in text:
            raise ValueError(f'{private!r} must stay out of the text')
    for row in rows:
        if (row not in game and row['stage'] not in study.shown_stages and row['question']
                and len(row['question']) > 40 and row['question'] in text):
            raise ValueError(f"Non-game item {row['question_id']} must stay out of the text")


def background(row):
    out = {}
    for name in BACKGROUND:
        if name in row:
            value = row[name]
            out[name] = (int(value) if name in INTEGER_FIELDS else value) if value != '' else None
    return out


def build_record(rows, study):
    text, meta, rts, constructed = render(rows, study)
    person = rows[0]
    record = {'text': text, 'experiment': study.experiment, 'participant_id': person['participant_id'],
              **background(person)}
    if rts is not None:
        record['rt'] = rts
    record['event_meta'] = meta
    record.update(study.fields(rows))
    metadata = {}
    if person.get('participant_type'):
        metadata['participant_type'] = person['participant_type']
    if person.get('treatment'):
        metadata['treatment'] = person['treatment']
    metadata.update(study.metadata(rows))
    metadata['constructed_text'] = [{'sentence': s, 'why': why} for s, why in constructed]
    if getattr(study.before, 'round_heading', None):   # Rule 5: rounds numbered by us
        metadata['headings_added'] = study.before.round_heading
    if study.headings:   # Rule 5: section headings printed in their short form
        metadata['headings'] = [{'screen': pattern, 'printed_as': repl} for pattern, repl in study.headings]
    metadata['marked_responses'] = len(meta)
    guesses = sum(1 for m in meta if m.get('guess'))
    if guesses:
        metadata['marked_guesses'] = guesses
    metadata.setdefault('publication_allowed', True)
    metadata.setdefault('training_allowed', True)
    record['metadata'] = metadata
    return record


def build(path, study_for):
    """All records of one processed CSV. study_for(rows) -> Study (it may depend on the participant)."""
    return [build_record(rows, study_for(rows)) for rows in sessions(path).values()]


def write_zip(folder, records):
    payload = ''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in records).encode('utf-8')
    with zipfile.ZipFile(Path(folder) / 'prompts.jsonl.zip', 'w', compression=zipfile.ZIP_DEFLATED) as archive:
        info = zipfile.ZipInfo('prompts.jsonl', date_time=(1980, 1, 1, 0, 0, 0))
        info.compress_type = zipfile.ZIP_DEFLATED
        info.create_system = 3
        info.external_attr = 0o600 << 16
        archive.writestr(info, payload)
    return records
