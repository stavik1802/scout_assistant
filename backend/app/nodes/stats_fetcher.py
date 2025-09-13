# MVP : raw features later will be replaced with Tavily fetch
from typing import Dict, Any

def stats_fetcher(state: Dict[str, Any]) -> Dict[str, Any]:
    # dummy stats for testing the pipeline
    features_raw = {
        "minutes": 2000,
        "goals": 10,
        "assists": 6,
        "shots": 90,
        "key_passes": 40,
        "dribbles": 60,
        "tackles": 35,
        "interceptions": 20,
    }
    sources = state.get("sources", [])
    sources.append({"type": "stats", "url": "https://example.com/stats", "title": "Mock stats"})
    return {"features_raw": features_raw, "sources": sources}
