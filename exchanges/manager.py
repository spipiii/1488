
import ccxt.async_support as ccxt
import asyncio

class ExchangeManager:

    def __init__(self, exchanges):
        self.exchange_ids = exchanges
        self.exchanges = []

    async def init(self):
        for ex in self.exchange_ids:
            e = getattr(ccxt, ex)()
            await e.load_markets()
            self.exchanges.append(e)

    async def fetch_orderbooks(self, limit=50):

        tasks = []
        results = []

        for ex in self.exchanges:
            symbols = [s for s in ex.symbols if "/USDT" in s][:limit]

            for s in symbols:
                tasks.append(self.fetch_book(ex, s))

        books = await asyncio.gather(*tasks, return_exceptions=True)

        for b in books:
            if isinstance(b, dict):
                results.append(b)

        return results

    async def fetch_book(self, ex, symbol):
        try:
            ob = await ex.fetch_order_book(symbol, 5)

            if not ob["bids"] or not ob["asks"]:
                return None

            return {
                "exchange": ex.id,
                "symbol": symbol,
                "bid": ob["bids"][0][0],
                "ask": ob["asks"][0][0],
                "volume": ob.get("quoteVolume", 0)
            }

        except:
            return None
