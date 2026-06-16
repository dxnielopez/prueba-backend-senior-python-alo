from .card_strategy import CardStrategy
from .phone_strategy import PhoneStrategy
from .twist_strategy import TwistStrategy

class StrategyFactory:
    strategies = {
        "PHONE": PhoneStrategy(),
        "TWIST": TwistStrategy(),
        "CARD": CardStrategy(),
    }

    @classmethod
    def get_strategy(
        cls,
        product
    ):
        return cls.strategies[product]