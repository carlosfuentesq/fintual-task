from typing import List, Dict

class Stock:
    def current_price(self) -> float:
        # retornar precio actual del stock
        pass

class Portfolio:
    stocks: List[Stock] = [] 
    allocated_stocks: Dict[str, int] = {}
    
    def rebalance(self):
        # revisar campo stocks y rebalancear según allocated_stocks
        pass