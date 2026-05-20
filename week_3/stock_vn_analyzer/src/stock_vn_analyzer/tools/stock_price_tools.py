import pandas_ta as ta

from crewai.tools import tool
from vnstock.api.quote import Quote

SOURCE = "VCI"

@tool("StockOHLCHistoryTool")
def fetch_historical_ohlc(ticker: str, start_date: str, end_date: str) -> str:
    """
    Fetches historical OHLC (Open, High, Low, Close) and volume data for a given stock ticker.

    Args:
        ticker (str): The stock ticker symbol (e.g., 'FPT', 'VNM').
        start_date (str): The start date for the data retrieval, usually in 'YYYY-MM-DD' format.
        end_date (str): The end date for the data retrieval, usually in 'YYYY-MM-DD' format.

    Returns:
        pandas.DataFrame: A DataFrame containing the daily stock price history with the following columns:
            - time (datetime/str): The date of the trading session.
            - open (float): The opening price.
            - high (float): The highest price during the session.
            - low (float): The lowest price during the session.
            - close (float): The closing price.
            - volume (int/float): The total trading volume for the day.
    """
    print(f"\n\n\n--- Đang lấy OHLCV cho mã: {ticker} from {start_date} to {end_date}---")
    q = Quote(symbol=ticker.upper(), source=SOURCE, random_agent=False, show_log=False)
    result = q.history(start=start_date, end=end_date, interval="1D")
    return result

@tool("StockIndicatorTool")
def fetch_stock_indicator(ticker: str, start_date: str, end_date: str) -> dict:
    """
        Fetches historical stock data and calculates key technical indicators for the latest trading session.

        This tool retrieves daily Open, High, Low, Close (OHLC) prices and Volume data,
        then computes Simple Moving Averages (SMA10, SMA20, SMA50), Relative Strength Index (RSI),
        and MACD. It returns a comprehensive technical report for the most recent trading day.

        Args:
            ticker (str): The stock ticker symbol to analyze (e.g., 'FPT', 'SSI').
            start_date (str): The start date for fetching historical data in 'YYYY-MM-DD' format.
            end_date (str): The end date for fetching historical data in 'YYYY-MM-DD' format.

        Returns:
            dict: A structured report containing the stock symbol, recent price action
                  (OHLC and volume), and momentum/trend indicators.
        """
    print(f"\n\n\n--- Đang lấy indicator cho mã: {ticker} from {start_date} to {end_date}---")
    q = Quote(symbol=ticker.upper(), source=SOURCE, random_agent=False, show_log=False)
    df = q.history(start=start_date, end=end_date, interval="1D")

    # MAs
    df.ta.sma(length=10, append=True)
    df.ta.sma(length=20, append=True)
    df.ta.sma(length=50, append=True)

    # RSI & MACD
    df.ta.rsi(length=14, append=True)
    df.ta.macd(fast=12, slow=26, signal=9, append=True)

    # Bollinger Bands
    df.ta.bbands(length=20, append=True)

    # 3. Trích xuất dữ liệu phiên mới nhất (dòng cuối cùng của DataFrame)
    latest = df.iloc[-1]

    # Định dạng dữ liệu trả về cho AI dễ đọc nhất
    report = {
        "symbol": ticker,
        "price_action": {
            "close": float(latest['close']),
            "open": float(latest['open']),
            "high": float(latest['high']),
            "low": float(latest['low']),
            "volume_current": int(latest['volume']),
            "volume_ma20": float(df['volume'].rolling(20).mean().iloc[-1])
        },
        "momentum_trend": {
            "ma10": float(latest['SMA_10']),
            "ma20": float(latest['SMA_20']),
            "ma50": float(latest['SMA_50']),
            "rsi_14": float(latest['RSI_14']),
            "macd": {
                "value": float(latest['MACD_12_26_9']),
                "signal": float(latest['MACDs_12_26_9']),
                "histogram": float(latest['MACDh_12_26_9'])
            }
        }
    }
    return report