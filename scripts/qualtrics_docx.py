"""Read a Qualtrics survey's Word export (.docx) into blocks and questions, for surveys whose .qsf is not available.

`blocks(path, tags)` returns [(block name, [question])] in the export's order; a question is
{'tag', 'paragraphs', 'items', 'entry'}: its wording as paragraphs, the labelled fields of a form question
(choice number -> label), and whether it has a single text-entry line. `tags` lists the export tags of the
survey (question names can contain spaces, e.g. "immediate kin"), so each question's start can be found.
Timing questions and page breaks are dropped. Standard library only.
"""
import html
import re
import zipfile

ITEM = re.compile(r'^(.*?)\s*\((\d+)\)\s*_{5,}\s*$', re.S)
LINE = re.compile(r'^_{5,}$')


def word_paragraphs(path):
    xml = zipfile.ZipFile(path).read('word/document.xml').decode('utf-8')
    out = []
    for p in re.findall(r'<w:p[ >].*?</w:p>', xml, flags=re.S):
        p = re.sub(r'<w:br/>', '\n', p)
        out.append(html.unescape(''.join(re.findall(r'<w:t(?: [^>]*)?>([^<]*)</w:t>', p))).replace('\xa0', ' '))
    return out


def clean_lines(text):
    """Paragraph text -> its lines with spaces collapsed, empty lines dropped (each line is a paragraph)."""
    return [' '.join(line.split()) for line in text.split('\n') if line.strip()]


def blocks(path, tags):
    tags = sorted(tags, key=len, reverse=True)
    result, block, question = [], None, None
    for raw in word_paragraphs(path):
        text = raw.strip()
        if text.startswith('Start of Block: '):
            block = (text[len('Start of Block: '):], [])
            result.append(block)
            question = None
            continue
        if block is None or not text or text.startswith('End of Block') or text == 'Page Break':
            continue
        tag = next((t for t in tags if text == t or text.startswith(t + ' ') or text.startswith(t + '\n')), None)
        if tag is None and re.match(r'Q\d+(\s|$)', text):
            tag = text.split()[0]
        if tag is not None:
            question = {'tag': tag, 'paragraphs': clean_lines(text[len(tag):]), 'items': {}, 'entry': False}
            block[1].append(question)
            continue
        if question is None:
            continue
        match = ITEM.match(text)
        if match:
            question['items'][match.group(2)] = ' '.join(match.group(1).split())
        elif LINE.match(text):
            question['entry'] = True
        elif question['paragraphs'] and question['paragraphs'][0] == 'Timing':
            continue
        else:
            question['paragraphs'] += clean_lines(text)
    for _, questions in result:
        questions[:] = [q for q in questions if q['paragraphs'][:1] != ['Timing']]
    return result
