Binance Futures Trading Bot (Testnet)

Features:

Place MARKET and LIMIT orders
Supports BUY and SELL
CLI-based input using argparse
Structured code (client, orders, CLI separation)
Logging of requests, responses, and errors
Error handling with fallback simulated responses

Setup: 

Clone the repository

Install dependencies:
pip install -r requirements.txt

Create a .env file in the root directory:
APIKEY=your_api_key
SECRET=your_secret

Usage

Market Order:

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

Limit Order:

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 30000

Logging

All API requests, responses, and errors are logged in app.log.

Notes:

Uses Binance Futures Testnet
Due to Binance Testnet API access restrictions, real order execution may fail
Proper error handling ensures the application still runs and logs all activity

Assumptions:

User provides valid symbol, side, and quantity
LIMIT orders require price input
