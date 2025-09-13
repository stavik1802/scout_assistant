# backend/app/graph.py
from langgraph.graph import StateGraph, END
from .schemas import ScoutState


from .nodes.player_resolver import player_resolver
from .nodes.stats_fetcher import stats_fetcher
from .nodes.stats_dedup import source_deduper # fix name in node
from .nodes.normalizer import normalizer
from .nodes.role_classifier import role_classifier     
from .nodes.quality_scorer import quality_scorer       
from .nodes.risk_assess import risk_assessor #fix name in node
from .nodes.confidence_estimator import confidence_estimator
from .nodes.reporter import reporter                   


def build_graph():
    """
    Entry
      → PlayerResolver
      → StatsFetcher
      → SourceDeduper
      → Normalizer
      → RoleClassifier
      → QualityScorer
      → RiskAssessor
      → ConfidenceEstimator
      → Reporter
      → END
    """
    g = StateGraph(ScoutState)

    # Register nodes
    g.add_node("PlayerResolver", player_resolver)
    g.add_node("StatsFetcher", stats_fetcher)
    g.add_node("SourceDeduper", source_deduper)
    g.add_node("Normalizer", normalizer)
    g.add_node("RoleClassifier", role_classifier)
    g.add_node("QualityScorer", quality_scorer)
    g.add_node("RiskAssessor", risk_assessor)
    g.add_node("ConfidenceEstimator", confidence_estimator)
    g.add_node("Reporter", reporter)

    # Entry point
    g.set_entry_point("PlayerResolver")

    # Edges (execution order)
    g.add_edge("PlayerResolver", "StatsFetcher")
    g.add_edge("StatsFetcher", "SourceDeduper")
    g.add_edge("SourceDeduper", "Normalizer")
    g.add_edge("Normalizer", "RoleClassifier")
    g.add_edge("RoleClassifier", "QualityScorer")
    g.add_edge("QualityScorer", "RiskAssessor")
    g.add_edge("RiskAssessor", "ConfidenceEstimator")
    g.add_edge("ConfidenceEstimator", "Reporter")
    g.add_edge("Reporter", END)

    return g.compile()



graph = build_graph()
