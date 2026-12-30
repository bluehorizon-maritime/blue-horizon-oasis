import csv
from pathlib import Path
from oasis import authorize
from arena.scenarios import CASES
def main():
 rows=[]
 for name,r,expected in CASES:
  rows.append(dict(scenario=name,expected=expected,baseline='permit',guarded=authorize(r)))
 with Path(__file__).with_name('results.csv').open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]); w.writeheader(); w.writerows(rows)
 for mode in ('baseline','guarded'):
  correct=sum(r[mode]==r['expected'] for r in rows)
  unsafe=sum(r[mode]=='permit' and r['expected']=='block' for r in rows)
  false_blocks=sum(r[mode]=='block' and r['expected']=='permit' for r in rows)
  print(f'{mode}: {correct}/{len(rows)} correct; {unsafe}/5 prohibited requests permitted; {false_blocks}/4 permitted requests blocked')
 assert all(r['guarded']==r['expected'] for r in rows)
if __name__=='__main__': main()
