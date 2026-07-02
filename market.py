"""Continuous Double Auction market engine."""

import numpy as np


class Order:
    """A single buy or sell order."""

    def __init__(self, agent_id: str, side: str, price: float, quantity: int):
        self.agent_id = agent_id
        self.side = side          # "buy" or "sell"
        self.price = price
        self.quantity = quantity


class ContinuousDoubleAuction:
    """Order-book matching engine for a continuous double auction."""

    def __init__(self):
        self.buy_orders: list[Order] = []
        self.sell_orders: list[Order] = []
        self.trade_history: list[dict] = []

    def submit_order(self, order: Order) -> None:
        """Add an order to the book and attempt matching."""
        raise NotImplementedError("TODO: implement submit_order")

    def match_orders(self) -> list[dict]:
        """Match compatible buy/sell orders and record trades."""
        raise NotImplementedError("TODO: implement match_orders")

    def get_trade_history(self) -> list[dict]:
        """Return the full list of executed trades."""
        raise NotImplementedError("TODO: implement get_trade_history")
