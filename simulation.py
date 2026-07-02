"""Simulation runner for the multi-agent market."""

from market import ContinuousDoubleAuction
from agents import BaseAgent


def run_simulation(
    agents: list[BaseAgent],
    auction: ContinuousDoubleAuction,
    n_rounds: int = 100,
) -> list[dict]:
    """Execute *n_rounds* of trading and return the trade history.

    Each round:
      1. Every agent observes the market state and decides on an order.
      2. Orders are submitted to the auction.
      3. The auction matches compatible orders.

    Returns the complete trade history after all rounds.
    """
    raise NotImplementedError("TODO: implement run_simulation")
