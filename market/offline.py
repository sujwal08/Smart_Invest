"""
Stock Data Handler - Hybrid Offline/Real Data
Priority: Real OHLC Data → Demo Data → Not Found
"""

from .nepse_data import get_stock_by_symbol as get_demo_stock, get_all_symbols as get_demo_symbols
from .ohlc_loader import get_latest_stock_data, get_all_available_symbols, format_ohlc_response


# Global stock data (demo/offline)
GLOBAL_STOCKS = {
    'AAPL': {'name': 'Apple Inc.', 'price': 195.71, 'change': 2.34, 'prev_close': 193.37, 'currency': 'USD'},
    'TSLA': {'name': 'Tesla, Inc.', 'price': 267.84, 'change': -5.12, 'prev_close': 272.96, 'currency': 'USD'},
    'MSFT': {'name': 'Microsoft Corporation', 'price': 428.52, 'change': 3.87, 'prev_close': 424.65, 'currency': 'USD'},
    'GOOGL': {'name': 'Alphabet Inc.', 'price': 175.28, 'change': 1.45, 'prev_close': 173.83, 'currency': 'USD'},
    'AMZN': {'name': 'Amazon.com, Inc.', 'price': 215.39, 'change': -2.18, 'prev_close': 217.57, 'currency': 'USD'},
    'META': {'name': 'Meta Platforms, Inc.', 'price': 638.25, 'change': 8.92, 'prev_close': 629.33, 'currency': 'USD'},
    'NVDA': {'name': 'NVIDIA Corporation', 'price': 505.48, 'change': 12.34, 'prev_close': 493.14, 'currency': 'USD'},
    'NFLX': {'name': 'Netflix, Inc.', 'price': 896.15, 'change': -4.56, 'prev_close': 900.71, 'currency': 'USD'},
}


def get_stock_price(symbol):
    """
    Get stock price
    Priority: Real OHLC data → Demo data → Global stocks → Error
    
    Args:
        symbol (str): Stock symbol
        
    Returns:
        str: Formatted stock information
    """
    symbol_upper = symbol.upper()
    
    # Priority 1: Try real OHLC data
    ohlc_data = get_latest_stock_data(symbol_upper)
    if ohlc_data:
        return format_ohlc_response(symbol_upper, ohlc_data)
    
    # Priority 2: Try demo NEPSE stocks
    demo_stock = get_demo_stock(symbol_upper)
    if demo_stock:
        return format_nepse_stock(symbol_upper, demo_stock)
    
    # Priority 3: Try global stocks
    if symbol_upper in GLOBAL_STOCKS:
        return format_global_stock(symbol_upper, GLOBAL_STOCKS[symbol_upper])
    
    # Not found
    return format_not_found_message(symbol_upper)


def format_nepse_stock(symbol, stock):
    """Format demo NEPSE stock data"""
    change_emoji = "📈" if stock['change'] >= 0 else "📉"
    change_pct = (stock['change'] / stock['prev_close']) * 100
    
    return f"""🇳🇵 **{stock['name']} ({symbol})**
💼 **Sector:** {stock['sector']}

💵 **LTP:** NPR {stock['ltp']:,.2f}
{change_emoji} **Change:** NPR {stock['change']:+,.2f} ({change_pct:+.2f}%)
📅 **Prev Close:** NPR {stock['prev_close']:,.2f}
💰 **High:** NPR {stock['high']:,.2f}
💸 **Low:** NPR {stock['low']:,.2f}
📊 **Volume:** {stock['volume']:,} shares

✅ *Demo data - Update in market/nepse_data.py*"""


def format_global_stock(symbol, stock):
    """Format global stock data"""
    change_emoji = "📈" if stock['change'] >= 0 else "📉"
    change_pct = (stock['change'] / stock['prev_close']) * 100
    
    return f"""🌍 **{stock['name']} ({symbol})**

💵 **Price:** ${stock['price']:.2f} {stock['currency']}
{change_emoji} **Change:** ${stock['change']:+.2f} ({change_pct:+.2f}%)
📅 **Prev Close:** ${stock['prev_close']:.2f}

✅ *Demo data*"""


def format_not_found_message(symbol):
    """Format error message"""
    # Get all available symbols (real + demo)
    ohlc_symbols = get_all_available_symbols()
    demo_symbols = get_demo_symbols()
    all_nepse = sorted(set(ohlc_symbols[:20] + demo_symbols[:10]))
    
    nepse_list = ', '.join(all_nepse[:15])
    global_list = ', '.join(list(GLOBAL_STOCKS.keys()))
    
    return f"""❌ **Stock '{symbol}' not found**

📋 **Available NEPSE Stocks:**
{nepse_list}... and more ({len(ohlc_symbols)} total in OHLC data)

🌍 **Available Global Stocks:**
{global_list}

💡 **Tips:**
• Check spelling
• Use stock symbols, not company names
• Type "list stocks" to see all available"""


def compare_stocks(stock1, stock2):
    """
    Compare two stocks
    """
    symbol1 = stock1.upper()
    symbol2 = stock2.upper()
    
    # Get both stocks (try OHLC first, then demo, then global)
    data1 = get_latest_stock_data(symbol1)
    if not data1:
        demo1 = get_demo_stock(symbol1)
        if demo1:
            data1 = {'ltp': demo1['ltp'], 'change': demo1['change'], 'type': 'demo'}
        elif symbol1 in GLOBAL_STOCKS:
            data1 = {'ltp': GLOBAL_STOCKS[symbol1]['price'], 'change': GLOBAL_STOCKS[symbol1]['change'], 'type': 'global'}
    else:
        data1['ltp'] = data1['close']
        data1['type'] = 'ohlc'
    
    data2 = get_latest_stock_data(symbol2)
    if not data2:
        demo2 = get_demo_stock(symbol2)
        if demo2:
            data2 = {'ltp': demo2['ltp'], 'change': demo2['change'], 'type': 'demo'}
        elif symbol2 in GLOBAL_STOCKS:
            data2 = {'ltp': GLOBAL_STOCKS[symbol2]['price'], 'change': GLOBAL_STOCKS[symbol2]['change'], 'type': 'global'}
    else:
        data2['ltp'] = data2['close']
        data2['type'] = 'ohlc'
    
    if not data1 or not data2:
        return f"❌ One or both stocks not found: {symbol1}, {symbol2}"
    
    # Format comparison
    price1_info = get_stock_price(symbol1)
    price2_info = get_stock_price(symbol2)
    
    comparison = f"📊 **Stock Comparison**\n\n{price1_info}\n\n---\n\n{price2_info}\n\n---\n\n"
    
    if data1['ltp'] > data2['ltp']:
        diff = data1['ltp'] - data2['ltp']
        pct = (diff / data2['ltp']) * 100
        comparison += f"✅ **{symbol1}** is higher by {diff:,.2f} ({pct:.2f}%)"
    elif data2['ltp'] > data1['ltp']:
        diff = data2['ltp'] - data1['ltp']
        pct = (diff / data1['ltp']) * 100
        comparison += f"✅ **{symbol2}** is higher by {diff:,.2f} ({pct:.2f}%)"
    else:
        comparison += "⚖️ Both stocks trading at the same price!"
    
    return comparison


# For compatibility
def get_global_stock_price(symbol):
    """Wrapper for backward compatibility"""
    return get_stock_price(symbol)
