"""Original co-designed smoke test scenarios."""
from oasis import Request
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
