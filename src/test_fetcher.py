# test_fetcher.py
from data_fetcher import get_active_markets

if __name__ == "__main__":
    markets = get_active_markets()
    print(f"Nombre de marchés actifs : {len(markets)}")
    for m in markets[:10]:
        print(f"→ {m['question']} | YES: {m['oneHourPriceChange']} | NO: {m['oneWeekPriceChange']}")
        