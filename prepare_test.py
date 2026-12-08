import csv
import hashlib
from pathlib import Path
from collections import Counter

root = Path(__file__).resolve().parent
with (root / 'labels.csv').open(newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
test = [r for r in rows if r['split'] == 'test']
if not test:
    raise SystemExit('No test images collected; manifest not created.')
paths = [r['path'] for r in test]
if len(paths) != len(set(paths)):
    raise SystemExit('Duplicate test paths.')
for r in test:
    p = (root / r['path']).resolve()
    if not p.is_relative_to(root) or not p.is_file() or not r['specimen_id']:
        raise SystemExit('Missing image or specimen ID: ' + r['path'])
    if r['fruit_type'] == 'banana' and not r['bunch_id']:
        raise SystemExit('Missing banana bunch ID')
for key in ('specimen_id', 'bunch_id'):
    if {r[key] for r in test if r[key]} & {r[key] for r in rows if r['split'] != 'test' and r[key]}:
        raise SystemExit('Split overlap: ' + key)
manifest = root / 'test_set_files.txt'
digest = root / 'test_set_sha256.txt'
if manifest.exists() or digest.exists():
    raise SystemExit('Frozen files already exist.')
data = ('\n'.join(sorted(paths)) + '\n').encode('utf-8')
manifest.write_bytes(data)
digest.write_text(hashlib.sha256(data).hexdigest() + '\n', encoding='utf-8')
print(Counter(r['fruit_type'] for r in test))
print(digest.read_text())
