#simple risk based on minutes threshold (add more later)
from typing import Dict, Any

def risk_assessor(state: Dict[str, Any]) -> Dict[str, Any]:
    fr = state.get("features_raw", {}) or {}
    minutes = fr.get("minutes") or 0
    if minutes < 600:
        risk, reasons = "High", ["Low minutes"]
    elif minutes < 1200:
        risk, reasons = "Medium", ["Limited minutes"]
    else:
        risk, reasons = "Low", []

    return {"risk": risk, "risk_reasons": reasons}
