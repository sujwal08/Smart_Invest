"""
NEPSE CSV Handler
Reads and processes NEPSE index data from local CSV file
Plus demo data for popular NEPSE stocks
"""
import pandas as pd
import os
from django.conf import settings


# Path to CSV file
CSV_PATH = os.path.join(settings.BASE_DIR, 'data', 'nepse.csv')

# Demo data for popular NEPSE stocks (as of Dec 2024)
# This is sample data - in production you'd have a real NEPSE stock CSV
NEPSE_STOCKS = {
    'NABIL': {'name': 'Nabil Bank Limited', 'ltp': 685.00, 'change': 5.00, 'prev_close': 680.00, 'high': 690.00, 'low': 678.00},
    'NICA': {'name': 'NIC Asia Bank Limited', 'ltp': 745.00, 'change': -8.00, 'prev_close': 753.00, 'high': 755.00, 'low': 742.00},
    'EBL': {'name': 'Everest Bank Limited', 'ltp': 590.00, 'change': 3.50, 'prev_close': 586.50, 'high': 595.00, 'low': 588.00},
    'ADBL': {'name': 'Agricultural Development Bank Ltd', 'ltp': 345.00, 'change': -2.00, 'prev_close': 347.00, 'high': 348.00, 'low': 343.00},
    'BOKL': {'name': 'BOK Finance Ltd', 'ltp': 280.00, 'change': 1.50, 'prev_close': 278.50, 'high': 282.00, 'low': 278.00},
    'NIL': {'name': 'Nepal Insurance Company Ltd', 'ltp': 820.00, 'change': 12.00, 'prev_close': 808.00, 'high': 825.00, 'low': 815.00},
    'NLIC': {'name': 'Nepal Life Insurance Co. Ltd.', 'ltp': 1250.00, 'change': -15.00, 'prev_close': 1265.00, 'high': 1270.00, 'low': 1245.00},
    'HIDCL': {'name': 'Hydroelectricity Investment and Development Company Limited', 'ltp': 315.00, 'change': 4.00, 'prev_close': 311.00, 'high': 318.00, 'low': 313.00},
    'CHCL': {'name': 'Chilime Hydropower Company Limited', 'ltp': 485.00, 'change': -3.50, 'prev_close': 488.50, 'high': 490.00, 'low': 483.00},
    'UPPER': {'name': 'Upper Tamakoshi Hydropower Ltd', 'ltp': 425.00, 'change': 6.00, 'prev_close': 419.00, 'high': 428.00, 'low': 422.00},
    'NHPC': {'name': 'National Hydropower Company Limited', 'ltp': 380.00, 'change': 2.50, 'prev_close': 377.50, 'high': 383.00, 'low': 378.00},
    'SBL': {'name': 'Sanima Bank Limited', 'ltp': 325.00, 'change': -1.00, 'prev_close': 326.00, 'high': 328.00, 'low': 323.00},
    'GBIME': {'name': 'Global IME Bank Limited', 'ltp': 315.00, 'change': 2.00, 'prev_close': 313.00, 'high': 317.00, 'low': 314.00},
    'CZBIL': {'name': 'Citizen Bank International Limited', 'ltp': 265.00, 'change': -0.50, 'prev_close': 265.50, 'high': 267.00, 'low': 264.00},
    'PRVU': {'name': 'Prabhu Bank Limited', 'ltp': 295.00, 'change': 1.50, 'prev_close': 293.50, 'high': 297.00, 'low': 294.00},
}


def load_nepse_data():
    """
    Load NEPSE data from CSV file
    Returns pandas DataFrame or None if error
    """
    try:
        # Load CSV
        df = pd.read_csv(CSV_PATH)
        
        # Clean column names (remove extra spaces, make lowercase)
        df.columns = df.columns.str.strip().str.lower()
        
        # Clean numeric columns that have commas (like "2,046.62")
        numeric_cols = ['open', 'high', 'low', 'close', 'change', 'pct_change', 'turnover']
        for col in numeric_cols:
            if col in df.columns:
                # Remove commas and convert to float
                df[col] = df[col].astype(str).str.replace(',', '').astype(float)
        
        # Convert date to datetime
        if 'date' in df.columns:
            df['date'] = pd.to_datetime(df['date'])
        
        return df
    except Exception as e:
        print(f"Error loading NEPSE data: {e}")
        return None


