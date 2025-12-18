"""
NLP Module - Natural Language Processing for chat messages
Hybrid System: Offline data + Optional Groq AI enhancement
"""
import re
from market.offline import get_stock_price, compare_stocks
from market.nepse_csv import get_nepse_summary
from market.nepse_data import get_all_symbols, get_all_sectors, get_stock_by_symbol
from market.groq_chat import (
    get_groq_chat_response, 
    enhance_with_groq,
    get_market_insight_groq,
    initialize_groq
)


# Check if Groq is available
GROQ_ENABLED = initialize_groq()


def process_message(message):
    """
    Main function to process user messages
    Hybrid: Offline data + Optional Groq AI for conversation
    
    Args:
        message (str): The user's message
        
    Returns:
        str: Bot's response
    """
    # Convert to lowercase for easier matching
    msg_lower = message.lower().strip()
    
    # Intent 1: NEPSE Summary
    if 'nepse summary' in msg_lower or 'nepse index' in msg_lower or 'market summary' in msg_lower:
        return get_nepse_summary()
    
    # Intent 2: List all stocks
    if 'list stocks' in msg_lower or 'available stocks' in msg_lower or 'show stocks' in msg_lower:
        return list_all_stocks()
    
    # Intent 3: Compare two stocks
    compare_pattern = r'compare\s+(\w+)\s+(?:vs|and|with)\s+(\w+)'
    compare_match = re.search(compare_pattern, msg_lower)
    
    if compare_match:
        stock1 = compare_match.group(1).upper()
        stock2 = compare_match.group(2).upper()
        return compare_stocks(stock1, stock2)
    
    # Intent 4: Price query
    price_patterns = [
        r'price\s+of\s+(\w+)',
        r'(\w+)\s+price',
        r'(\w+)\s+share',
        r'how\s+much\s+is\s+(\w+)',
        r'what\s+is\s+(\w+)\s+trading',
    ]
    
    for pattern in price_patterns:
        match = re.search(pattern, msg_lower)
        if match:
            symbol = match.group(1).upper()
            response = get_stock_price(symbol)
            
            # Try to enhance with Groq analysis if available
            if GROQ_ENABLED and "❌" not in response:
                stock_data = get_stock_by_symbol(symbol)
                if stock_data:
                    response = enhance_with_groq(response, symbol, stock_data)
            
            return response
    
    # Intent 5: Market insights/questions (try Groq for natural conversation)
    if GROQ_ENABLED and is_conversational_query(msg_lower):
        available_stocks = {
            'nepse': get_all_symbols(),
            'global': ['AAPL', 'TSLA', 'MSFT', 'GOOGL', 'AMZN', 'META', 'NVDA', 'NFLX']
        }
        
        # Try Groq for general questions
        groq_response = get_groq_chat_response(message, available_stocks)
        if groq_response:
            return groq_response
        
        # Or for market insights
        insight = get_market_insight_groq(message)
        if insight:
            return insight
    
    # Intent 6: Help/Unknown - show examples
    return get_help_message()


def is_conversational_query(message):
    """
    Determine if message is a conversational/general question
    vs a specific command
    """
    conversational_patterns = [
        'what is', 'what are', 'how does', 'how do', 'why',
        'tell me about', 'explain', 'should i', 'is it good',
        'recommend', 'suggest', 'advice', 'think',
        'best', 'better', 'worse', 'safer'
    ]
    
    return any(pattern in message for pattern in conversational_patterns)


def list_all_stocks():
    """
    List all available stocks by sector
    """
    nepse_symbols = get_all_symbols()
    sectors = get_all_sectors()
    
    result = "📋 **All Available NEPSE Stocks**\n\n"
    
    for sector in sectors:
        stocks_in_sector = [s for s in nepse_symbols if get_stock_by_symbol(s)['sector'] == sector]
        result += f"**{sector}:** {', '.join(stocks_in_sector)}\n"
    
    result += "\n🌍 **Global Stocks:** AAPL, TSLA, MSFT, GOOGL, AMZN, META, NVDA, NFLX"
    result += f"\n\n📊 **Total:** {len(nepse_symbols)} NEPSE + 8 Global = {len(nepse_symbols) + 8} stocks"
    
    return result


def get_help_message():
    """
    Return help message with example queries
    """
    nepse_symbols = ', '.join(get_all_symbols()[:8])
    
    ai_status = "⚡ **AI Chat: Enabled (Groq)**" if GROQ_ENABLED else "💾 **Mode: Offline Only**"
    
    return f"""👋 **Hello! I'm your SmartInvest assistant.**

{ai_status}

I can help you with:

**📈 Stock Prices**
• "Price of NABIL" (NEPSE)
• "AAPL price" (Global)
• "How much is TSLA?"

**⚖️ Compare Stocks**
• "Compare NABIL vs NICA"
• "Compare AAPL and TSLA"

**💬 Ask Me Anything** {' (AI-powered)' if GROQ_ENABLED else ''}
• "What is a good investment strategy?"
• "Should I invest in NABIL?"
• "Explain market trends"
• "Is TSLA a good buy?"

**📊 Market Info**
• "NEPSE summary" - Index data
• "List stocks" - All available
• "Help" - This message

**🇳🇵 NEPSE Stocks ({len(get_all_symbols())} available):**
{nepse_symbols}... and more

**🌍 Global Stocks (8 available):**
AAPL, TSLA, MSFT, GOOGL, AMZN, META, NVDA, NFLX

💡 Type "list stocks" to see all!

✅ **Reliable:** Offline data always available
{f'⚡ **Lightning Fast:** Groq AI for instant insights' if GROQ_ENABLED else '💾 **Fast:** No network delays'}"""


# Import get_stock_by_symbol for list_all_stocks function
from market.nepse_data import get_stock_by_symbol
