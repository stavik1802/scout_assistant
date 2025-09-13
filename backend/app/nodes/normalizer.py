# MVP: per-90 minute data making
from typing import Dict, Any

def _per90(val, minutes):
    if minutes is None or minutes <= 0 or val is None:
        return None
    return 90.0 * float(val) / float(minutes)

def normalizer(state: Dict[str, Any]) -> Dict[str, Any]:
    fr = state.get("features_raw", {}) or {}
    m = fr.get("minutes", 0)
    features = {
        "goals90": _per90(fr.get("goals"), m),
        "assists90": _per90(fr.get("assists"), m),
        "shots90": _per90(fr.get("shots"), m),
        "key_passes90": _per90(fr.get("key_passes"), m),
        "dribbles90": _per90(fr.get("dribbles"), m),
        "tackles90": _per90(fr.get("tackles"), m),
        "interceptions90": _per90(fr.get("interceptions"), m),
        "minutes": m,  # keep raw minutes
    }
    return {"features": features}
