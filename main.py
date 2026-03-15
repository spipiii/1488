
import asyncio
from config import EXCHANGES, SYMBOL_LIMIT
from exchanges.manager import ExchangeManager
from scanner.universe import build_universe
from scanner.arbitrage import find_arbitrage
from filters.liquidity import liquidity_filter
from ai.simple_ai import ai_filter

async def main():
    manager = ExchangeManager(EXCHANGES)
    await manager.init()

    while True:
        try:
            books = await manager.fetch_orderbooks(limit=SYMBOL_LIMIT)
            universe = build_universe(books)
            opps = find_arbitrage(universe)
            opps = liquidity_filter(opps)
            opps = ai_filter(opps)

            for o in opps:
                print("SIGNAL:", o)

        except Exception as e:
            print("ERROR:", e)

        await asyncio.sleep(3)

if __name__ == "__main__":
    asyncio.run(main())
