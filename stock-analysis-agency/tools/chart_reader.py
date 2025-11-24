import yfinance as yf
from datetime import datetime
from typing import List, Dict, Union, Any


def get_yahoo_chart_data(
    ticker: str,
    start_date: str,
    end_date: str,
    interval: str = "1d"
) -> dict[str, str | list[Any]]:
    """
    Fetches price data from Yahoo Finance for a given ticker, start_date, end_date, and interval.
    start_date and end_date must be different

    Args:
        ticker (str): Stock ticker symbol (e.g., 'AAPL').
        start_date (str): Start date (inclusive) in 'YYYY-MM-DD' format.
        end_date (str): End date (inclusive) in 'YYYY-MM-DD' format.
        interval (str): Data interval. Supported values: '1m', '2m', '5m', '15m', '30m', '60m', '90m', '1h',
                        '1d', '5d', '1wk', '1mo', '3mo'. Default is '1d'.
                        Note: Intraday intervals (ending with 'm' or 'h') have data availability limits (see yfinance docs).

    Returns:
        dict[str, str | list[Any]]: Dictionary with status and chart data points.
    """
    start_date = datetime.fromisoformat(start_date)
    end_date = datetime.fromisoformat(end_date)

    print(f"Getting historical data for {ticker} starting from {start_date} and ending {end_date} with interval {interval}")

    valid_intervals = [
        "1m", "2m", "5m", "15m", "30m", "60m", "90m", "1h", "1d", "5d", "1wk", "1mo", "3mo"
    ]
    if interval not in valid_intervals:
        raise ValueError(f"Invalid interval '{interval}'. Must be one of: {', '.join(valid_intervals)}")
    if isinstance(start_date, datetime):
        start_date = start_date.strftime('%Y-%m-%d')
    if isinstance(end_date, datetime):
        end_date = end_date.strftime('%Y-%m-%d')
    data = yf.download(ticker, start=start_date, end=end_date, interval=interval)
    results = []
    for date, row in data.iterrows():
        results.append({
            'date': date.strftime('%Y-%m-%d %H:%M:%S') if hasattr(date, 'strftime') else str(date),
            'open': float(row['Open']),
            'high': float(row['High']),
            'low': float(row['Low']),
            'close': float(row['Close']),
            'volume': int(row['Volume'])
        })
    return {"status": "success", "chart_data": results}


def get_yahoo_chart_data_period(
    ticker: str,
    period: str = "1mo",
    interval: str = "1d"
) -> dict[str, str | list[Any]]:
    """
    Fetches price data from Yahoo Finance for a given ticker, period, and interval.
    Period is the amount of days, months or years in the past.
    For example: period=1d means yesterday. Period=2d means yesterday and the day before yesterday.

    Args:
        ticker (str): Stock ticker symbol (e.g., 'AAPL').
        period (str): Data period (e.g., '1d', '5d', '1mo', '3mo', '6mo', '1y', '2y', '5y', '10y', 'ytd', 'max').
        interval (str): Data interval. Supported values: '1m', '2m', '5m', '15m', '30m', '60m', '90m', '1h',
                        '1d', '5d', '1wk', '1mo', '3mo'. Default is '1d'.

    Returns:
        dict[str, str | list[Any]]: Dictionary with status and chart data points.
    """
    valid_intervals = [
        "1m", "2m", "5m", "15m", "30m", "60m", "90m", "1h", "1d", "5d", "1wk", "1mo", "3mo"
    ]
    valid_periods = [
        "1d", "5d", "1mo", "3mo", "6mo", "1y", "2y", "5y", "10y", "ytd", "max"
    ]

    print(f"Getting historical data for {ticker} period: {period} with interval: {interval}")

    if interval not in valid_intervals:
        raise ValueError(f"Invalid interval '{interval}'. Must be one of: {', '.join(valid_intervals)}")
    if period not in valid_periods:
        raise ValueError(f"Invalid period '{period}'. Must be one of: {', '.join(valid_periods)}")
    data = yf.download(ticker, period=period, interval=interval)
    results = []
    for date, row in data.iterrows():
        results.append({
            'date': date.strftime('%Y-%m-%d %H:%M:%S') if hasattr(date, 'strftime') else str(date),
            'open': float(row['Open']),
            'high': float(row['High']),
            'low': float(row['Low']),
            'close': float(row['Close']),
            'volume': int(row['Volume'])
        })
    return {"status": "success", "chart_data": results}
