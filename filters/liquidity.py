
from config import MIN_VOLUME_USD

def liquidity_filter(opps):

    filtered = []

    for o in opps:
        if o["volume"] >= MIN_VOLUME_USD:
            filtered.append(o)

    return filtered
