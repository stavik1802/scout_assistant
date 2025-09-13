# backend/app/schemas.py
from typing import TypedDict, Optional, List, Dict, Any
from pydantic import BaseModel

# === API request ===
class ScoutReq(BaseModel):
    player: str
    target_role: Optional[str] = None   
    target_league: Optional[str] = None

# === LangGraph state ===
class ScoutState(TypedDict, total=False):
    # user query
    query: Dict[str, Any]

    # resolved player profile
    player_profile: Dict[str, Any]

    # raw features (before normalization)
    features_raw: Dict[str, Any]

    # normalized features (per-90)
    features: Dict[str, Any]

    # roles, multi-role support
    role: str                       # primary role
    role_confidence: float          # primary role probability
    roles: List[Dict[str, Any]]     # All roles with probabilities
    role_scores_raw: Dict[str, float]  # raw (for debugging/tuning)

    # indices and scoring
    indices: Dict[str, Any]

    # risk assessment
    risk: str
    risk_reasons: List[str]

    # sources collected 
    sources: List[Dict[str, Any]]

    # meta (confidence, timestamps, notes)
    meta: Dict[str, Any]
