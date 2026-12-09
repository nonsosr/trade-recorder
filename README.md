# trade-recorder

## Goal
A crypto trade recorder in Python that pulls recent BTC/USD trades from Kraken’s public API, saves them to SQLite, and uses SQL to answer three questions: volume per hour, the ten largest trades, and buys versus sells.

## Status
- [x] fetch recent trades from Kraken
- [ ] clean each trade into typed values
- [ ] store in SQLite without duplicates
- [ ] poll continuously with backoff and logging
- [ ] answer the SQL questions

## Usage
```bash
# Create a virtual environment
python -m venv .venv

# Activate it
# Windows
.venv\Scripts\activate
# macOS and Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the fetcher (from the repo root)
python -m recorder.fetch
```

## Output
It prints the number of trades, the first trade and the last cursor.
Currently: 
```text
1000 ['60320.00000', '0.00082738', 1795705441.9677022, 'b', 'l', '', 118111999] 1795705603781163492
```