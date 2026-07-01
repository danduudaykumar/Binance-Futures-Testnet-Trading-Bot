# Binance Futures Testnet Trading Bot

A command-line Python application that places **Market** and **Limit** orders on the **Binance USDT-M Futures Testnet**.

This project was developed as part of the Python Developer application task for Primetrade.ai.

---

## Features

- Place **MARKET** orders
- Place **LIMIT** orders
- Supports **BUY** and **SELL**
- Command Line Interface (CLI) using `argparse`
- Input validation
- API request/response logging
- Exception handling
- Modular project structure
- Uses Binance Futures Testnet

---

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── exceptions.py
│   ├── logging_config.py
│   ├── orders.py
│   └── validators.py
│
├── logs/
│   ├── market_order.log
│   └── limit_order.log
│
├── cli.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## Requirements

- Python 3.9+
- Binance Futures Testnet Account
- Binance Testnet API Key
- Binance Testnet API Secret

---

## Installation

### Clone the repository

```bash
git clone <your-github-repository-url>
cd trading_bot
```

### Create a virtual environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## Configuration

Create a `.env` file in the project root.

Example:

```env
BINANCE_API_KEY=YOUR_API_KEY
BINANCE_API_SECRET=YOUR_API_SECRET
```

You can copy the provided template.

```bash
cp .env.example .env
```

---

## Running the Application

### Place a MARKET Order

```bash
python cli.py \
--symbol BTCUSDT \
--side BUY \
--type MARKET \
--quantity 0.001
```

Example Output

```
========== ORDER ==========
Symbol : BTCUSDT
Side   : BUY
Type   : MARKET
Qty    : 0.001

SUCCESS

Order ID: 12345678
Status: FILLED
Executed Qty: 0.001
Avg Price: 63852.41
```

---

### Place a LIMIT Order

```bash
python cli.py \
--symbol BTCUSDT \
--side SELL \
--type LIMIT \
--quantity 0.001 \
--price 100000
```

Example Output

```
========== ORDER ==========
Symbol : BTCUSDT
Side   : SELL
Type   : LIMIT
Qty    : 0.001
Price  : 100000

SUCCESS

Order ID: 987654321
Status: NEW
Executed Qty: 0
Avg Price: 0
```

---

## Validation

The application validates:

- Order side (BUY / SELL)
- Order type (MARKET / LIMIT)
- Quantity > 0
- Price required for LIMIT orders
- Price > 0

Invalid inputs generate user-friendly error messages.

---

## Logging

All API interactions are logged.

The log file contains:

- API request
- API response
- Errors
- Exceptions
- Timestamp

Log location:

```
logs/trading.log
```

As requested in the assignment, the repository also includes log files generated from:

- One successful MARKET order
- One successful LIMIT order

---

## Error Handling

The application handles:

- Invalid user input
- Missing API credentials
- Binance API errors
- Network failures
- Unexpected exceptions

---

## Assumptions

- The Binance Futures Testnet account is active.
- API credentials are valid.
- The trading symbol exists on Binance Futures Testnet.
- The account has sufficient Testnet balance.
- LIMIT orders use `GTC` (Good Till Cancelled).

---

## Dependencies

- python-binance
- python-dotenv

Install using:

```bash
pip install -r requirements.txt
```

---# Binance Futures Testnet Trading Bot

A command-line Python application that places **Market** and **Limit** orders on the **Binance USDT-M Futures Testnet**.

This project was developed as part of the Python Developer application task for Primetrade.ai.

---

## Features

- Place **MARKET** orders
- Place **LIMIT** orders
- Supports **BUY** and **SELL**
- Command Line Interface (CLI) using `argparse`
- Input validation
- API request/response logging
- Exception handling
- Modular project structure
- Uses Binance Futures Testnet

---

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── exceptions.py
│   ├── logging_config.py
│   ├── orders.py
│   └── validators.py
│
├── logs/
│   ├── market_order.log
│   └── limit_order.log
│
├── cli.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## Requirements

- Python 3.9+
- Binance Futures Testnet Account
- Binance Testnet API Key
- Binance Testnet API Secret

---

## Installation

### Clone the repository

```bash
git clone <your-github-repository-url>
cd trading_bot
```

### Create a virtual environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## Configuration

Create a `.env` file in the project root.

Example:

```env
BINANCE_API_KEY=YOUR_API_KEY
BINANCE_API_SECRET=YOUR_API_SECRET
```

You can copy the provided template.

```bash
cp .env.example .env
```

---

## Running the Application

### Place a MARKET Order

```bash
python cli.py \
--symbol BTCUSDT \
--side BUY \
--type MARKET \
--quantity 0.001
```

Example Output

```
========== ORDER ==========
Symbol : BTCUSDT
Side   : BUY
Type   : MARKET
Qty    : 0.001

SUCCESS

Order ID: 12345678
Status: FILLED
Executed Qty: 0.001
Avg Price: 63852.41
```

---

### Place a LIMIT Order

```bash
python cli.py \
--symbol BTCUSDT \
--side SELL \
--type LIMIT \
--quantity 0.001 \
--price 100000
```

Example Output

```
========== ORDER ==========
Symbol : BTCUSDT
Side   : SELL
Type   : LIMIT
Qty    : 0.001
Price  : 100000

SUCCESS

Order ID: 987654321
Status: NEW
Executed Qty: 0
Avg Price: 0
```

---

## Validation

The application validates:

- Order side (BUY / SELL)
- Order type (MARKET / LIMIT)
- Quantity > 0
- Price required for LIMIT orders
- Price > 0

Invalid inputs generate user-friendly error messages.

---

## Logging

All API interactions are logged.

The log file contains:

- API request
- API response
- Errors
- Exceptions
- Timestamp

Log location:

```
logs/trading.log
```

As requested in the assignment, the repository also includes log files generated from:

- One successful MARKET order
- One successful LIMIT order

---

## Error Handling

The application handles:

- Invalid user input
- Missing API credentials
- Binance API errors
- Network failures
- Unexpected exceptions

---

## Assumptions

- The Binance Futures Testnet account is active.
- API credentials are valid.
- The trading symbol exists on Binance Futures Testnet.
- The account has sufficient Testnet balance.
- LIMIT orders use `GTC` (Good Till Cancelled).

---

## Dependencies

- python-binance
- python-dotenv

Install using:

```bash
pip install -r requirements.txt
```
