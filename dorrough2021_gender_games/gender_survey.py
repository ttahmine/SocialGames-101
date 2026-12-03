"""Read the two Unipark survey exports (original_data/unipark/Part1_final.gpx, Part2_final.gpx): pages, the
variables on each page and the wording participants saw, in each of the ten language versions. Shared by
preprocess_data.py and generate_prompts.py. Standard library only.

A .gpx file is a gzipped XML export; most attribute values are base64-encoded. The default language (US English)
is stored on the elements themselves; the other nine versions are <language> elements keyed by language id, text
type and element id (container coid, question q_id, item v_id, answer category rc_id).
"""
import base64
import binascii
from collections import defaultdict
from functools import lru_cache
import gzip
import html
from pathlib import Path
import re
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
UNIPARK = HERE / 'original_data' / 'unipark'
# Unipark language id = the survey's own `nation` answer (Stata do-file, lines 173-180).
NATIONS = {1: 'USA', 2: 'Sweden', 3: 'Spain', 4: 'Japan', 5: 'China', 6: 'Russia', 7: 'Chile', 8: 'Mexico',
           9: 'Colombia', 10: 'Indonesia'}
LANGUAGE = {1: 'en', 2: 'sv', 3: 'es', 4: 'ja', 5: 'zh', 6: 'ru', 7: 'es', 8: 'es', 9: 'es', 10: 'id'}


def decode(value):
    try:
        return base64.b64decode(value, validate=True).decode('utf-8')
    except (binascii.Error, UnicodeDecodeError, ValueError):
        return value


def to_text(markup):
    """Survey HTML -> list of paragraphs: line breaks kept, images, scripts and tags removed, spaces collapsed."""
    markup = re.sub(r'(?is)<script.*?</script>|<style.*?</style>', '', markup or '')
    markup = re.sub(r'<img[^>]*>', '', markup)
    markup = re.sub(r'(?i)<br\s*/?>', '\n', markup)
    markup = re.sub(r'(?i)</p>|</li>|</ol>|</ul>|</div>|</tr>|</h\d>', '\n\n', markup)
    markup = re.sub(r'(?i)<li[^>]*>', '- ', markup)
    text = html.unescape(re.sub(r'<[^>]+>', '', markup)).replace('\xa0', ' ')
    lines = [' '.join(line.split()) for line in text.split('\n')]
    paragraphs, current = [], []
    for line in lines + ['']:
        if line and line != '//':
            current.append(line)
        elif current:
            paragraphs.append('\n'.join(current))
            current = []
    return paragraphs


class Survey:
    def __init__(self, path):
        root = ET.fromstring(gzip.open(path).read())
        self.translations = defaultdict(dict)
        for e in root.iter('language'):
            a = {k: decode(v) for k, v in e.attrib.items()}
            self.translations[int(a['lang_id'])][(a['text_type'], a['type_id'])] = a['text']
        self.pages = {}
        for e in root.iter('page'):
            page = Page(e, self)
            self.pages[page.id] = page

    def word(self, lang, kind, key, default):
        return self.translations.get(lang, {}).get((kind, key), default) if lang != 1 else default


class Page:
    def __init__(self, element, survey):
        attrs = {k: decode(v) for k, v in element.attrib.items()}
        self.id, self.title, self.survey = attrs['pgid'], attrs['pgtitle'].strip(), survey
        self.blocks, self.questions = [], []
        for child in element.iter():
            a = {k: decode(v) for k, v in child.attrib.items()}
            if child.tag == 'container' and a.get('gp_type') == '998' and a.get('cotext'):
                self.blocks.append((a['coid'], a['cotext']))
            if child.tag == 'question' and a.get('gp_type') not in ('998', '931', '930'):
                items = [{k: decode(v) for k, v in i.attrib.items()} for i in child.findall('item')]
                cats = [{k: decode(v) for k, v in c.attrib.items()} for c in child.iter('rcat')]
                self.questions.append({'q_id': a['q_id'], 'text': a.get('q_text', ''),
                                       'instruction': a.get('q_instruct', ''),
                                       'items': [(i.get('output_varname') or i.get('varname'), i['v_id'],
                                                  i.get('itemtext', '')) for i in items],
                                       'categories': [(c['rc_id'], c.get('code', ''), c.get('r_cat', ''))
                                                      for c in cats]})

    @property
    def variables(self):
        return [name for q in self.questions for name, _, _ in q['items']]

    def block_text(self, lang):
        return [p for coid, text in self.blocks for p in to_text(self.survey.word(lang, 'cotext', coid, text))]

    def question_text(self, q, lang):
        return (to_text(self.survey.word(lang, 'q_text', q['q_id'], q['text']))
                + to_text(self.survey.word(lang, 'q_instruct', q['q_id'], q['instruction'])))

    def item_text(self, v_id, default, lang):
        return ' '.join(to_text(self.survey.word(lang, 'item', v_id, default)))

    def category_text(self, rc_id, default, lang):
        return ' '.join(to_text(self.survey.word(lang, 'rcat', rc_id, default)))

    def text(self, lang):
        """The page's paragraphs in one language: text blocks, then each question's wording and instruction."""
        out = self.block_text(lang)
        for q in self.questions:
            out += self.question_text(q, lang)
        return out


@lru_cache(maxsize=None)
def survey(part):
    return Survey(UNIPARK / f'Part{part}_final.gpx')
