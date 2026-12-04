"""Check that every study follows the shared codebook; run locally before every pull request.

Read-only. For every study folder with processed_data/exp*.csv it checks that
- every processed column is a shared name from the root CODEBOOK.csv (no study-private helper columns),
- no column is empty throughout (unused optional fields are left out, not added blank),
- the study CODEBOOK.csv uses the headers Field, Meaning in this study, Source and lists exactly the processed columns,
- the root codebook lists each name once.
- column order, category association conventions, and the reviewed game/stage mappings are consistent.
For studies with a Python generate_prompts.py it builds the records and checks that `<< >>` marks pair up,
that every record has text, experiment, participant_id and metadata, and that the documented phase mapping
(TEXT_STAGES / S3_TEXT_STAGES or in_prompt_text()) routes every row: game responses have a response_order
(0, 1, 2, ... within a participant) and every other row leaves it blank. Studies already reviewed must reproduce their
pinned records exactly; a deliberate change to them updates PINNED in the same pull request.
"""
import csv
import re
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
# Any field may hold several values as 'label=value; label=value' (see README.md, "How to contribute"); a value containing '='
# must follow that format. Free-text fields are exempt, and so is the response of a row that is not a game response
# (blank response_order), such as a questionnaire answer or a chat message.
FREE_TEXT_FIELDS = ('question', 'response_set', 'question_id')
# Every label is numbered from 1: partner_N, type_N, account_N, factor_N or item_N. A label with two parts
# numbers both, e.g. partner_1_type_2. The study codebook says what each number means.
KINDS = 'partner|type|account|factor|item'
LABEL = re.compile(rf'(?:({KINDS})_([1-9][0-9]*)_)?({KINDS})_([1-9][0-9]*)')
OPTIONAL_GAME_FIELDS = set('session_id role game round partner_id partner_type group_id feedback rt'.split())
# Expected records of each reviewed study: (records, marked responses, SHA-256 of the records).
# A pull request that deliberately changes a study's records updates its entry here.
PINNED = {
    'posten2025_public_goods': (2849, 31397, 'c4af17663ccb2c313d4312eef2d1018e75696d215fe996e2b1d4d9e8c240742c'),
    'dorrough2023_multcat_pd': (448, 3584, 'b7f6ca3fdeca276edc3f845106fa9321b818e79e003ddd2725301b667bd4a197'),
    'ugurlar2023_multcat_pd': (1093, 4364, '067b50a38db0d222cc94f281fa04b2e67ff5c8ae4b32f0deaa776f2990a08cb8'),
}


def read(path):
    with Path(path).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def load(folder):
    spec = importlib.util.spec_from_file_location(folder.name, folder / 'generate_prompts.py')
    module = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(folder))
    try:
        spec.loader.exec_module(module)
    finally:
        sys.path.remove(str(folder))
    return module


def router(module, path):
    """The study's documented phase mapping, or None if the generator does not expose one."""
    if hasattr(module, 'in_prompt_text'):
        return module.in_prompt_text
    phases = getattr(module, 'TEXT_STAGES', None)
    if path.stem == 'exp2' and hasattr(module, 'S3_TEXT_STAGES'):
        phases = module.S3_TEXT_STAGES
    if path.stem == 'exp3' and hasattr(module, 'S1_TEXT_STAGES'):
        phases = module.S1_TEXT_STAGES
    if path.stem == 'exp4' and hasattr(module, 'S2A_TEXT_STAGES'):
        phases = module.S2A_TEXT_STAGES
    if path.stem == 'exp5' and hasattr(module, 'S4_TEXT_STAGES'):
        phases = module.S4_TEXT_STAGES
    if path.stem == 'exp6' and hasattr(module, 'S2BP_TEXT_STAGES'):
        phases = module.S2BP_TEXT_STAGES
    return (lambda row: row['stage'] in phases) if phases else None


def labelled(value):
    """Parse 'label=value; label=value' into {label: value}, or None for a single plain value.
    Raises ValueError naming the malformed pair."""
    if '=' not in value:
        return None
    pairs = {}
    for part in value.split('; '):
        label, sep, item = part.partition('=')
        if not sep or not LABEL.fullmatch(label) or not item or '=' in item or ';' in item or label in pairs:
            raise ValueError(part)
        pairs[label] = item
    numbers = {}
    for label in pairs:
        outer, n, kind, m = LABEL.fullmatch(label).groups()
        numbers.setdefault((outer and f'{outer}_{n}', kind), []).append(int(m))
    for (owner, kind), found in numbers.items():
        # A partner keeps one number for the whole session, so partner numbers may skip (partner_4 in a
        # later round); every other kind runs 1, 2, 3, ... within the cell.
        if kind == 'partner':
            continue
        if sorted(found) != list(range(1, len(found) + 1)):
            raise ValueError(f'{kind} numbers must run 1, 2, 3, ... in {value}')
    return pairs


