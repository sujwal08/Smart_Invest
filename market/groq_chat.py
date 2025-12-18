"""
Groq AI Chat Enhancement
Adds conversational intelligence using Groq API (Fast and Reliable!)
Falls back to offline system if unavailable
"""
import os

try:
    from groq import Groq
    GROQ_AVAILABLE = True
except ImportError:
    GROQ_AVAILABLE = False


# 🔑 ADD YOUR GROQ API KEY HERE
# Get free key from: https://console.groq.com/keys
GROQ_API_KEY = os.environ.get('GROQ_API_KEY', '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')

# Model selection (Groq offers multiple fast models)
# Options: llama-3.1-70b-versatile, llama-3.1-8b-instant, mixtral-8x7b-32768
GROQ_MODEL = 'llama-3.1-70b-versatile'  # Best balance of speed and quality


def initialize_groq():
    """Initialize Groq API"""
    if not GROQ_AVAILABLE:
        return False
    
    try:
        if GROQ_API_KEY and GROQ_API_KEY != 'YOUR_GROQ_API_KEY_HERE':
            return True
    except Exception as e:
        print(f"Groq init error: {e}")
    
    return False


def get_groq_chat_response(user_message, available_stocks):
    """
    Get conversational response from Groq for general queries
    
    Args:
        user_message (str): User's natural language query
        available_stocks (dict): Context about available stocks
        
    Returns:
        str: Groq's response or None if unavailable
    """
    if not initialize_groq():
        return None
    
    try:
        client = Groq(api_key=GROQ_API_KEY)
        
        # Create context-aware prompt
        prompt = f"""You are a helpful financial chatbot assistant for SmartInvest.

Available data:
- NEPSE stocks: {', '.join(available_stocks.get('nepse', [])[:15])} and more
- Global stocks: {', '.join(available_stocks.get('global', []))}

User query: {user_message}

Instructions:
1. If asking about specific stock prices, tell them to use: "Price of SYMBOL" or "SYMBOL price"
2. If asking for comparison, tell them: "Compare STOCK1 vs STOCK2"
3. For general financial questions, provide helpful educational information
4. Keep responses concise (2-3 sentences)
5. Be friendly and professional
6. If asked about stocks not in our list, mention we have limited data

Respond naturally and conversationally:"""
        
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model=GROQ_MODEL,
            temperature=0.7,
            max_tokens=500,
        )
        
        if chat_completion and chat_completion.choices:
            response_text = chat_completion.choices[0].message.content
            
            return f"""💡 **SmartInvest AI**

{response_text.strip()}

⚡ *Powered by Groq AI (Ultra-Fast!)*

💡 *Tip: For exact prices, use "SYMBOL price" or "Compare X vs Y"*"""
        
    except Exception as e:
        print(f"Groq chat error: {e}")
    
    return None


def get_stock_analysis_groq(symbol, stock_data):
    """
    Get AI-powered analysis of a stock using Groq
    
    Args:
        symbol (str): Stock symbol
        stock_data (dict): Stock information
        
    Returns:
        str: Analysis or None
    """
    if not initialize_groq():
        return None
    
    try:
        client = Groq(api_key=GROQ_API_KEY)
        
        prompt = f"""Provide a brief 2-3 sentence analysis of this stock:

Symbol: {symbol}
Company: {stock_data.get('name', 'Unknown')}
Current Price: {stock_data.get('ltp', stock_data.get('price', 0))}
Change: {stock_data.get('change', 0)}
Sector: {stock_data.get('sector', 'Unknown')}

Focus on: recent performance trend, what the change indicates, and general outlook.
Keep it simple and educational. No investment advice."""
        
        chat_completion = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model=GROQ_MODEL,
            temperature=0.7,
            max_tokens=300,
        )
        
        if chat_completion and chat_completion.choices:
            response_text = chat_completion.choices[0].message.content
            return f"\n\n📊 **AI Analysis:**\n{response_text.strip()}\n\n⚡ *Powered by Groq AI*"
        
    except Exception as e:
        print(f"Groq analysis error: {e}")
    
    return None


def get_market_insight_groq(query):
    """
    Get general market insights using Groq
    
    Args:
        query (str): User's market question
        
    Returns:
        str: Insight or None
    """
    if not initialize_groq():
        return None
    
    try:
        client = Groq(api_key=GROQ_API_KEY)
        
        prompt = f"""You are a financial education assistant. Answer this question simply and clearly:

{query}

Keep response to 3-4 sentences. Focus on being educational and helpful. No investment advice."""
        
        chat_completion = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model=GROQ_MODEL,
            temperature=0.7,
            max_tokens=400,
        )
        
        if chat_completion and chat_completion.choices:
            response_text = chat_completion.choices[0].message.content
            
            return f"""💡 **Market Insight**

{response_text.strip()}

⚡ *Powered by Groq AI*"""
        
    except Exception as e:
        print(f"Groq insight error: {e}")
    
    return None


def enhance_with_groq(response_text, symbol=None, stock_data=None):
    """
    Optionally enhance a response with Groq AI analysis
    
    Args:
        response_text (str): Existing response
        symbol (str): Stock symbol
        stock_data (dict): Stock data
        
    Returns:
        str: Enhanced response or original
    """
    if not initialize_groq() or not stock_data:
        return response_text
    
    try:
        analysis = get_stock_analysis_groq(symbol, stock_data)
        if analysis:
            return response_text + analysis
    except:
        pass
    
    return response_text


# Test function
if __name__ == "__main__":
    print("Testing Groq AI Integration...")
    print("=" * 50)
    
    if initialize_groq():
        print("✅ Groq API initialized")
        print(f"📊 Model: {GROQ_MODEL}")
        
        # Test chat
        test_stocks = {
            'nepse': ['NABIL', 'NICA', 'EBL'],
            'global': ['AAPL', 'TSLA', 'MSFT']
        }
        
        response = get_groq_chat_response("What is a good investment strategy?", test_stocks)
        if response:
            print("\n" + response)
        else:
            print("❌ No response from Groq")
    else:
        print("❌ Groq not available")
        print("💡 Add your API key in market/groq_chat.py")
        print("🔑 Get free key: https://console.groq.com/keys")
