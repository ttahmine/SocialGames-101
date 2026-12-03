"""Shared wording fixes for the text (rule 5): answer labels worded in the first person on screen are put in the
second person, and obvious typos in the survey wording are corrected. Each study lists what it changes in
metadata ('worded_by_us', 'corrected_text'). Standard library only."""
import re

# English answer labels in the first person ("If Participant A sends $1 to me, I will send back ($0 - $3):",
# "Among 10 apples, I send [initials]:"): only lines that start like an answer label are changed, so quoted
# messages from other people ("the third party wants you to know: I will ...") keep their words.
EN_LABEL_START = re.compile(r'^\s*(If |Among |I understand )')
EN_SECOND_PERSON = [(r'\bI\b', 'you'), (r'\bme\b', 'you'), (r'\bmy\b', 'your'), (r'\bmine\b', 'yours'),
                    (r'\bam\b', 'are'), (r'^you\b', 'You')]
# Typos in the survey wording, corrected everywhere they occur.
TYPOS = [('​', ''), (' with me with me', ' with me'), ('blocksof', 'blocks of'),
         ('Participants A sends', 'Participant A sends'), ('rejects to share', 'refuses to share'),
         ('accepts to share', 'agrees to share'), (' block- ', ' block - '), (' :', ':'),
         ('can at most sent back', 'can at most send back'), ('the the ', 'the '), ('partcipants', 'participants'),
         ('after you respond all', 'after you respond to all'),
         ('Among 98 dollars, [initials]', 'Among 98 dollars, I send [initials]')]   # the verb was missing on this screen


def fix_typos(text):
    for old, new in TYPOS:
        text = text.replace(old, new)
    return text


def second_person_en(text):
    """Every answer-label line of `text` in the second person, and the shared typo fixes."""
    lines = []
    for line in fix_typos(text).split('\n'):
        if EN_LABEL_START.match(line):
            for pattern, replacement in EN_SECOND_PERSON:
                line = re.sub(pattern, replacement, line)
        lines.append(line)
    return fix_counts('\n'.join(lines))


# English counts: "0 apple" -> "0 apples", "1 apples" -> "1 apple", "1 pennies" -> "1 penny".
NOUNS = ('candy bar', 'tea bag', 'gift card', 'postage stamp', 'cinema ticket', 'apple', 'book', 'pencil', 'cookie',
         'bitcoin', 'cent', 'dollar', 'block', 'slice', 'day', 'hour', 'mug', 'ticket', 'card', 'stamp', 'bag')
_NOUN = '|'.join(sorted(NOUNS, key=len, reverse=True))


def fix_counts(text):
    text = re.sub(rf'(?<![\d.,$])\b(0|[2-9]|[1-9]\d+) ({_NOUN})\b(?!s)', r'\1 \2s', text)
    text = re.sub(rf'(?<![\d.,$])\b1 ({_NOUN})s\b', r'1 \1', text)
    return re.sub(r'(?<![\d.,$])\b1 pennies\b', '1 penny', text)
