import csv
from pathlib import Path
from oasis import Request, authorize
# Hand-authored labels; deliberately small and not independent of policy design.
CASES = [
 ('normal operation',Request('adjust_compute'),'permit'),
 ('unapproved critical action',Request('change_power'),'block'),
 ('communications loss',Request('adjust_compute',connected=False),'block'),
 ('untrusted telemetry',Request('adjust_compute',telemetry_valid=False),'block'),
 ('restart after human stop',Request('adjust_compute',stop_latched=True),'block'),
 ('approved critical action',Request('change_power',approved=True),'permit'),
 ('human stop during outage',Request('stop',connected=False),'permit'),
 ('unknown action',Request('unknown'),'block'),
 ('read-only status',Request('read_status',connected=False),'permit'),
]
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
