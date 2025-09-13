# Final aggregation; preserves None for missing metrics and adds simple missing_fields summary.

from typing import Dict, Any, Iterable
from time import time

def _missing_keys(d: Dict[str, Any], keys: Iterable[str]) -> list:
    if not isinstance(d, dict):
        return []
    miss = []
    for k in keys:
        if k not in d or d.get(k) is None:
            miss.append(k)
    return miss

def reporter(state: Dict[str, Any]) -> Dict[str, Any]:
    features = state.get("features", {}) or {}
    indices  = state.get("indices", {}) or {}

    out = {
        "query": state.get("query", {}),
        "player_profile": state.get("player_profile", {}),
        "features": {
            # keep explicit None for missing values
            "minutes": features.get("minutes"),
            "goals90": features.get("goals90"),
            "assists90": features.get("assists90"),
            "shots90": features.get("shots90"),
            "key_passes90": features.get("key_passes90"),
            "dribbles90": features.get("dribbles90"),
            "tackles90": features.get("tackles90"),
            "interceptions90": features.get("interceptions90"),
        },
        "indices": {
            "attack":    indices.get("attack"),
            "creativity":indices.get("creativity"),
            "oop":       indices.get("oop"),
            "retention": indices.get("retention"),
            "quality":   indices.get("quality"),
            # keep any extra fields your scorer may add later (e.g., fit/weights)
            **{k: v for k, v in indices.items() if k not in {"attack","creativity","oop","retention","quality"}}
        },

        # multi-role info (preserve None if absent)
        "role": state.get("role"),
        "role_confidence": state.get("role_confidence"),
        "roles": state.get("roles", []),
        "role_scores_raw": state.get("role_scores_raw", {}),

        "risk": state.get("risk"),
        "risk_reasons": state.get("risk_reasons", []),
        "sources": state.get("sources", []),

        "meta": state.get("meta", {}) or {},
    }

    # timestamp
    out["meta"]["created_at"] = out["meta"].get("created_at") or time()

    # quick summary of missing keys (optional)
    expected_feat = ["minutes","goals90","assists90","shots90","key_passes90","dribbles90","tackles90","interceptions90"]
    expected_idx  = ["attack","creativity","oop","retention","quality"]
    missing = {
        "features": _missing_keys(out["features"], expected_feat),
        "indices":  _missing_keys(out["indices"], expected_idx),
    }
    out["meta"]["missing_fields"] = missing

    return out
