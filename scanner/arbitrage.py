
from config import MIN_SPREAD, TRADE_SIZE_USD, TAKER_FEE

def find_arbitrage(universe):

    opportunities = []

    for symbol, markets in universe.items():

        for buy in markets:
            for sell in markets:

                if buy["exchange"] == sell["exchange"]:
                    continue

                buy_price = buy["ask"]
                sell_price = sell["bid"]

                spread = (sell_price - buy_price) / buy_price * 100

                if spread < MIN_SPREAD:
                    continue

                gross = TRADE_SIZE_USD * (spread / 100)
                fees = TRADE_SIZE_USD * TAKER_FEE * 2
                profit = gross - fees

                opportunities.append({
                    "symbol": symbol,
                    "buy_exchange": buy["exchange"],
                    "sell_exchange": sell["exchange"],
                    "buy_price": buy_price,
                    "sell_price": sell_price,
                    "spread": round(spread,3),
                    "profit": round(profit,2),
                    "volume": buy["volume"]
                })

    opportunities.sort(key=lambda x: x["spread"], reverse=True)

    return opportunities
