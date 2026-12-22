"""Refresh the editor-assigned work list from saved responses and releases."""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCANS = (49, 50, 52, 54, 55, 56, 60, 75, 76, 105, 103, 38, 47, 48, 58, 59, 64, 69, 70, 81, 91, 92, 93, 94, 95, 96, 97, 98, 100, 107)
LATER = {204: 'f90934ac', 202: 'bea5f9db', 201: 'ee50d347', 205: 'cee53492', 206: '284b5391', 199: 'f3b2720a', 193: 'd37efa68', 198: 'd37efa68', 197: 'c9a3636e', 195: '64e8cef7', 196: 'df6485aa'}

if __name__ == '__main__':
    visual = HERE.parent/'visual'
    batches = json.loads((visual/'batches.json').read_text())
    with (HERE/'assignments.csv').open('w', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(['scan','draft_commit','reference_sheets','response','editor_check','released'])
        for n in (*SCANS, *LATER):
            stem = f'{n:03}-verify-medium'
            saved = all((HERE/'returned'/f'{stem}.{ext}').exists() for ext in ('txt','views','json'))
            check = (visual/'checks'/f'{n:03}.md').exists()
            writer.writerow([f'{n:03}',LATER.get(n,'8d84ba29'),0 if n in (193,195,196,197,198,199,205) else 4 if n in (49,50,52) else 9,
                             f'returned/{stem}.txt' if saved else 'pending',
                             'saved' if check else 'pending',
                             'yes' if batches.get(str(n),{}).get('verified') else 'no'])