def get_nepse_price(symbol):
    """
    Get price for NEPSE stock or index
    
    Args:
        symbol (str): Stock symbol (e.g., NABIL, NICA, or NEPSE/INDEX)
        
    Returns:
        str: Formatted response or None if not found
    """
    symbol_upper = symbol.upper()
    
    # Check if asking for NEPSE index
    if symbol_upper in ['NEPSE', 'INDEX', 'NEPSEINDEX']:
        try:
            df = load_nepse_data()
            if df is None or df.empty:
                return "❌ Error loading NEPSE index data"
            
            # Get most recent data (first row after loading)
            latest = df.iloc[0]
            
            close_price = latest['close']
            change = latest['change']
            pct_change = latest['pct_change']
            date = latest['date'].strftime('%Y-%m-%d')
            
            change_emoji = "📈" if change >= 0 else "📉"
            
            response = f"""🇳🇵 **NEPSE Index**

📊 **Current Value:** {close_price:,.2f}
{change_emoji} **Change:** {change:+,.2f} ({pct_change:+.2f}%)
📅 **Date:** {date}
💰 **High:** {latest['high']:,.2f}
💸 **Low:** {latest['low']:,.2f}"""
            
            return response
            
        except Exception as e:
            return f"❌ Error fetching NEPSE index data: {str(e)}"
    
    # Check if it's an individual NEPSE stock
    if symbol_upper in NEPSE_STOCKS:
        stock = NEPSE_STOCKS[symbol_upper]
        change_emoji = "📈" if stock['change'] >= 0 else "📉"
        change_pct = (stock['change'] / stock['prev_close']) * 100
        
        response = f"""🇳🇵 **{stock['name']} ({symbol_upper})**
💡 *Demo Data - NEPSE Stock*

💵 **LTP (Last Traded Price):** NPR {stock['ltp']:,.2f}
{change_emoji} **Change:** NPR {stock['change']:+,.2f} ({change_pct:+.2f}%)
📅 **Previous Close:** NPR {stock['prev_close']:,.2f}
💰 **High:** NPR {stock['high']:,.2f}
💸 **Low:** NPR {stock['low']:,.2f}

ℹ️ *Note: Sample data for popular NEPSE stocks. For real-time NEPSE data, integrate with NEPSE API or live data feed.*"""
        
        return response
    
    # Symbol not found
    return None


def get_nepse_summary():
    """
    Get summary statistics for NEPSE
    
    Returns:
        str: Formatted summary
    """
    try:
        df = load_nepse_data()
        if df is None or df.empty:
            return "❌ Error loading NEPSE data"
        
        # Get latest data
        latest = df.iloc[0]
        
        # Calculate some statistics
        total_records = len(df)
        date_range_start = df['date'].min().strftime('%Y-%m-%d')
        date_range_end = df['date'].max().strftime('%Y-%m-%d')
        
        # Latest values
        current_value = latest['close']
        current_change = latest['change']
        current_pct_change = latest['pct_change']
        
        # Find highest and lowest in the dataset
        highest_close = df['close'].max()
        highest_date = df[df['close'] == highest_close]['date'].iloc[0].strftime('%Y-%m-%d')
        
        lowest_close = df['close'].min()
        lowest_date = df[df['close'] == lowest_close]['date'].iloc[0].strftime('%Y-%m-%d')
        
        # Calculate average
        avg_close = df['close'].mean()
        
        change_emoji = "📈" if current_change >= 0 else "📉"
        
        response = f"""🇳🇵 **NEPSE Market Summary**

**📊 Current Status**
• Index Value: {current_value:,.2f}
• Change: {change_emoji} {current_change:+,.2f} ({current_pct_change:+.2f}%)
• Latest Date: {latest['date'].strftime('%Y-%m-%d')}

**📈 Historical Data**
• Data Period: {date_range_start} to {date_range_end}
• Total Trading Days: {total_records:,}
• Average Index: {avg_close:,.2f}

**🏆 Records**
• All-time High: {highest_close:,.2f} (on {highest_date})
• All-time Low: {lowest_close:,.2f} (on {lowest_date})

**💡 Tip:** This is the NEPSE Index data. For individual stock queries, the system currently only supports the main NEPSE index."""
        
        return response
        
    except Exception as e:
        return f"❌ Error generating NEPSE summary: {str(e)}"


