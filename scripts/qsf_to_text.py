"""Write the participant-facing text of a Qualtrics survey export (.qsf) as Markdown, in survey-flow order.

For each question: the export tag (the column name in the data), the question type, the exact wording, the answer
options and scales, display logic, and the randomizers, branches and embedded-data fields of the survey flow. Piped
text such as ${q://QID99/ChoiceTextEntryValue} is shown as ${Q99}, named after the question it pipes from. Questions in
the Trash block or outside the flow, which participants never saw, are listed separately at the end. Images are shown
as [image]; the Word export of the survey has them.

Usage: python scripts/qsf_to_text.py <survey.qsf> [...]   (writes <survey>_survey.md next to each file)
"""
import html
import json
import re
import sys
from pathlib import Path
def clean(s):
    if not s: return ''
    s = re.sub(r'<img[^>]*>', ' [image] ', s, flags=re.I)
    s = re.sub(r'\$\{q://(QID\d+)/([A-Za-z]+)\}', lambda m: '${'+TAGS.get(m.group(1),m.group(1))+'}', s)
    s = re.sub(r'<br\s*/?>|</p>|</div>|</li>', '\n', s, flags=re.I)
    s = re.sub(r'<li[^>]*>', '- ', s, flags=re.I)
    s = re.sub(r'<[^>]+>', '', s)
    s = html.unescape(s).replace('\xa0', ' ')
    s = re.sub(r'<[^>]+>', '', s)
    s = re.sub(r'[ \t]+', ' ', s)
    s = re.sub(r'\n\s*\n+', '\n\n', s)
    return s.strip()
TAGS={}
QS={}

def cond_desc(c):
    if c.get('LogicType') == 'Question' and c.get('QuestionID') in QS:
        q = QS[c['QuestionID']]; tag = q.get('DataExportTag') or c['QuestionID']
        loc = c.get('ChoiceLocator','') ; cid = loc.rstrip('/').split('/')[-1]
        ch = (q.get('Choices') or {}).get(cid, {})
        label = one(ch.get('Display','')) if isinstance(ch, dict) else cid
        conj = c.get('Conjuction','')
        return f"{conj + ' ' if conj else ''}{tag} choice {cid} (“{label[:80]}”) {c.get('Operator','')}"
    return clean(c.get('Description',''))
def one(s): return re.sub(r'\s*\n\s*', ' ', clean(s))
def ordered(d, order):
    if not d: return []
    keys = [str(k) for k in (order or d.keys())]
    return [(k, d[k]) for k in keys if k in d]
def convert(path):
    d = json.load(open(path, encoding='utf-8-sig'))
    el = d['SurveyElements']
    by = {}
    for e in el: by.setdefault(e['Element'], []).append(e)
    qs = {e['PrimaryAttribute']: e['Payload'] for e in by.get('SQ', [])}
    QS.update(qs)
    TAGS.update({k: (v.get('DataExportTag') or k) for k, v in qs.items()})
    blocks_payload = by['BL'][0]['Payload']
    blocks = blocks_payload if isinstance(blocks_payload, list) else list(blocks_payload.values())
    blocks = {b['ID']: b for b in blocks if isinstance(b, dict) and 'ID' in b}
    flow = by['FL'][0]['Payload']
    out = []
    name = d['SurveyEntry']['SurveyName']
    out.append(f"# {name}\n")
    out.append(f"Source: Qualtrics export ({Path(path).name}), extracted {len(qs)} survey items. Survey status in export: {d['SurveyEntry'].get('SurveyStatus')}. Created {d['SurveyEntry'].get('SurveyCreationDate')}.\n")
    used=set(); nlang=set()
    def fmt_q(qid, q):
        lines=[]
        t = q.get('QuestionType'); sel=q.get('Selector')
        tag = q.get('DataExportTag') or qid
        lines.append(f"**{tag}** ({t}/{sel})")
        txt = clean(q.get('QuestionText',''))
        if txt: lines.append('\n'.join('> '+l if l else '>' for l in txt.split('\n')))
        ch = ordered(q.get('Choices'), q.get('ChoiceOrder'))
        if ch:
            lines.append('Choices: ' + ' | '.join(f"{k}={one(v.get('Display',''))}" for k,v in ch))
        cf = q.get('Configuration') or {}
        if t == 'Slider' and 'CSSliderMin' in cf:
            lines.append(f"Slider range: {cf.get('CSSliderMin')} to {cf.get('CSSliderMax')}, {cf.get("GridLines")} grid lines, {cf.get("NumDecimals")} decimals")
        an = ordered(q.get('Answers'), q.get('AnswerOrder'))
        if an:
            lines.append('Scale: ' + ' | '.join(f"{k}={one(v.get('Display',''))}" for k,v in an))
        if q.get('DisplayLogic'):
            conds=[]
            for k,v in q['DisplayLogic'].items():
                if isinstance(v, dict):
                    for kk,c in v.items():
                        if isinstance(c, dict) and c.get('Description'): conds.append(cond_desc(c))
            if conds: lines.append('Display logic: ' + ' '.join(conds))
        if q.get('Language'): nlang.update(q['Language'].keys())
        used.add(qid)
        return '\n\n'.join(lines)
    def walk(node, depth):
        t = node.get('Type')
        h = '#' * min(depth+2, 6)
        if t in ('Block','Standard','Default'):
            b = blocks.get(node.get('ID'))
            if not b: return
            out.append(f"{h} Block: {b.get('Description')}\n")
            for be in b.get('BlockElements', []):
                if be.get('Type') == 'Question':
                    qid = be['QuestionID']
                    if qid in qs: out.append(fmt_q(qid, qs[qid]) + '\n')
                elif be.get('Type') == 'Page Break':
                    out.append('*[page break]*\n')
            return
        if t in ('Randomizer','BlockRandomizer'):
            out.append(f"{h} Randomizer: show {node.get('SubSet')} of {len(node.get('Flow',[]))} (evenly present: {node.get('EvenPresentation')})\n")
        elif t == 'Branch':
            desc=[]
            for k,v in (node.get('BranchLogic') or {}).items():
                if isinstance(v, dict):
                    for kk,c in v.items():
                        if isinstance(c, dict) and c.get('Description'): desc.append(cond_desc(c))
            out.append(f"{h} Branch if: {' '.join(desc)}\n")
        elif t == 'EmbeddedData':
            eds = ', '.join(f"{x.get('Field')}={x.get('Value','')}" for x in node.get('EmbeddedData',[]))
            out.append(f"{h} Embedded data: {eds}\n")
        elif t == 'Group':
            out.append(f"{h} Group: {node.get('Description','')}\n")
        elif t == 'EndSurvey':
            out.append(f"{h} End of survey\n")
        elif t not in ('Root',):
            out.append(f"{h} Flow element: {t}\n")
        for ch in node.get('Flow', []) or []:
            walk(ch, depth+1)
    walk(flow, 0)
    rest = [q for q in qs if q not in used]
    if rest:
        out.append("## Not shown to participants: items in Trash or in blocks outside the survey flow (kept for reference)\n")
        for qid in rest: out.append(fmt_q(qid, qs[qid]) + '\n')
    if nlang: out.insert(2, f"Translations stored in the export: {', '.join(sorted(nlang))}\n")

    target = Path(path).with_name(Path(path).stem + '_survey.md')
    target.write_text('\n'.join(out) + '\n', encoding='utf-8')
    print(target, len(qs) - len(rest), 'shown', len(rest), 'not shown')


if __name__ == '__main__':
    for arg in sys.argv[1:]:
        convert(arg)