def check_labelled_values(path, line, row):
    """Labelled pairs are well formed; partner_type refers only to players named in partner_id."""
    parsed = {}
    for field, value in row.items():
        if field == 'response' and not row.get('response_order'):
            continue
        if field not in FREE_TEXT_FIELDS and value:
            try:
                parsed[field] = labelled(value)
            except ValueError as bad:
                raise AssertionError(f"{path}:{line}: {field} has a malformed pair '{bad}'; use numbered labels "
                                     "'type_1=value; type_2=value' (see README.md, "How to contribute")") from None
    for field, pattern in (('participant_type', r'type_[0-9]+'), ('partner_type', r'(partner_[0-9]+_)?type_[0-9]+'),
                           ('treatment', r'factor_[0-9]+'),
                           # Anything about another player in feedback says which piece it is: partner_k_item_m.
                           ('feedback', r'(partner_[0-9]+_)?item_[0-9]+')):
        wrong = [label for label in parsed.get(field) or () if not re.fullmatch(pattern, label)]
        if wrong:
            raise AssertionError(f'{path}:{line}: {field} labels must read {pattern}, not {wrong}')
    players = parsed.get('partner_id')
    if players is None:
        return
    extra = {re.match(r'partner_[0-9]+', label)[0] for label in parsed.get('partner_type') or ()
             if label.startswith('partner_')} - set(players)
    if extra:
        raise AssertionError(f'{path}:{line}: partner_type names players not in partner_id: {sorted(extra)}')


def check_csv(path, shared, module):
    rows = read(path)
    if not rows:
        raise AssertionError(f'{path}: no rows')
    fields = list(rows[0])
    if fields != [f for f in shared if f in fields]:
        raise AssertionError(f'{path}: columns must follow the shared codebook order')
    if 'response_order' not in fields:
        raise AssertionError(f'{path}: missing response_order')
    routed = router(module, path) if module else None
    next_order = {}
    for line, row in enumerate(rows, 2):
        # response_order numbers a participant's game responses 0, 1, 2, ... and is blank for other answers.
        if not row['response_order']:
            if routed and routed(row):
                raise AssertionError(f'{path}:{line}: a game response needs a response_order')
            continue
        if routed and not routed(row):
            raise AssertionError(f'{path}:{line}: response_order must be blank for non-game responses')
        participant = row['participant_id']
        expected = next_order.get(participant, 0)
        if row['response_order'] != str(expected):
            raise AssertionError(f'{path}:{line}: response_order must run 0..n-1 over the game responses')
        next_order[participant] = expected + 1
    if not next_order:
        raise AssertionError(f'{path}: no game responses have a response_order')
    private = [k for k in fields if k not in shared]
    if private:
        raise AssertionError(f'{path}: columns outside the shared codebook: {private}; '
                             'use a shared name or define a recurring concept centrally first')
    empty = [k for k in fields if not any(r[k] for r in rows)]
    if empty:
        raise AssertionError(f'{path}: columns empty in every row: {empty}; leave unused fields out')
    for i, row in enumerate(rows, 2):
        check_labelled_values(path, i, row)
    check_design(path, rows)
    game = sum(bool(routed(r)) for r in rows) if routed else None
    return {'rows': len(rows), 'sessions': len({r['participant_id'] for r in rows}), 'prompt_rows': game,
            'columns': fields, 'optional_fields_used': [k for k in fields if k in OPTIONAL_GAME_FIELDS]}


def check_design(path, rows):
    """Validate the implemented designs, without treating storage order as measured chronology."""
    study = path.parent.parent.name
    if study not in PINNED:
        return  # New studies need their own reviewed source mapping.
    if 'round' in rows[0]:
        raise AssertionError(f'{path}: these studies contain separate matches, not repeated rounds within a match')
    if 'partner_id' in rows[0] or 'group_id' in rows[0]:
        raise AssertionError(f'{path}: the included sources do not identify realized partners or groups')
    by_participant = {}
    for row in rows:
        by_participant.setdefault(row['participant_id'], []).append(row)
        stage, game = row['stage'], row['game']
        if study == 'posten2025_public_goods':
            if stage in ('contribution', 'estimates'):
                assert game in ('1', '2') or (path.name == 'exp5.csv' and game == '3'), (path, stage, game)
            elif stage == 'punishment':
                assert (path.name in ('exp2.csv', 'exp4.csv') and game == '1') or \
                    (path.name in ('exp5.csv', 'exp6.csv') and game in ('1', '2')), (path, stage, game)
            elif stage == 'message_choice':
                assert path.name == 'exp6.csv' and game == '2', (path, stage, game)
            else:
                assert stage in ('comprehension', 'feelings', 'manipulation_check', 'authority') and game == '', (path, stage, game)
        else:
            if stage == 'decision':
                limit = 8 if study == 'dorrough2023_multcat_pd' else 4
                assert game in [str(i) for i in range(1, limit + 1)] or (study == 'ugurlar2023_multcat_pd' and path.name == 'exp2.csv' and game == 'unknown'), (path, stage, game)
            else:
                assert stage in ('comprehension', 'comprehension_retry', 'preferences', 'closeness', 'expectations', 'norm', 'group_closeness') and game == '', (path, stage, game)
    for participant, session in by_participant.items():
        if 'participant_type' in session[0]:
            assert len({r['participant_type'] for r in session}) == 1, (path, participant, 'inconsistent participant type')
        decisions = [r for r in session if r['stage'] in ('decision', 'contribution')]
        positions = [r['game'] for r in decisions]
        if 'unknown' in positions:
            assert positions == ['unknown'], (path, participant, 'cannot order multiple unknown matches')
        else:
            assert len(set(positions)) == len(positions), (path, participant, 'duplicate match')
            assert list(map(int, positions)) == sorted(map(int, positions)), (path, participant, 'match order')


