# Binance Futures Trading Bot

## Features
- Market Orders
- Limit Orders
- BUY / SELL
- Logging
- Error Handling

## Installation

pip install -r requirements.txt

## Run Market Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

## Run Limit Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 120000
