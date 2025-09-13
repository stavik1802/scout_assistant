from typing import Dict, Any

def _scale(x, max_ref):
    if x is None:
        return None
    return max(0, min(100, 100 * (x / max_ref))) if max_ref > 0 else None

def _avg(xs):
    vals = [v for v in xs if v is not None]
    return sum(vals) / len(vals) if vals else None

ROLE_WEIGHTS = {
    "Striker":      {"attack": 0.50, "creativity": 0.20, "oop": 0.15, "retention": 0.15},
    "Winger":       {"attack": 0.40, "creativity": 0.30, "oop": 0.15, "retention": 0.15},
    "AttackingMid": {"attack": 0.25, "creativity": 0.40, "oop": 0.15, "retention": 0.20},
    "CentralMid":   {"attack": 0.20, "creativity": 0.30, "oop": 0.25, "retention": 0.25},
    "DefensiveMid": {"attack": 0.10, "creativity": 0.20, "oop": 0.45, "retention": 0.25},
    "FullBack":     {"attack": 0.20, "creativity": 0.25, "oop": 0.35, "retention": 0.20},
    "CenterBack":   {"attack": 0.05, "creativity": 0.10, "oop": 0.60, "retention": 0.25},
}

def quality_scorer(state: Dict[str, Any]) -> Dict[str, Any]:
    f = state.get("features", {}) or {}

    # --- sub-indices (0..100), None if no data ---
    idx_attack = _avg([
        _scale(f.get("goals90"), 0.7),
        _scale(f.get("shots90"), 5.0),
    ])
    idx_creativ = _avg([
        _scale(f.get("assists90"), 0.4),
        _scale(f.get("key_passes90"), 3.0),
    ])
    idx_oop = _avg([
        _scale(f.get("tackles90"), 3.0),
        _scale(f.get("interceptions90"), 2.0),
    ])
    idx_ret = _avg([
        _scale(f.get("dribbles90"), 4.0),
    ])

    # fallback to primary role if multi-role not present
    roles = state.get("roles") or [{"role": state.get("role", "CentralMid"), "score": 1.0}]

    blended = {"attack": 0.0, "creativity": 0.0, "oop": 0.0, "retention": 0.0}
    for r in roles:
        rname = r.get("role")
        prob = float(r.get("score", 0.0))
        w = ROLE_WEIGHTS.get(rname)
        if not w:
            continue
        for k in blended:
            blended[k] += prob * w[k]

    # renormalize
    total_w = sum(blended.values()) or 1.0
    for k in blended:
        blended[k] /= total_w

    # compute quality only from indices that exist
    parts = {
        "attack": idx_attack,
        "creativity": idx_creativ,
        "oop": idx_oop,
        "retention": idx_ret,
    }
    quality_num = 0.0
    quality_den = 0.0
    for k, v in parts.items():
        if v is not None:
            quality_num += blended[k] * v
            quality_den += blended[k]
    quality = quality_num / quality_den if quality_den > 0 else None

    indices = {
        "attack": round(idx_attack, 1) if idx_attack is not None else None,
        "creativity": round(idx_creativ, 1) if idx_creativ is not None else None,
        "oop": round(idx_oop, 1) if idx_oop is not None else None,
        "retention": round(idx_ret, 1) if idx_ret is not None else None,
        "quality": round(quality, 1) if quality is not None else None,
    }
    return {"indices": indices}