STUDY_CODEBOOK_HEADER = ['Field', 'Meaning in this study', 'Source']


def check_study_codebook(folder):
    """The study CODEBOOK.csv has the standard headers and describes exactly the processed columns."""
    path = folder / 'CODEBOOK.csv'
    if not path.exists():
        raise AssertionError(f'{folder.name}: missing CODEBOOK.csv')
    with path.open(encoding='utf-8', newline='') as stream:
        header = next(csv.reader(stream))
    if header != STUDY_CODEBOOK_HEADER:
        raise AssertionError(f'{path}: headers must be {STUDY_CODEBOOK_HEADER}')
    described = [r['Field'] for r in read(path)]
    used = set()
    for csv_path in (folder / 'processed_data').glob('exp*.csv'):
        used |= set(read(csv_path)[0])
    if len(described) != len(set(described)) or set(described) != used:
        raise AssertionError(f'{path}: must list each processed column once; '
                             f'missing {sorted(used - set(described))}, extra {sorted(set(described) - used)}')
    shared_order = [r['Field'] for r in read(ROOT / 'CODEBOOK.csv')]
    assert described == [f for f in shared_order if f in used], f'{path}: codebook order differs from shared schema'
    duration = next((r for r in read(path) if r['Field'] == 'duration'), None)
    if duration and folder.name in PINNED:
        assert 'seconds' in duration['Meaning in this study'], f'{path}: document the source duration unit'


def check_records(study, module):
    records = module.build_records()
    if hasattr(module, 'S3_build_records'):
        records = records + module.S3_build_records()
    if hasattr(module, 'S1_build_records'):
        records = records + module.S1_build_records()
    if hasattr(module, 'S2A_build_records'):
        records = records + module.S2A_build_records()
    for name in ('S4_build_records', 'S2BP_build_records'):
        if hasattr(module, name):
            records = records + getattr(module, name)()
    for rec in records:
        missing = {'text', 'experiment', 'participant_id', 'metadata'} - set(rec)
        if missing:
            raise AssertionError(f'{study}: record without {sorted(missing)}')
        if rec['text'].count('<<') != rec['text'].count('>>'):
            raise AssertionError(f"{study}: unbalanced << >> in {rec['participant_id']}")
    spans = sum(r['text'].count('<<') for r in records)
    digest = hashlib.sha256(json.dumps(records, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
    if study in PINNED and (len(records), spans, digest) != PINNED[study]:
        raise AssertionError(f'{study}: generated records differ from the reviewed records '
                             f'({len(records)} records, {spans} spans, sha256 {digest})')
    return {'records': len(records), 'marked_responses': spans, 'record_sha256': digest,
            'matches_pinned': study in PINNED}


def audit():
    codebook = [r['Field'] for r in read(ROOT / 'CODEBOOK.csv')]
    if len(codebook) != len(set(codebook)) or not OPTIONAL_GAME_FIELDS <= set(codebook):
        raise AssertionError('Root CODEBOOK.csv has duplicate or missing names')
    shared = codebook
    report = {'status': 'passed', 'shared_names': len(codebook), 'studies': {}}
    folders = sorted(p.parent.parent for p in ROOT.glob('*/processed_data/exp*.csv'))
    for folder in dict.fromkeys(folders):
        has_generator = (folder / 'generate_prompts.py').exists()
        module = load(folder) if has_generator else None
        check_study_codebook(folder)
        entry = {'experiments': {p.stem: check_csv(p, shared, module)
                                 for p in sorted((folder / 'processed_data').glob('exp*.csv'))}}
        if has_generator:
            entry.update(check_records(folder.name, module))
        else:
            entry['records'] = 'not checked: no Python generate_prompts.py'
        report['studies'][folder.name] = entry
    unseen = set(PINNED) - set(report['studies'])
    if unseen:
        raise AssertionError(f'Reviewed studies missing: {sorted(unseen)}')
    return report


if __name__ == '__main__':
    print(json.dumps(audit(), indent=2))
