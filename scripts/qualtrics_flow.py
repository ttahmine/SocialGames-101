"""Walk a Qualtrics survey (.qsf) in flow order for one participant, to rebuild what that participant saw.

Given the participant's embedded data (e.g. the condition) and recorded answers, `screens()` lists every question
the participant was shown, in order: branches and display logic are evaluated, and the blocks of a block
randomizer are listed in the order the survey file holds them (callers that use this order must say it is assumed,
because the order each participant saw is not in the file). Question wording comes back as paragraphs with HTML and
images removed. Piped answers (${q://QIDn/...}) are replaced by a caller-chosen stand-in, because the answers they
pipe (e.g. initials typed by the participant) are not kept.

Standard library only.
"""
from functools import lru_cache
import html
import json
from pathlib import Path
import re

PIPED = re.compile(r'\$\{q://(QID\d+)/[A-Za-z]+\}')
EMBEDDED = re.compile(r'\$\{e://Field/([^}]+)\}')


def to_paragraphs(markup, piped='[initials]', embedded=None):
    """Qualtrics HTML -> paragraphs: images and tags removed, line breaks inside a paragraph joined."""
    markup = PIPED.sub(piped, markup or '')
    if embedded is not None:
        markup = EMBEDDED.sub(lambda m: str(embedded[m.group(1).replace('%20', ' ')]), markup)
    markup = re.sub(r'(?i)<img[^>]*>', '', markup)
    markup = re.sub(r'(?i)<br\s*/?>\s*(\n\s*)?<br\s*/?>', '\n\n', markup)
    markup = re.sub(r'(?i)</div>|</p>', '\n\n', markup)
    markup = re.sub(r'(?i)<br\s*/?>', '\n', markup)
    text = html.unescape(re.sub(r'<[^>]+>', '', markup)).replace('\xa0', ' ')
    return [' '.join(p.split()) for p in re.split(r'\n\s*\n', text) if p.strip()]


def one_line(markup, piped='[initials]'):
    return ' '.join(to_paragraphs(markup, piped))


@lru_cache(maxsize=None)
def load(path):
    data = json.loads(Path(path).read_text(encoding='utf-8-sig'))
    elements = data['SurveyElements']
    questions = {e['PrimaryAttribute']: e['Payload'] for e in elements if e['Element'] == 'SQ'}
    blocks = next(e for e in elements if e['Element'] == 'BL')['Payload']
    blocks = blocks if isinstance(blocks, list) else list(blocks.values())
    blocks = {b['ID']: b for b in blocks if isinstance(b, dict) and 'ID' in b}
    flow = next(e for e in elements if e['Element'] == 'FL')['Payload']
    return questions, blocks, flow


def _condition(cond, embedded, answers, questions):
    kind = cond.get('LogicType')
    if kind == 'EmbeddedField':
        value = str(embedded.get(cond['LeftOperand'], ''))
        op, right = cond['Operator'], str(cond.get('RightOperand', ''))
        if op == 'EqualTo':
            return value == right
        if op == 'NotEqualTo':
            return value != right
        raise ValueError(f'Unsupported operator {op}')
    if kind == 'Question':
        qid = cond['QuestionID']
        tag = questions[qid].get('DataExportTag') or qid
        choice = cond['ChoiceLocator'].rstrip('/').split('/')[-1]
        op = cond['Operator']
        if op in ('Selected', 'NotSelected'):
            chosen = str(answers.get(tag, '')) == choice
            return chosen if op == 'Selected' else not chosen
        if op in ('Displayed', 'NotDisplayed'):
            shown = tag in answers.get('_shown', ())
            return shown if op == 'Displayed' else not shown
        raise ValueError(f'Unsupported operator {op}')
    raise ValueError(f'Unsupported logic {kind}')


def evaluate(logic, embedded, answers, questions):
    """Qualtrics BooleanExpression: groups ('0', '1', ...) of conditions joined by their Conjuction."""
    result = None
    for key in sorted((k for k in logic if k.isdigit()), key=int):
        group = logic[key]
        value = None
        for ckey in sorted((k for k in group if k.isdigit()), key=int):
            cond = group[ckey]
            this = _condition(cond, embedded, answers, questions)
            conj = cond.get('Conjuction')
            value = this if value is None else (value and this if conj == 'And' else value or this)
        group_type = group.get('Type', 'If')
        result = value if result is None else (result or value if group_type == 'Or' else result and value)
    return bool(result)


def screens(path, embedded, answers=None):
    """[{'qid', 'tag', 'type', 'selector', 'question', 'block'} | {'type': 'PageBreak'}] in the order shown."""
    questions, blocks, flow = load(path)
    answers = dict(answers or {})
    answers.setdefault('_shown', set())
    out = []

    def show_block(block_id):
        block = blocks[block_id]
        for element in block.get('BlockElements', []):
            if element['Type'] == 'Page Break':
                out.append({'type': 'PageBreak'})
                continue
            if element['Type'] != 'Question':
                continue
            qid = element['QuestionID']
            q = questions[qid]
            logic = q.get('DisplayLogic')
            if logic and not evaluate(logic, embedded, answers, questions):
                continue
            tag = q.get('DataExportTag') or qid
            answers['_shown'].add(tag)
            out.append({'qid': qid, 'tag': tag, 'type': q['QuestionType'], 'selector': q.get('Selector'),
                        'question': q, 'block': block.get('Description', '')})

    def walk(nodes):
        for node in nodes:
            kind = node['Type']
            if kind in ('Standard', 'Block'):
                show_block(node['ID'])
            elif kind == 'Branch':
                if evaluate(node['BranchLogic'], embedded, answers, questions):
                    walk(node.get('Flow', []))
            elif kind in ('BlockRandomizer', 'Randomizer'):
                children = node.get('Flow', [])
                if all(c['Type'] == 'EmbeddedData' for c in children):
                    continue   # assigns the condition, which the caller passes in `embedded`
                walk(children)   # ASSUMED order: as listed in the file
            elif kind == 'Group':
                walk(node.get('Flow', []))
            elif kind in ('EmbeddedData', 'EndSurvey', 'WebService', 'Authenticator'):
                continue
            else:
                raise ValueError(f'Unsupported flow element {kind}')
    walk(flow['Flow'])
    return out


def randomized_blocks(path):
    """Descriptions of the blocks under block randomizers (other than condition assignment), per randomizer."""
    questions, blocks, flow = load(path)
    found = []

    def walk(nodes):
        for node in nodes:
            if node['Type'] in ('BlockRandomizer', 'Randomizer'):
                children = node.get('Flow', [])
                if children and not all(c['Type'] == 'EmbeddedData' for c in children):
                    found.append([blocks[c['ID']]['Description'] for c in children if c['Type'] in ('Standard', 'Block')])
            walk(node.get('Flow', []))
    walk(flow['Flow'])
    return found


def ordered_choices(question):
    """[(choice id, choice)] in the order shown (ChoiceOrder when the survey sets one)."""
    choices = question.get('Choices') or {}
    order = [str(k) for k in (question.get('ChoiceOrder') or choices)]
    return [(k, choices[k]) for k in order if k in choices]
