# Binance Futures Demo Trading Bot

## Overview

This project is a Python-based trading bot that places MARKET and LIMIT orders on Binance Futures Demo Trading.

The application supports:

* BUY and SELL orders
* MARKET and LIMIT order types
* CLI-based input using argparse
* Input validation
* Logging of API requests and responses
* Exception handling for invalid input and API failures

## Project Structure

```text
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
│   └── trading.log
│
├── cli.py
├── .env
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd trading_bot
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Create a .env File

```env
BINANCE_API_KEY=your_api_key
BINANCE_SECRET_KEY=your_secret_key
```

## Usage

### Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Limit Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 200000
```

## Features

* Binance Futures API integration
* MARKET order placement
* LIMIT order placement
* BUY and SELL support
* CLI-based execution
* Logging to file
* Input validation
* Error handling

## Bonus Feature Implemented

### Enhanced CLI User Experience

The application includes an enhanced command-line interface with:

* Structured and readable order request summaries
* Structured order response display
* User-friendly validation messages
* Success indicators for submitted orders
* Clear error messages for failed operations
* Improved command-line readability and usability

Example Output:

```text
========================================
ORDER REQUEST
========================================
Symbol   : BTCUSDT
Side     : BUY
Type     : MARKET
Quantity : 0.001

✅ Order submitted successfully!

========================================
ORDER RESPONSE
========================================
Order ID      : 14484252042
Symbol        : BTCUSDT
Type          : MARKET
Side          : BUY
Status        : NEW
Executed Qty  : 0.0000
Price         : 0.00
Average Price : N/A
```

## Assumptions

* User has valid Binance Demo Trading API credentials.
* Futures trading permissions are enabled.
* API credentials are stored securely in a `.env` file.
* Binance Demo Futures API endpoint is used for testing.

## Logs

All API requests, responses, and errors are stored in:

```text
logs/trading.log
```

## Error Handling

The application handles:

* Invalid order sides
* Invalid order types
* Invalid quantities
* Missing LIMIT order price
* Binance API exceptions
* Network-related failures
* Authentication errors

```
```
