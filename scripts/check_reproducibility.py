"""Regenerate every study twice, run its source checks, and compare all output bytes.

Requires pypdf. Run from any directory; original_data is only read.
"""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.audit_shared_fields import audit


def hashes(paths):
    return {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(paths)}


def check():
    studies = sorted(p.parent for p in ROOT.glob('*/preprocess_data.py'))
    source_paths = [p for study in studies for p in (study / 'original_data').rglob('*') if p.is_file()]
    sources = hashes(source_paths)
    outputs = [p for study in studies for p in (study / 'processed_data').glob('*.csv')]
    outputs += [study / 'prompts.jsonl.zip' for study in studies]
    first = None
    source_checks = {}
    for attempt in range(2):
        for study in studies:
            result = subprocess.run([sys.executable, str(study / 'preprocess_data.py')], cwd=ROOT,
                                    capture_output=True, text=True, encoding='utf-8')
            if result.returncode:
                raise RuntimeError(f'{study.name}:\n{result.stdout}\n{result.stderr}')
            source_checks[study.name] = json.loads(result.stdout[result.stdout.index('\n{') + 1:])
            assert source_checks[study.name]['status'] == 'passed'
        current = hashes(outputs)
        if attempt == 0:
            first = current
        else:
            assert current == first, 'Regeneration changed CSV or ZIP bytes on the second run'
        assert hashes(source_paths) == sources, 'Regeneration modified original sources'
    return {'status': 'passed', 'regeneration_runs': 2, 'byte_identical_outputs': len(outputs),
            'output_sha256': first, 'unchanged_source_files': len(source_paths),
            'source_checks': source_checks, 'shared_audit': audit()}


if __name__ == '__main__':
    print(json.dumps(check(), indent=2))
