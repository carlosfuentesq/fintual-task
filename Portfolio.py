from typing import List, Dict

class Stock:
    name: str
    price: float

    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def current_price(self) -> float:
        # retornar precio actual del stock
        return self.price

class Portfolio:
    stocks: Dict[Stock, float] # {stock: acciones}
    allocated_stocks: Dict[Stock, float] # {stock: porcentaje}

    def __init__(self, stocks: Dict[Stock, float], allocated_stocks: Dict[Stock, float]):
        self.stocks = stocks
        self.allocated_stocks = allocated_stocks
    
    def rebalance(self):
        # revisar campo stocks y rebalancear según allocated_stocks
        
        # valor total de las acciones del portfolio
        total_value = sum(shares * stock.current_price() for stock, shares in self.stocks.items())

        # variable para almacenar la acción a tomar para cada stock
        actions = {}

        for stock, allocation in self.allocated_stocks.items():
            # acciones actuales en el portfolio para el stock correspondiente
            current_shares = self.stocks.get(stock, 0) 

            # precio actual del stock
            stock_price = stock.current_price()

            # valor total de las acciones del portfolio para dicho stock
            current_value = stock_price * current_shares

            # valor objetivo que debe haber según la distribución en allocated_stocks
            target_value = allocation * total_value
            
            # diferencia entre el valor actual y el valor objetivo para el stock
            value_diff = target_value - current_value

            # dada esta diferencia, se calcula esta diferencia en terminos de acciones (shares)
            shares_diff = value_diff / stock_price

            # si el portfolio tiene menos acciones de las objetivo, se deben comprar shares_diff acciones
            if shares_diff > 0:
                actions[stock.name] = {
                    'action': 'buy',
                    'shares': shares_diff
                }
            # si tiene más de las objetivo, se deben vender abs(shares_diff) acciones
            elif shares_diff < 0:
                actions[stock.name] = {
                    'action': 'sell',
                    'shares': abs(shares_diff)
                }
            # si el portfolio ya tiene las acciones objetivo, no se hace nada
            else:
                continue

        # finalmente, se retornan las acciones a realizar para cada stock
        return actions

# Ejemplo simple para testear: supongamos 1000 USD invertidos en un ~60% en acciones de META y ~40% en APPL, 
# y queremos alcanzar 40% en META y 60% en APPL. Los precios de las acciones seran arbitrarios
appl = Stock('APPL', 40)
meta = Stock('META', 150)

portfolio_test = Portfolio({appl: 10, meta: 4}, {appl: 0.6, meta: 0.4})

print(portfolio_test.rebalance())


