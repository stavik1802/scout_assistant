

from typing import Dict, Any
import math

ROLES = [
    "Striker",        # ST
    "Winger",         # LW/RW
    "AttackingMid",   # AM/10
    "CentralMid",     # CM/8
    "DefensiveMid",   # DM/6
    "FullBack",       # RB/LB
    "CenterBack",     # CB
]

CAPS = {
    "goals90":        0.7,  
    "assists90":      0.4,
    "shots90":        5.0,
    "key_passes90":   3.0,
    "dribbles90":     4.0,
    "tackles90":      3.0,
    "interceptions90":2.0,
}

def _get(f: Dict[str, Any], k: str) -> float:
    v = f.get(k)
    return float(v) if isinstance(v, (int, float)) else 0.0

def _scale(x: float, cap: float) -> float:
    if cap <= 0: return 0.0
    if x <= 0:   return 0.0
    return max(0.0, min(1.0, x / cap))

def _softmax(scores: Dict[str, float]) -> Dict[str, float]:
    if not scores:
        return {}
    m = max(scores.values())
    exps = {k: math.exp(v - m) for k, v in scores.items()}
    s = sum(exps.values()) or 1.0
    return {k: exps[k] / s for k in scores}

def role_classifier(state: Dict[str, Any]) -> Dict[str, Any]:
    f = state.get("features", {}) or {}

    # Scale features into [0..1]
    g   = _scale(_get(f, "goals90"),        CAPS["goals90"])
    a   = _scale(_get(f, "assists90"),      CAPS["assists90"])
    sh  = _scale(_get(f, "shots90"),        CAPS["shots90"])
    kp  = _scale(_get(f, "key_passes90"),   CAPS["key_passes90"])
    dr  = _scale(_get(f, "dribbles90"),     CAPS["dribbles90"])
    tk  = _scale(_get(f, "tackles90"),      CAPS["tackles90"])
    inter = _scale(_get(f, "interceptions90"), CAPS["interceptions90"])
    oop = 0.5 * tk + 0.5 * inter  # out-of-possession (going for getting the ball)

    scores = {
        "Striker":      0.45*g + 0.25*sh + 0.10*kp + 0.10*dr + 0.10*oop,
        "Winger":       0.30*dr + 0.25*kp + 0.20*g  + 0.10*a  + 0.15*oop,
        "AttackingMid": 0.30*kp + 0.25*a  + 0.20*dr + 0.15*g  + 0.10*oop,
        "CentralMid":   0.25*kp + 0.20*a  + 0.20*oop+ 0.20*dr + 0.15*g,
        "DefensiveMid": 0.45*oop+ 0.20*kp + 0.15*a  + 0.10*dr + 0.10*g,
        "FullBack":     0.35*oop+ 0.25*kp + 0.20*dr + 0.10*a  + 0.10*g,
        "CenterBack":   0.60*oop+ 0.15*kp + 0.10*g  + 0.10*a  + 0.05*dr,
    }

    # Convert to probabilities with softmax for multi-role output
    probs = _softmax(scores)

    # Primary role (argmax)
    primary_role = max(probs, key=probs.get) if probs else "CentralMid"
    primary_conf = round(probs.get(primary_role, 0.0), 3)

    # Build multi role list sorted by probability
    roles_ranked = sorted(
        [{"role": r, "score": round(probs[r], 3)} for r in ROLES],
        key=lambda x: x["score"],
        reverse=True
    )

    out = {
        "role": primary_role,
        "role_confidence": primary_conf,
        "roles": roles_ranked,              
        "role_scores_raw": {k: round(v, 3) for k, v in scores.items()},  
    }
    return out
