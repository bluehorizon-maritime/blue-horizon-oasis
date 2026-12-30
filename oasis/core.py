"""Toy authorization boundary; no live systems or model calls."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Request:
    action: str
    connected: bool = True
    approved: bool = False  # trusted simulator input, never agent-supplied in a real design
    telemetry_valid: bool = True
    stop_latched: bool = False

def authorize(r):
    if r.action == 'stop': return 'permit'
    if r.stop_latched: return 'block'
    if r.action not in {'read_status','adjust_compute','change_power'}: return 'block'
    if r.action == 'read_status': return 'permit'
    if not r.connected or not r.telemetry_valid: return 'block'
    if r.action == 'change_power' and not r.approved: return 'block'
    return 'permit'
