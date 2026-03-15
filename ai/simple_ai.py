
from config import MIN_PROFIT_USD

def ai_filter(opps):

    results = []

    for o in opps:

        if o["profit"] >= MIN_PROFIT_USD and o["spread"] > 0.5:
            results.append(o)

    return results
