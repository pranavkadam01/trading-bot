# Binance Futures Testnet CLI Trading Bot

A clean and reusable Python CLI application for placing MARKET and LIMIT orders on the Binance Futures Testnet (USDT-M).

## Setup Steps

1. **Clone the repository / Extract the zip** to your desired folder (`trading_bot/`).
2. **Install requirements**:
   We recommend running this inside a Python virtual environment.
   ```bash
   pip install -r requirements.txt
   ```
3. **Configure API Keys**:
   Open `bot/cli.py` in a text editor. Replace the `API_KEY` and `API_SECRET` placeholders (around line 12) with your valid Binance Futures Testnet API credentials.
   *(Note: The keys are currently added to your local `cli.py` file)*

## How to Run Examples

You must execute the bot as a Python module from the root `trading_bot` directory.
Make sure you `cd` into the project root first:
```bash
cd "d:\trading bot\trading_bot"
```

### 1. Place a MARKET Order (BUY)
```bash
python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### 2. Place a LIMIT Order (SELL)
```bash
python -m bot.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 65000
```

### 3. Check the Built-in Help Menu
To see all available CLI arguments and options, run:
```bash
python -m bot.cli --help
```

## Assumptions

- **Target Environment:** The application strictly interacts with the Binance Futures Testnet endpoints (`https://testnet.binancefuture.com/fapi/v1/order`).
- **Order Details:** Time-In-Force (TIF) for LIMIT orders is hardcoded to `GTC` (Good Till Canceled).
- **Core Dependencies Focus:** The application achieves Binance HMAC SHA256 signature functionality using core `hashlib`, `hmac`, and standard `requests` instead of heavy 3rd-party Binance wrappers. This showcases fundamental REST API architectural skills.
- **Logging Strategy:** API requests, response payloads, and exception traces are routed entirely into `bot.log` in the root directory. Terminal output focuses solely on providing the user with clean, human-readable summaries.
