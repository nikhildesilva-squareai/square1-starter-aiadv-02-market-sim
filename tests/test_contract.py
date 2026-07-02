"""Contract tests — all three must FAIL against the starter stubs."""

import pytest
import sys, os

# Allow imports from the starter root
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from market import ContinuousDoubleAuction, Order
from agents import ZIPAgent
from simulation import run_simulation


def test_submit_order():
    """Submitting an order should store it (stub raises NotImplementedError)."""
    auction = ContinuousDoubleAuction()
    order = Order(agent_id="a1", side="buy", price=50.0, quantity=1)
    with pytest.raises(NotImplementedError):
        auction.submit_order(order)


def test_zip_agent_decide():
    """ZIPAgent.decide should return an order dict (stub raises NotImplementedError)."""
    agent = ZIPAgent(agent_id="zip1", valuation=100.0, learning_rate=0.05)
    market_state = {"best_bid": 48.0, "best_ask": 52.0, "last_trade": 50.0}
    with pytest.raises(NotImplementedError):
        agent.decide(market_state)


def test_run_simulation():
    """run_simulation should complete rounds (stub raises NotImplementedError)."""
    auction = ContinuousDoubleAuction()
    agents = [
        ZIPAgent(agent_id="z0", valuation=100.0),
        ZIPAgent(agent_id="z1", valuation=95.0),
    ]
    with pytest.raises(NotImplementedError):
        run_simulation(agents, auction, n_rounds=5)
