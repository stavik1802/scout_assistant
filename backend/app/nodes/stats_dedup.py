# MVP: simple dedupe by (domain, title). safe if sources missing
from typing import Dict, Any, List
from urllib.parse import urlparse

def _key(s: Dict[str, Any]) -> str:
    url = s.get("url", "")
    domain = urlparse(url).netloc or url
    title = (s.get("title") or "").strip().lower()
    return f"{domain}|{title}"

def source_deduper(state: Dict[str, Any]) -> Dict[str, Any]:
    uniq: List[Dict[str, Any]] = []
    seen = set()
    for s in state.get("sources", []):
        k = _key(s)
        if k in seen:
            continue
        seen.add(k)
        uniq.append(s)
    meta = state.get("meta", {})
    meta["source_count"] = len(uniq)
    return {"sources": uniq, "meta": meta}
