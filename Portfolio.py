from typing import List, Dict

class Stock:
    name: str
    price: float

    def __init__(self, name: str, price: float):
        name = name
        price = price

    def current_price(self) -> float:
        # retornar precio actual del stock
        return self.price

class Portfolio:
    stocks: List[Stock]
    allocated_stocks: Dict[str, float] 

    def __init__(self, stocks: List[Stock], allocated_stocks: Dict[str, float]):
        stocks = stocks
        allocated_stocks = allocated_stocks
    
    def rebalance(self):
        # revisar campo stocks y rebalancear según allocated_stocks
        pass