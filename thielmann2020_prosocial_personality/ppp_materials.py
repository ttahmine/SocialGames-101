"""The German wording of wave 6 (T6) from the authors' "Items & Materials.xlsx" (OSF m2abp), read with the standard
library. The sheet "T6 Cheating + Prosocial Beh" has one row per screen: Criterion, Paradigm, Variables in Dataset,
Instructions (English), Instructions (German), Reference. The German column is the original; the English column is
the authors' translation for the OSF (it has errors, e.g. "10€" for the 4€ of the public goods game).
"""
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile

HERE = Path(__file__).resolve().parent
WORKBOOK = HERE / 'original_data' / 'Items & Materials.xlsx'
SHEET = 'T6 Cheating + Prosocial Beh'
NS = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
      'p': 'http://schemas.openxmlformats.org/package/2006/relationships'}
COLUMNS = {'A': 'criterion', 'B': 'paradigm', 'C': 'variables', 'D': 'english', 'E': 'german', 'F': 'reference'}
# The answer format the materials note in brackets for the programmers, e.g. "[Dropdown; 0€-4€ in 0.50€ Schritten]".
ANNOTATION = re.compile(r'\s*\[Dropdown;[^\]]*\]')


def sheet_rows(name=SHEET):
    """[{criterion, paradigm, variables, english, german, reference}] in sheet order, header row left out."""
    with zipfile.ZipFile(WORKBOOK) as book:
        strings = [''.join(t.text or '' for t in si.iter(f"{{{NS['m']}}}t"))
                   for si in ET.fromstring(book.read('xl/sharedStrings.xml')).findall('m:si', NS)]
        workbook = ET.fromstring(book.read('xl/workbook.xml'))
        rid = next(s.get(f"{{{NS['r']}}}id") for s in workbook.find('m:sheets', NS) if s.get('name') == name)
        rels = ET.fromstring(book.read('xl/_rels/workbook.xml.rels'))
        target = next(r.get('Target') for r in rels.findall('p:Relationship', NS) if r.get('Id') == rid)
        sheet = ET.fromstring(book.read('xl/' + target.lstrip('/').removeprefix('xl/')))
    out = []
    for row in sheet.iter(f"{{{NS['m']}}}row"):
        cells = {}
        for c in row.findall('m:c', NS):
            column = re.match(r'[A-Z]+', c.get('r')).group()
            value = c.find('m:v', NS)
            inline = c.find('m:is', NS)
            if c.get('t') == 's' and value is not None:
                cells[column] = strings[int(value.text)]
            elif inline is not None:
                cells[column] = ''.join(t.text or '' for t in inline.iter(f"{{{NS['m']}}}t"))
            elif value is not None:
                cells[column] = value.text
        out.append({key: cells.get(column, '') for column, key in COLUMNS.items()})
    return out[1:]


def clean(text):
    """The screen text: the programmers' answer-format notes removed, each line stripped of surrounding blanks and
    tabs, runs of blank lines reduced to one paragraph break. Wording, punctuation and bullets ('* ') unchanged."""
    lines = [line.strip() for line in ANNOTATION.sub('', text).replace('\r', '').split('\n')]
    return re.sub(r'\n{3,}', '\n\n', '\n'.join(lines)).strip()


def screens():
    """{paradigm: [{'variables': ..., 'text': German screen text}]}, the screens of each paradigm in sheet order.
    Rows without a paradigm name continue the paradigm above them."""
    out, paradigm = {}, None
    for row in sheet_rows():
        if row['paradigm']:
            paradigm = row['paradigm'].strip()
        if row['german'].strip():
            out.setdefault(paradigm, []).append({'variables': row['variables'].strip(), 'text': clean(row['german'])})
    return out


# The comprehension options, one marked (x) in the materials. The spite-game questions have no mark; the first
# option is the only one consistent with the instructions (a rejection costs only the proposer).
CORRECT_UNMARKED = {'sg1': 0, 'sg2': 0}


def comprehension(text, prefix):
    """(question, options, index of the correct option) from the comprehension screen."""
    paragraphs = text.split('\n\n')
    lines = paragraphs[-1].split('\n')
    stem = '\n\n'.join(paragraphs[:-1] + [lines[0]])
    options = [line.removeprefix('* ').strip() for line in lines[1:]]
    marked = [i for i, o in enumerate(options) if o.endswith('(x)')]
    options = [o.removesuffix('(x)').strip() for o in options]
    correct = marked[0] if marked else CORRECT_UNMARKED[prefix]
    assert len(marked) <= 1 and len(options) == 4 and stem.endswith('ist richtig?'), (prefix, marked, options)
    return stem, options, correct
