import yfinance as yf


def get_paytm_stock():
    """Fetch Paytm (One97 Communications) stock data from NSE."""
    try:
        ticker = yf.Ticker("PAYTM.NS")
        info = ticker.info

        current_price = info.get("currentPrice") or info.get("regularMarketPrice")
        previous_close = info.get("previousClose") or info.get("regularMarketPreviousClose")

        change_pct = None
        if current_price and previous_close:
            change_pct = round((current_price - previous_close) / previous_close * 100, 2)

        return {
            "ticker": "PAYTM.NS",
            "company": "One97 Communications (Paytm)",
            "current_price_inr": current_price,
            "previous_close_inr": previous_close,
            "change_pct": change_pct,
            "day_high_inr": info.get("dayHigh"),
            "day_low_inr": info.get("dayLow"),
            "fifty_two_week_high_inr": info.get("fiftyTwoWeekHigh"),
            "fifty_two_week_low_inr": info.get("fiftyTwoWeekLow"),
            "market_cap_inr": info.get("marketCap"),
        }
    except Exception as e:
        return {"error": str(e)}
