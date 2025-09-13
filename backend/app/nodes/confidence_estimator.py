# confidence from number of unique sources and amount of non-null features
from typing import Dict, Any

def confidence_estimator(state: Dict[str, Any]) -> Dict[str, Any]:
    sources = state.get("sources", [])
    src_count = len(sources)

    f = state.get("features", {}) or {}
    non_null = sum(1 for v in f.values() if v not in (None, 0))
    total_keys = max(len(f), 1)
    data_ratio = non_null / total_keys

    # very simple formula
    conf = min(1.0, 0.2 * src_count + 0.6 * data_ratio)

    meta = state.get("meta", {})
    meta.update({"confidence": round(conf, 2), "source_count": src_count})
    return {"meta": meta}
