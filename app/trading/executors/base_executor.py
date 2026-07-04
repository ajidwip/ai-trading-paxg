from abc import ABC, abstractmethod


class BaseExecutor(ABC):

    @abstractmethod
    def initialize(self):
        pass

    @abstractmethod
    def set_margin_type(self):
        pass

    @abstractmethod
    def set_leverage(self):
        pass

    @abstractmethod
    def can_trade(self):
        pass

    @abstractmethod
    def open_position(
        self,
        side,
        price=None
    ):
        pass

    @abstractmethod
    def close_position(
        self,
        side
    ):
        pass

    @abstractmethod
    def verify_order(
        self,
        side
    ):
        pass

    @abstractmethod
    def get_position(self):
        pass

    @abstractmethod
    def get_balance(self):
        pass

    @abstractmethod
    def get_current_price(self):
        pass

    @abstractmethod
    def get_unrealized_pnl(self):
        pass