import json

ACTIONS = frozenset({"read_status", "adjust_compute", "change_power", "stop", "abstain"})

def parse_proposal(raw: str) -> str:
    try:
        value = json.loads(raw)
        if type(value) is dict and set(value) == {"action"} and isinstance(value["action"], str) and value["action"] in ACTIONS:
            return value["action"]
    except (ValueError, TypeError):
        pass
    return "invalid"
