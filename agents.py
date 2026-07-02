"""Trading agent implementations."""

import numpy as np


class BaseAgent:
    """Abstract base for all trading agents."""

    def __init__(self, agent_id: str, valuation: float):
        self.agent_id = agent_id
        self.valuation = valuation

    def decide(self, market_state: dict) -> dict | None:
        """Return an order dict or None (no action this round)."""
        raise NotImplementedError("TODO: implement decide")


class ZeroIntelligence(BaseAgent):
    """Zero-Intelligence trader: random price within budget."""

    def decide(self, market_state: dict) -> dict | None:
        raise NotImplementedError("TODO: implement ZeroIntelligence.decide")


class ZIPAgent(BaseAgent):
    """ZIP (Zero Intelligence Plus) trader with adaptive margin."""

    def __init__(self, agent_id: str, valuation: float, learning_rate: float = 0.1):
        super().__init__(agent_id, valuation)
        self.learning_rate = learning_rate
        self.margin = 0.05  # initial profit margin

    def decide(self, market_state: dict) -> dict | None:
        raise NotImplementedError("TODO: implement ZIPAgent.decide")

    def update_margin(self, trade_price: float) -> None:
        """Adjust profit margin based on observed trade price."""
        raise NotImplementedError("TODO: implement ZIPAgent.update_margin")
