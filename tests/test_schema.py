"""Regression checks for ambiguous match positions and delayed/multiple responses."""
import csv
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts import audit_shared_fields as audit
from scripts.schema_utils import type_label, type_value


class SchemaTests(unittest.TestCase):
    def setUp(self):
        self.path = ROOT / 'posten2025_public_goods/processed_data/exp2.csv'
        self.rows = audit.read(self.path)
        self.rows = [r for r in self.rows if r['participant_id'] == 'PG3_004']

    def test_delayed_punishment_keeps_earlier_game_and_multiple_answers(self):
        audit.check_design(self.path, self.rows)
        punishment = [r for r in self.rows if r['stage'] == 'punishment']
        contribution = next(r for r in self.rows if r['stage'] == 'contribution' and r['game'] == '2')
        self.assertEqual(len(punishment), 5)
        self.assertEqual({r['game'] for r in punishment}, {'1'})
        self.assertTrue(all(int(r['response_order']) > int(contribution['response_order']) for r in punishment))

    def test_wrong_punishment_game_is_rejected(self):
        next(r for r in self.rows if r['stage'] == 'punishment')['game'] = '2'
        with self.assertRaises(AssertionError):
            audit.check_design(self.path, self.rows)

    def test_duplicate_round_is_rejected(self):
        for row in self.rows:
            row['round'] = row['game']
        with self.assertRaises(AssertionError):
            audit.check_design(self.path, self.rows)

    def test_unknown_match_is_not_inferred_as_first_match(self):
        path = ROOT / 'ugurlar2023_multcat_pd/processed_data/exp2.csv'
        rows = audit.read(path)
        fragment = next(r for r in rows if r['game'] == 'unknown')
        self.assertEqual(fragment['response_order'], '0')
        session = [r for r in rows if r['participant_id'] == fragment['participant_id']]
        audit.check_design(path, session)
        self.assertEqual(sum(r['stage'] == 'decision' for r in session), 1)

    def test_types_are_lossless_and_stay_attached_to_the_response(self):
        path = ROOT / 'dorrough2023_multcat_pd/processed_data/exp1.csv'
        rows = audit.read(path)
        for row in rows:
            for key in ('participant_type', 'partner_type'):
                self.assertEqual(type_value(type_label(row[key])), row[key])

    def test_multi_value_labels_are_numbered_from_one(self):
        for good in ('type_1=Blue; type_2=Square', 'account_1=10; account_2=0',
                     'partner_1_type_1=Blue; partner_1_type_2=Square; partner_2_type_1=Green; partner_2_type_2=Square',
                     'partner_1_account_1=3; partner_1_account_2=7; partner_2_account_1=5; partner_2_account_2=5',
                     'partner_4=0; partner_6=3', 'partner_2_type_1=Blue'):
            self.assertIsNotNone(audit.labelled(good))
        for bad in ('color=Blue; shape=Square', 'RED=10; BLUE=0', 'type_0=Blue', 'type_1=Blue; type_3=Square',
                    'partner_2_type_2=Square', 'item_2=5'):
            with self.assertRaises(ValueError):
                audit.labelled(bad)

    def test_free_text_is_allowed_only_outside_game_responses(self):
        chat = {'response_order': '', 'stage': 'chat', 'response': 'what is 1+1=?; ok'}
        audit.check_labelled_values('exp1.csv', 2, chat)
        with self.assertRaises(AssertionError):
            audit.check_labelled_values('exp1.csv', 2, dict(chat, response_order='3'))

    def test_feedback_about_a_partner_names_the_item(self):
        audit.check_labelled_values('exp1.csv', 2, {'feedback': 'partner_1_item_1=10; item_1=40'})
        with self.assertRaises(AssertionError):
            audit.check_labelled_values('exp1.csv', 2, {'feedback': 'partner_1=10; item_1=40'})

    def test_removed_or_reordered_columns_are_rejected(self):
        module = audit.load(self.path.parent.parent)
        shared = [r['Field'] for r in audit.read(ROOT / 'CODEBOOK.csv')]
        with self.assertRaises(AssertionError):
            audit.check_csv(self.path, list(reversed(shared)), module)

    def test_response_order_numbers_only_game_responses(self):
        rows = audit.read(self.path)
        session = [r for r in rows if r['participant_id'] == 'PG3_004']
        game = [r for r in session if r['stage'] in ('contribution', 'punishment')]
        self.assertEqual([r['response_order'] for r in game], [str(i) for i in range(len(game))])
        self.assertTrue(all(r['response_order'] == '' for r in session if r not in game))
        module = audit.load(self.path.parent.parent)
        shared = [r['Field'] for r in audit.read(ROOT / 'CODEBOOK.csv')]
        next(r for r in rows if r['stage'] == 'comprehension')['response_order'] = '0'
        with tempfile.TemporaryDirectory() as folder:
            bad = Path(folder) / 'exp2.csv'
            with bad.open('w', encoding='utf-8', newline='') as stream:
                writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
                writer.writeheader(); writer.writerows(rows)
            with self.assertRaises(AssertionError):
                audit.check_csv(bad, shared, module)


if __name__ == '__main__':
    unittest.main()
