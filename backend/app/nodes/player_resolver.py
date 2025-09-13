# MVP (mock): resolve player name to a simple profile + one source
from typing import Dict, Any

def player_resolver(state: Dict[str, Any]) -> Dict[str, Any]:
    q = state.get("query", {})
    name = q.get("player", "Unknown Player")
    profile = {
        "name": name,
        "team": "Good FC",
        "age": 20,
        "position": "CM",
        "profile_url": "https://example.com/player/" + name.replace(" ", "-").lower(),
    }
    sources = [{"type": "profile", "url": profile["profile_url"], "title": f"{name} profile"}]
    return {"player_profile": profile, "sources": sources}