def compare_nepse_stocks(stock1, stock2):
    """
    Compare two NEPSE stocks
    
    Args:
        stock1 (str): First stock symbol
        stock2 (str): Second stock symbol
        
    Returns:
        str: Comparison result or None if not applicable
    """
    stock1_upper = stock1.upper()
    stock2_upper = stock2.upper()
    
    # Check if both are NEPSE stocks
    if stock1_upper in NEPSE_STOCKS and stock2_upper in NEPSE_STOCKS:
        s1 = NEPSE_STOCKS[stock1_upper]
        s2 = NEPSE_STOCKS[stock2_upper]
        
        # Format individual stock info
        change1_emoji = "📈" if s1['change'] >= 0 else "📉"
        change1_pct = (s1['change'] / s1['prev_close']) * 100
        
        change2_emoji = "📈" if s2['change'] >= 0 else "📉"
        change2_pct = (s2['change'] / s2['prev_close']) * 100
        
        stock1_info = f"""🇳🇵 **{s1['name']} ({stock1_upper})**
💵 **LTP:** NPR {s1['ltp']:,.2f}
{change1_emoji} **Change:** NPR {s1['change']:+,.2f} ({change1_pct:+.2f}%)"""
        
        stock2_info = f"""🇳🇵 **{s2['name']} ({stock2_upper})**
💵 **LTP:** NPR {s2['ltp']:,.2f}
{change2_emoji} **Change:** NPR {s2['change']:+,.2f} ({change2_pct:+.2f}%)"""
        
        # Comparison
        comparison = f"📊 **NEPSE Stock Comparison**\n\n{stock1_info}\n\n---\n\n{stock2_info}\n\n---\n\n"
        
        if s1['ltp'] > s2['ltp']:
            difference = s1['ltp'] - s2['ltp']
            pct_diff = (difference / s2['ltp']) * 100
            comparison += f"✅ **{stock1_upper}** is higher by NPR {difference:,.2f} ({pct_diff:.2f}%)"
        elif s2['ltp'] > s1['ltp']:
            difference = s2['ltp'] - s1['ltp']
            pct_diff = (difference / s1['ltp']) * 100
            comparison += f"✅ **{stock2_upper}** is higher by NPR {difference:,.2f} ({pct_diff:.2f}%)"
        else:
            comparison += "⚖️ Both stocks are trading at the same price!"
        
        return comparison
    
    # Check if both are NEPSE index queries
    nepse_symbols = ['NEPSE', 'INDEX', 'NEPSEINDEX']
    
    if stock1_upper in nepse_symbols and stock2_upper in nepse_symbols:
        return "💡 You're comparing NEPSE index with itself! Try comparing different NEPSE stocks like 'Compare NABIL vs NICA'."
    
    # If one or both are not NEPSE, return None (will try global comparison)
    if stock1_upper not in NEPSE_STOCKS and stock2_upper not in NEPSE_STOCKS:
        return None
    
    # Mixed comparison (one NEPSE, one other)
    return "💡 Can't compare NEPSE stocks with global stocks. Try:\n• Two NEPSE stocks: 'Compare NABIL vs NICA'\n• Two global stocks: 'Compare AAPL vs TSLA'"


# Test function (optional - for debugging)
if __name__ == "__main__":
    print(get_nepse_price("NEPSE"))
    print("\n" + "="*50 + "\n")
    print(get_nepse_summary())
