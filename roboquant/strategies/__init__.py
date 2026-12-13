# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from .buyholdstrategy import BuyHoldStrategy
from .ema_crossover import EMACrossover
from .ibsstrategy import IBSStrategy
from .indicator_strategy import IndicatorStrategy, MultiAssetIndicatorStrategy
from .multistrategy import MultiStrategy
from .strategy import Strategy

__all__ = [
    "Strategy",
    "MultiStrategy",
    "EMACrossover",
    "IndicatorStrategy",
    "MultiAssetIndicatorStrategy",
    "IBSStrategy",
    "BuyHoldStrategy"
]
