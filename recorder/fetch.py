"""Fetch recent public trades from Kraken's REST API"""
import requests

from recorder.config import PAIR, TRADES_ENDPOINT


def fetch_trades(pair):
    """Fetch and returns trades and the last cursor.
    
    Raise HTTP error, or a ValueError if error list isn't empty.
    """
    params = {"pair": pair}
    r = requests.get(TRADES_ENDPOINT, params=params, timeout=15)
    r.raise_for_status()
    
    data = r.json()
    if data['error']:
        raise ValueError(f"Error list isn't empty. It has {data['error']} in it!")

    # pull out the trades and cursor for next request
    trades = data['result'][pair]
    last = data['result']['last']
        
    return trades, last


# call the function, print how many trades came back, print the first one
if __name__ == "__main__":
    trades, last = fetch_trades(PAIR)
    print(len(trades), trades[0], last)