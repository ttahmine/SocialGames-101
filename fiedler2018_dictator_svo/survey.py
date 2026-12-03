"""Read the Unipark survey exports (original_data/unipark/IF_<country>.gpx): page titles, the variables on each page
and the wording participants saw. Shared by preprocess_data.py and generate_prompts.py. Standard library only.

A .gpx file is a gzipped XML export of the survey; most attribute values are base64-encoded.
"""
import base64
import binascii
from functools import lru_cache
import gzip
import html
from pathlib import Path
import re
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
UNIPARK = HERE / 'original_data' / 'unipark'
COUNTRIES = ('Chile', 'Colombia', 'Peru', 'USA', 'Venezuela')
LANGUAGE = {'USA': 'en', 'Chile': 'es', 'Colombia': 'es', 'Peru': 'es', 'Venezuela': 'es'}


def decode(value):
    try:
        return base64.b64decode(value, validate=True).decode('utf-8')
    except (binascii.Error, UnicodeDecodeError, ValueError):
        return value


def to_text(markup):
    """Survey HTML -> plain text: line breaks kept, images and tags removed, runs of spaces (used on screen to
    align the payment formula) collapsed, blank lines between paragraphs."""
    markup = re.sub(r'<img[^>]*>', '', markup or '')
    markup = re.sub(r'(?i)<br\s*/?>', '\n', markup)
    markup = re.sub(r'(?i)</p>|</li>|</ol>|</ul>', '\n\n', markup)
    markup = re.sub(r'(?i)<li[^>]*>', '- ', markup)
    text = html.unescape(re.sub(r'<[^>]+>', '', markup)).replace('\xa0', ' ')
    lines = [' '.join(line.split()) for line in text.split('\n')]
    paragraphs, current = [], []
    for line in lines + ['']:
        if line:
            current.append(line)
        elif current:
            paragraphs.append('\n'.join(current))
            current = []
    return paragraphs


class Page:
    def __init__(self, element):
        attrs = {k: decode(v) for k, v in element.attrib.items()}
        self.id, self.title = attrs['pgid'], attrs['pgtitle']
        self.blocks, self.questions = [], []
        for child in element.iter():
            a = {k: decode(v) for k, v in child.attrib.items()}
            if child.tag == 'container' and a.get('gp_type') == '998' and a.get('cotext'):
                self.blocks.append(to_text(a['cotext']))
            if child.tag == 'question' and a.get('gp_type') not in ('998', '931', '930'):
                items = [{k: decode(v) for k, v in i.attrib.items()} for i in child.findall('item')]
                self.questions.append({'text': to_text(a.get('q_text', '')),
                                       'instruction': to_text(a.get('q_instruct', '')),
                                       'items': [(i.get('output_varname') or i.get('varname'), i.get('itemtext', ''))
                                                 for i in items],
                                       'categories': [decode(c.attrib.get('r_cat', '')) for c in child.iter('rcat')]})

    @property
    def variables(self):
        return [name for q in self.questions for name, _ in q['items']]

    def text(self):
        """The page's paragraphs: text blocks, then each question's wording and instruction."""
        out = [p for block in self.blocks for p in block]
        for q in self.questions:
            out += q['text'] + q['instruction']
        return out


@lru_cache(maxsize=None)
def pages(country):
    root = ET.fromstring(gzip.open(UNIPARK / f'IF_{country}.gpx').read())
    return {p.id: p for p in (Page(e) for e in root.iter('page'))}
