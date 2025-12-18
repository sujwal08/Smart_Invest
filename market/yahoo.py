"""
Stock Data Handler
Priority: Gemini AI → Yahoo Finance → Demo Data
"""
import yfinance as yf
from .gemini_ai import get_stock_price_gemini


# Demo data for when all APIs fail
DEMO_STOCKS = {
    'AAPL': {'name': 'Apple Inc.', 'price': 195.71, 'change': 2.34, 'prev_close': 193.37},
    'TSLA': {'name': 'Tesla, Inc.', 'price': 267.84, 'change': -5.12, 'prev_close': 272.96},
    'MSFT': {'name': 'Microsoft Corporation', 'price': 428.52, 'change': 3.87, 'prev_close': 424.65},
    'GOOGL': {'name': 'Alphabet Inc.', 'price': 175.28, 'change': 1.45, 'prev_close': 173.83},
    'AMZN': {'name': 'Amazon.com, Inc.', 'price': 215.39, 'change': -2.18, 'prev_close': 217.57},
    'META': {'name': 'Meta Platforms, Inc.', 'price': 638.25, 'change': 8.92, 'prev_close': 629.33},
    'NVDA': {'name': 'NVIDIA Corporation', 'price': 505.48, 'change': 12.34, 'prev_close': 493.14},
    'NFLX': {'name': 'Netflix, Inc.', 'price': 896.15, 'change': -4.56, 'prev_close': 900.71},
}


def get_demo_stock_price(symbol):
    """
    Return demo/mock data for common stocks
    Used as last resort fallback
    """
    if symbol.upper() not in DEMO_STOCKS:
        return None
    
    stock = DEMO_STOCKS[symbol.upper()]
    change_emoji = "📈" if stock['change'] >= 0 else "📉"
    change_pct = (stock['change'] / stock['prev_close']) * 100
    
    return f"""🌍 **{stock['name']} ({symbol.upper()})**
💡 *Demo Data - All APIs unavailable*

💵 **Price:** ${stock['price']:.2f} USD
{change_emoji} **Change:** ${stock['change']:+.2f} ({change_pct:+.2f}%)
📅 **Previous Close:** ${stock['prev_close']:.2f}

ℹ️ *Sample data for demonstration purposes.*"""


def get_yahoo_stock_price(symbol):
    """
    Try to get stock price from Yahoo Finance
    """
    try:
        ticker = yf.Ticker(symbol)
        info = ticker.fast_info
        current_price = info.get('last_price')
        
        if current_price is None or current_price == 0:
            return None
        
        try:
            full_info = ticker.info
            company_name = full_info.get('longName', symbol)
            currency = full_info.get('currency', 'USD')
            prev_close = full_info.get('previousClose', 0)
            
            if prev_close and prev_close > 0:
                change = current_price - prev_close
                change_pct = (change / prev_close) * 100
                change_emoji = "📈" if change >= 0 else "📉"
                
                return f"""🌍 **{company_name} ({symbol})**

💵 **Current Price:** ${current_price:.2f} {currency}
{change_emoji} **Change:** ${change:+.2f} ({change_pct:+.2f}%)
📅 **Previous Close:** ${prev_close:.2f}

📡 *Source: Yahoo Finance*"""
            else:
                return f"""🌍 **{company_name} ({symbol})**

💵 **Current Price:** ${current_price:.2f} {currency}

📡 *Source: Yahoo Finance*"""
        except:
            return f"""🌍 **{symbol}**

💵 **Current Price:** ${current_price:.2f}

📡 *Source: Yahoo Finance*"""
    except:
        return None


def get_global_stock_price(symbol):
    """
    Get current price for a global stock
    
    Priority:
    1. Gemini AI (most reliable with API key)
    2. Yahoo Finance (if available)
    3. Demo Data (last resort)
    
    Args:
        symbol (str): Stock symbol (e.g., 'AAPL', 'TSLA')
        
    Returns:
        str: Formatted response with stock price
    """
    
    # Priority 1: Try Gemini AI
    gemini_result = get_stock_price_gemini(symbol)
    if gemini_result:
        return gemini_result
    
    # Priority 2: Try Yahoo Finance
    yahoo_result = get_yahoo_stock_price(symbol)
    if yahoo_result:
        return yahoo_result
    
    # Priority 3: Try demo data
    demo_result = get_demo_stock_price(symbol)
    if demo_result:
        return demo_result
    
    # All methods failed
    return f"""❌ **Unable to fetch data for '{symbol}'**

This could be due to:
• Invalid ticker symbol
• API connectivity issues
• Stock not available in any data source

💡 **Try these popular stocks:**
• AAPL (Apple)
• TSLA (Tesla)
• MSFT (Microsoft)
• GOOGL (Google)

⚙️ **To enable Gemini AI:**
Add your API key in `market/gemini_ai.py`
Get free key: https://makersuite.google.com/app/apikey"""


# Keep the old function for backward compatibility
if __name__ == "__main__":
    print("Testing stock price fetching...")
    print(get_global_stock_price("AAPL"))


# Test function (optional - for debugging)
if __name__ == "__main__":
    print(get_global_stock_price("AAPL"))
    print("\n" + "="*50 + "\n")
    print(get_global_stock_price("TSLA"))
