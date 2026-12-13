"""Factory for creating the agents shown in the AI Lab demo."""

from __future__ import annotations

from .simple_reflex import SimpleReflexAgent
from .uninformed_search import BFSAgent, DFSAgent
from .informed_search import GreedyAgent, AStarAgent
from .minimax import DepthLimitedMinimaxAgent, AlphaBetaAgent
from .logical import ForwardChainingAgent, BackwardChainingAgent

AGENT_NAMES = {
    "1": "Simple Reflex",
    "2": "BFS Search",
    "3": "DFS Search",
    "4": "Greedy Best-First",
    "5": "A* Search",
    "6": "Depth-Limited Minimax",
    "7": "Minimax + Alpha-Beta",
    "8": "Forward Chaining",
    "9": "Backward Chaining",
}


def create_agent(choice: str):
    """Create an agent from the numbered menu choice."""
    constructors = {
        "1": SimpleReflexAgent,
        "2": BFSAgent,
        "3": DFSAgent,
        "4": GreedyAgent,
        "5": AStarAgent,
        "6": lambda: DepthLimitedMinimaxAgent(depth=4),
        "7": lambda: AlphaBetaAgent(depth=6),
        "8": ForwardChainingAgent,
        "9": BackwardChainingAgent,
    }
    if choice not in constructors:
        raise ValueError("Unknown agent choice")
    return constructors[choice]()
