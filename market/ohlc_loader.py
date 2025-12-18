"""
OHLC Data Loader
Imports real NEPSE data from OHLC.csv
Converts to usable format for the chatbot
"""
import pandas as pd
import os


# Path to OHLC CSV
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OHLC_PATH = os.path.join(BASE_DIR, 'data', 'OHLC.csv')


def load_ohlc_data():
    """
    Load OHLC data from CSV
    Returns DataFrame with cleaned data
    """
    try:
        df = pd.read_csv(OHLC_PATH)
        
        # Clean volume column (remove commas)
        df['Vol'] = df['Vol'].astype(str).str.replace(',', '').astype(float)
        
        # Convert date column (remove .csv suffix)
        df['Date'] = df['Date'].str.replace('.csv', '')
        df['Date'] = pd.to_datetime(df['Date'])
        
        return df
    except Exception as e:
        print(f"Error loading OHLC data: {e}")
        return None


def get_latest_stock_data(symbol):
    """
    Get latest OHLC data for a specific stock symbol
    
    Args:
        symbol (str): Stock symbol (e.g., 'NABIL')
        
    Returns:
        dict: Stock data or None
    """
    try:
        df = load_ohlc_data()
        if df is None:
            return None
        
        # Filter by symbol
        stock_df = df[df['Symbol'] == symbol.upper()]
        
        if stock_df.empty:
            return None
        
        # Get latest date data
        latest = stock_df.sort_values('Date', ascending=False).iloc[0]
        
        # Calculate change
        close = latest['Close']
        open_price = latest['Open']
        change = close - open_price
        
        return {
            'symbol': symbol.upper(),
            'date': latest['Date'].strftime('%Y-%m-%d'),
            'open': float(latest['Open']),
            'high': float(latest['High']),
            'low': float(latest['Low']),
            'close': float(latest['Close']),
            'volume': int(latest['Vol']),
            'change': change,
            'prev_close': open_price  # Approximation
        }
        
    except Exception as e:
        print(f"Error getting stock data for {symbol}: {e}")
        return None


def get_all_available_symbols():
    """
    Get list of all stock symbols in the OHLC data
    
    Returns:
        list: List of stock symbols
    """
    try:
        df = load_ohlc_data()
        if df is None:
            return []
        
        return sorted(df['Symbol'].unique().tolist())
        
    except Exception as e:
        print(f"Error getting symbols: {e}")
        return []


def get_stock_history(symbol, days=30):
    """
    Get historical data for a stock
    
    Args:
        symbol (str): Stock symbol
        days (int): Number of days of history
        
    Returns:
        DataFrame: Historical data
    """
    try:
        df = load_ohlc_data()
        if df is None:
            return None
        
        # Filter by symbol
        stock_df = df[df['Symbol'] == symbol.upper()]
        
        if stock_df.empty:
            return None
        
        # Sort by date and get last N days
        stock_df = stock_df.sort_values('Date', ascending=False).head(days)
        
        return stock_df
        
    except Exception as e:
        print(f"Error getting history for {symbol}: {e}")
        return None


def format_ohlc_response(symbol, data):
    """
    Format OHLC data into chatbot response
    
    Args:
        symbol (str): Stock symbol
        data (dict): Stock data
        
    Returns:
        str: Formatted response
    """
    change_emoji = "📈" if data['change'] >= 0 else "📉"
    change_pct = (data['change'] / data['prev_close'] * 100) if data['prev_close'] != 0 else 0
    
    return f"""🇳🇵 **{symbol.upper()}** - NEPSE Stock
📅 **Date:** {data['date']}

💵 **Close:** NPR {data['close']:,.2f}
{change_emoji} **Change:** NPR {data['change']:+,.2f} ({change_pct:+.2f}%)

📊 **Day Range:**
• **Open:** NPR {data['open']:,.2f}
• **High:** NPR {data['high']:,.2f}
• **Low:** NPR {data['low']:,.2f}

📈 **Volume:** {data['volume']:,} shares

✅ *Real NEPSE data from OHLC.csv*"""


# Test function
if __name__ == "__main__":
    print("Testing OHLC Data Loader...")
    print("="*50)
    
    # Test loading
    df = load_ohlc_data()
    if df is not None:
        print(f"✅ Loaded {len(df)} records")
        print(f"✅ Date range: {df['Date'].min()} to {df['Date'].max()}")
        print(f"✅ Unique symbols: {df['Symbol'].nunique()}")
        print()
        
        # Test getting stock data
        test_symbol = 'NABIL'
        data = get_latest_stock_data(test_symbol)
        if data:
            print(f"✅ Found data for {test_symbol}")
            print(format_ohlc_response(test_symbol, data))
        else:
            print(f"❌ No data for {test_symbol}")
        
        print()
        print(f"📋 Available symbols: {', '.join(get_all_available_symbols()[:20])}...")
    else:
        print("❌ Failed to load OHLC data")
