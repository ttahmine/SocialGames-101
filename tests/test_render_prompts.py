"""The shared prompt rules (scripts/render_prompts.py) on small hand-made rows."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts import render_prompts as R


def row(**values):
    base = {'participant_id': 'XX_001', 'stage': 'contribution', 'question_id': 'Q1',
            'question': 'How much do you contribute?', 'response_set': '0-20', 'response': '5', 'response_order': '0'}
    base.update(values)
    return base


STUDY = R.Study(
    experiment='test', preamble=lambda rows: ['Instructions.'],
    sentences={'contribution': lambda r: f"You contribute {R.mark(r['response'])} points." if r['response']
               else 'You do not answer in time.',
               'punishment': lambda r: 'You assign ' + ', '.join(
                   f'{R.mark(v)} points to member {k[-1]}' for k, v in R.parts(r['response']).items()) + '.',
               'practice contribution': lambda r: f"You contribute {R.mark(r['response'])} points."},
    feedback_names={'item_1': 'group total'}, feedback_lead='Last round:')


class RenderTests(unittest.TestCase):
    def test_value_only_with_space(self):
        text, meta, rt, _ = R.render([row()], STUDY)
        self.assertIn(' <<5>> points.', text)
        self.assertEqual(meta, [{'response_order': 0, 'stage': 'contribution', 'practice': False}])

    def test_one_marker_per_part(self):
        rows = [row(stage='punishment', response='partner_1=0; partner_2=3')]
        text, meta, _, _ = R.render(rows, STUDY)
        self.assertEqual(R.MARK.findall(text), ['0', '3'])
        self.assertEqual([m['part'] for m in meta], ['partner_1', 'partner_2'])

    def test_blank_response_is_not_marked(self):
        text, meta, _, _ = R.render([row(response='')], STUDY)
        self.assertNotIn('<<', text)
        self.assertEqual(meta, [])

    def test_feedback_before_question_and_unknown_left_out(self):
        text, _, _, _ = R.render([row(feedback='item_1=40')], STUDY)
        self.assertLess(text.index('Last round: group total: 40.'), text.index('How much'))
        text, _, _, _ = R.render([row(feedback='unknown')], STUDY)
        self.assertNotIn('unknown', text)

    def test_study_feedback_screen_replaces_generic_line(self):
        verbatim = R.Study(experiment='t', preamble=lambda rows: [], sentences=STUDY.sentences,
                           feedback_text=lambda r: 'Results: ' + R.parts(r['feedback'])['item_1'])
        text, _, _, _ = R.render([row(feedback='item_1=40')], verbatim)
        self.assertLess(text.index('Results: 40'), text.index('How much'))
        self.assertNotIn('You see:', text)
        text, _, _, _ = R.render([row(feedback='unknown')], verbatim)
        self.assertNotIn('Results', text)

    def test_practice_is_marked_and_flagged(self):
        _, meta, _, _ = R.render([row(stage='practice contribution')], STUDY)
        self.assertTrue(meta[0]['practice'])

    def test_marker_must_match_response(self):
        wrong = R.Study(experiment='t', preamble=lambda rows: [],
                        sentences={'contribution': lambda r: 'You contribute <<7>> points.'})
        with self.assertRaises(ValueError):
            R.render([row()], wrong)

    def test_missing_space_is_rejected(self):
        tight = R.Study(experiment='t', preamble=lambda rows: [],
                        sentences={'contribution': lambda r: f"You contribute:{R.mark(r['response'])}."})
        with self.assertRaises(ValueError):
            R.render([row()], tight)

    def test_non_game_rows_stay_out_and_order_is_checked(self):
        survey = row(stage='questionnaire', response_order='', question='How much did you trust the other players in this game overall?')
        text, meta, _, _ = R.render([row(), survey], STUDY)
        self.assertNotIn('trust', text)
        with self.assertRaises(ValueError):
            R.render([row(response_order='1')], STUDY)

    def test_shown_stage_may_appear_unmarked(self):
        guess = row(stage='expectation', response_order='', question='How much do you think the other player gives you?',
                    response='4')
        shown = R.Study(experiment='t', preamble=lambda rows: [], sentences=STUDY.sentences,
                        before=lambda event, previous, rows: [f"{rows[1]['question']} {rows[1]['response']}"],
                        shown_stages=('expectation',))
        text, meta, _, _ = R.render([row(), guess], shown)
        self.assertIn('gives you? 4', text)
        self.assertEqual(R.MARK.findall(text), ['5'])
        hidden = R.Study(experiment='t', preamble=lambda rows: [], sentences=STUDY.sentences, before=shown.before)
        with self.assertRaises(ValueError):
            R.render([row(), guess], hidden)

    def test_identifier_never_in_text(self):
        leaky = R.Study(experiment='t', preamble=lambda rows: [rows[0]['participant_id']],
                        sentences=STUDY.sentences)
        with self.assertRaises(ValueError):
            R.render([row()], leaky)

    def test_constructed_sentence_is_recorded(self):
        known = R.Study(experiment='t', preamble=lambda rows: ['Instructions.'], sentences=STUDY.sentences,
                        constructed=lambda rows: [('You are white and liberal.', 'own identity')])
        record = R.build_record([row()], known)
        self.assertIn('You are white and liberal.', record['text'])
        self.assertEqual(record['metadata']['constructed_text'],
                         [{'sentence': 'You are white and liberal.', 'why': 'own identity'}])


    def test_shown_question_and_last_screen(self):
        rows = [row(), row(response='3', response_order='1')]
        study = R.Study(experiment='t', preamble=lambda rows: [], sentences=STUDY.sentences,
                        question=lambda r: 'How much?',
                        after=lambda event, rows: [] if R.is_last_response(event, rows) else ['Next.'])
        text, _, _, _ = R.render(rows, study)
        self.assertNotIn('How much do you contribute?', text)
        self.assertEqual(text.count('How much? You contribute'), 2)
        self.assertEqual(text.count('Next.'), 1)
        self.assertFalse(text.endswith('Next.'))

    def test_response_time_in_text(self):
        text, meta, rts, _ = R.render([row(rt='3249'), row(response_order='1', rt='')], STUDY)
        self.assertIn('You contribute <<5>> points in 3.2 seconds.', text)
        self.assertEqual(text.count(' seconds'), 1)
        self.assertEqual(R.rt_phrase(8000), 'in 8 seconds')
        self.assertEqual(R.rt_phrase(1000), 'in 1 second')
        self.assertEqual(rts, [3249, None])

    def test_shown_stage_prints_unmarked_answer(self):
        pref = row(stage='preferences', response_order='', question='Which of the following shapes would you prefer?',
                   response_set='Square | Triangle', response='Square')
        options = lambda opts: 'Options: ' + '; '.join(opts) + '.'
        shows = R.Study(experiment='t', preamble=lambda rows: [R.shown_answer(rows[1], options)],
                        sentences=STUDY.sentences, shown_stages=('preferences',))
        text, meta, _, _ = R.render([row(), pref], shows)
        self.assertIn('Which of the following shapes would you prefer? Options: Square; Triangle. You chose Square.', text)
        self.assertEqual(len(meta), 1)
        hidden = R.Study(experiment='t', preamble=shows.preamble, sentences=STUDY.sentences)
        with self.assertRaises(ValueError):
            R.render([row(), pref], hidden)

    def test_headings_are_short_and_printed_once(self):
        out = R.apply_headings(['Decision task 1\nRead this.', 'Decision task 1', 'Rules of decision task 1',
                                'Decision task 2'],
                               [(r'Decision task (\d)', r'Part \1'), (r'Rules of decision task \d', None)])
        self.assertEqual(out, ['Part 1\nRead this.', 'Part 2'])

    def test_rounds_and_parts_are_numbered(self):
        rows = [row(response_order='0'), row(response_order='1', question_id='Q2'),
                row(response_order='2', question_id='Q3', stage='punishment')]
        rounds = R.with_rounds(lambda e, p, r: ['Screen.'], 'Round {}', ('contribution',))
        self.assertEqual([rounds(r, None, rows) for r in rows],
                         [['Round 1', 'Screen.'], ['Round 2', 'Screen.'], ['Screen.']])
        parts = R.with_parts(lambda e, p, r: [], 'Part {}')
        self.assertEqual([parts(r, None, rows) for r in rows], [['Part 1'], [], ['Part 2']])
        self.assertEqual(R.parts_preamble(lambda r: ['Intro.'], 'Part {}')(rows), ['Part 1', 'Intro.'])
        self.assertEqual(R.parts_preamble(lambda r: ['Intro.'], 'Part {}')(rows[:1]), ['Intro.'])

    def test_repeated_question_is_printed_in_full(self):
        rows = [row(question='Rules.\n\nHow much?'), row(question='Rules.\n\nHow much?', response_order='1')]
        study = R.Study(experiment='t', preamble=lambda rows: [], sentences=STUDY.sentences)
        text, meta, _, _ = R.render(rows, study)
        self.assertEqual(text.count('Rules.\n\nHow much? You contribute'), 2)
        self.assertNotIn('Same question', text)
        self.assertEqual(len(meta), 2)


class GuessTests(unittest.TestCase):
    def test_guess_is_marked_in_place_and_flagged(self):
        rows = [row(), row(stage='expectation', response_order='', question_id='E1', response='7')]
        study = R.Study(experiment='test', preamble=lambda rows: ['Instructions.'],
                        sentences=STUDY.sentences, shown_stages=('expectation',),
                        after=lambda event, rows: [f'I expect (0 to 20) {R.guess(rows[1])} points.'])
        text, meta, _, _ = R.render(rows, study)
        self.assertEqual(R.MARK.findall(text), ['5', '7'])
        self.assertEqual([m.get('guess', False) for m in meta], [False, True])
        self.assertNotIn('response_order', meta[1])


if __name__ == '__main__':
    unittest.main()
