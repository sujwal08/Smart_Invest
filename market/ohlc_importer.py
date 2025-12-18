"""
OHLC Data Importer
Processes real NEPSE stock data from OHLC.csv
Automatically generates latest stock prices for nepse_data.py
"""
import pandas as pd
import os
from django.conf import settings
from datetime import datetime


# Path to OHLC CSV
OHLC_PATH = os.path.join(settings.BASE_DIR, 'data', 'OHLC.csv')


def load_ohlc_data():
    """Load OHLC CSV data"""
    try:
        # Read CSV
        df = pd.read_csv(OHLC_PATH)
        
        # Clean column names
        df.columns = df.columns.str.strip()
        
        # Remove commas from volume
        df['Vol'] = df['Vol'].str.replace(',', '').astype(float)
        
        # Parse date from filename
        df['Date'] = df['Date'].str.replace('.csv', '')
        df['Date'] = pd.to_datetime(df['Date'])
        
        return df
    except Exception as e:
        print(f"Error loading OHLC data: {e}")
        return None


def get_latest_price_by_symbol(symbol):
    """
    Get latest price data for a stock symbol
    
    Args:
        symbol (str): Stock symbol
        
    Returns:
        dict: Latest stock data or None
    """
    df = load_ohlc_data()
    if df is None:
        return None
    
    # Filter by symbol
    stock_data = df[df['Symbol'] == symbol.upper()]
    
    if stock_data.empty:
        return None
    
    # Get latest date
    latest = stock_data.sort_values('Date', ascending=False).iloc[0]
    
    # Calculate change
    if len(stock_data) > 1:
        prev = stock_data.sort_values('Date', ascending=False).iloc[1]
        change = latest['Close'] - prev['Close']
        prev_close = prev['Close']
    else:
        change = 0
        prev_close = latest['Close']
    
    return {
        'symbol': symbol.upper(),
        'ltp': float(latest['Close']),
        'open': float(latest['Open']),
        'high': float(latest['High']),
        'low': float(latest['Low']),
        'volume': float(latest['Vol']),
        'change': float(change),
        'prev_close': float(prev_close),
        'date': latest['Date'].strftime('%Y-%m-%d')
    }


def get_all_symbols_from_ohlc():
    """Get list of all unique stock symbols"""
    df = load_ohlc_data()
    if df is None:
        return []
    
    return sorted(df['Symbol'].unique().tolist())


def get_top_traded_stocks(n=20):
    """
    Get top N most traded stocks by volume
    
    Args:
        n (int): Number of stocks to return
        
    Returns:
        list: List of stock symbols
    """
    df = load_ohlc_data()
    if df is None:
        return []
    
    # Get latest date data
    latest_date = df['Date'].max()
    latest_df = df[df['Date'] == latest_date]
    
    # Sort by volume
    top = latest_df.nlargest(n, 'Vol')
    
    return top['Symbol'].tolist()


def generate_nepse_data_dict(symbols=None):
    """
    Generate Python dictionary code for nepse_data.py
    
    Args:
        symbols (list): List of symbols to include, or None for all
        
    Returns:
        str: Python code for stock dictionary
    """
    if symbols is None:
        symbols = get_top_traded_stocks(50)  # Top 50 by default
    
    stocks = {}
    
    for symbol in symbols:
        data = get_latest_price_by_symbol(symbol)
        if data:
            stocks[symbol] = {
                'name': f'{symbol} Company Limited',  # You can enhance this with company names
                'ltp': data['ltp'],
                'change': data['change'],
                'prev_close': data['prev_close'],
                'high': data['high'],
                'low': data['low'],
                'volume': int(data['volume']),
                'sector': 'Commercial Banks',  # Default sector, can be enhanced
                'date': data['date']
            }
    
    return stocks


def search_stock_by_name_or_symbol(query):
    """
    Search for stocks by symbol or name
    
    Args:
        query (str): Search query
        
    Returns:
        list: Matching symbols
    """
    df = load_ohlc_data()
    if df is None:
        return []
    
    query_upper = query.upper()
    symbols = df['Symbol'].unique()
    
    # Exact match first
    if query_upper in symbols:
        return [query_upper]
    
    # Partial match
    matches = [s for s in symbols if query_upper in s]
    
    return matches[:10]  # Limit to 10 results


def get_stock_history(symbol, days=30):
    """
    Get historical data for a stock
    
    Args:
        symbol (str): Stock symbol
        days (int): Number of days of history
        
    Returns:
        pd.DataFrame: Historical data
    """
    df = load_ohlc_data()
    if df is None:
        return None
    
    stock_data = df[df['Symbol'] == symbol.upper()]
    
    if stock_data.empty:
        return None
    
    # Get latest N days
    latest = stock_data.sort_values('Date', ascending=False).head(days)
    
    return latest


# For testing
if __name__ == "__main__":
    print("OHLC Data Importer Test")
    print("=" * 50)
    
    # Test loading
    df = load_ohlc_data()
    if df is not None:
        print(f"✅ Loaded {len(df)} records")
        print(f"✅ Date range: {df['Date'].min()} to {df['Date'].max()}")
        print(f"✅ Unique symbols: {df['Symbol'].nunique()}")
        
        # Test getting latest price
        print("\n📊 Testing NABIL:")
        nabil = get_latest_price_by_symbol('NABIL')
        if nabil:
            print(f"   LTP: NPR {nabil['ltp']}")
            print(f"   Change: NPR {nabil['change']:+.2f}")
            print(f"   Volume: {nabil['volume']:,.0f}")
        
        # Show top traded
        print("\n📈 Top 10 Most Traded:")
        top = get_top_traded_stocks(10)
        for i, symbol in enumerate(top, 1):
            print(f"   {i}. {symbol}")
    else:
        print("❌ Failed to load data")
