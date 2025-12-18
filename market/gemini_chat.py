"""
Gemini AI Chat Enhancement
Adds conversational intelligence to stock queries
Falls back to offline system if unavailable
"""
import os

try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False


# Your Gemini API Key
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', 'AIzaSyBtY9qCmjAZ0aDGFzltJkFCFMZLD6BsUuY')

# Model name (gemini-pro is deprecated, use gemini-1.5-flash)
GEMINI_MODEL = 'gemini-1.5-flash'


def initialize_gemini():
    """Initialize Gemini API"""
    if not GEMINI_AVAILABLE:
        return False
    
    try:
        if GEMINI_API_KEY and GEMINI_API_KEY != 'YOUR_API_KEY_HERE':
            genai.configure(api_key=GEMINI_API_KEY)
            return True
    except Exception as e:
        print(f"Gemini init error: {e}")
    
    return False


def get_gemini_chat_response(user_message, available_stocks):
    """
    Get conversational response from Gemini for general queries
    """
    if not initialize_gemini():
        return None
    
    try:
        # Use the current working model: gemini-1.5-flash
        model = genai.GenerativeModel(GEMINI_MODEL)
        
        # Create context-aware prompt
        prompt = f"""You are a helpful financial chatbot assistant for SmartInvest.

Available data:
- NEPSE stocks: {', '.join(available_stocks.get('nepse', [])[:15])} and more
- Global stocks: {', '.join(available_stocks.get('global', []))}

User query: {user_message}

Instructions:
1. If asking about specific stock prices, tell them to use: "Price of SYMBOL" or "SYMBOL price"
2. If asking for comparison, tell them: "Compare STOCK1 vs STOCK2"
3. For general financial questions, provide helpful information
4. Keep responses concise (2-3 sentences)
5. Be friendly and professional
6. If asked about stocks not in our list, mention we have limited offline data

Respond naturally and conversationally:"""
        
        response = model.generate_content(prompt)
        
        if response and response.text:
            return f"""💡 **SmartInvest AI**

{response.text.strip()}

🤖 *Powered by Gemini AI*

💡 *Tip: For exact prices, use "NABIL price" or "Compare NABIL vs NICA"*"""
        
    except Exception as e:
        print(f"Gemini chat error: {e}")
    
    return None


def get_stock_analysis_gemini(symbol, stock_data):
    """
    Get AI-powered analysis of a stock
    """
    if not initialize_gemini():
        return None
    
    try:
        model = genai.GenerativeModel(GEMINI_MODEL)
        
        prompt = f"""Provide a brief 2-3 sentence analysis of this stock data:

Symbol: {symbol}
Company: {stock_data.get('name', 'Unknown')}
Current Price: {stock_data.get('ltp', stock_data.get('price', 0))}
Change: {stock_data.get('change', 0)}
Sector: {stock_data.get('sector', 'Unknown')}

Focus on: recent performance, trend indication, and risk level.
Keep it simple and educational."""
        
        response = model.generate_content(prompt)
        
        if response and response.text:
            return f"\n\n📊 **AI Analysis:**\n{response.text.strip()}\n\n🤖 *Powered by Gemini AI*"
        
    except Exception as e:
        print(f"Gemini analysis error: {e}")
    
    return None


def get_market_insight_gemini(query):
    """
    Get general market insights
    """
    if not initialize_gemini():
        return None
    
    try:
        model = genai.GenerativeModel(GEMINI_MODEL)
        
        prompt = f"""You are a financial education assistant. Answer this question simply and clearly:

{query}

Keep response to 3-4 sentences. Focus on being educational and helpful."""
        
        response = model.generate_content(prompt)
        
        if response and response.text:
            return f"""💡 **Market Insight**

{response.text.strip()}

🤖 *Powered by Gemini AI*"""
        
    except Exception as e:
        print(f"Gemini insight error: {e}")
    
    return None


def enhance_with_gemini(response_text, symbol=None, stock_data=None):
    """
    Optionally enhance a response with Gemini AI analysis
    """
    if not initialize_gemini() or not stock_data:
        return response_text
    
    try:
        analysis = get_stock_analysis_gemini(symbol, stock_data)
        if analysis:
            return response_text + analysis
    except:
        pass
    
    return response_text


# Test function
if __name__ == "__main__":
    print("Testing Gemini Chat Integration...")
    
    test_stocks = {
        'nepse': ['NABIL', 'NICA', 'EBL'],
        'global': ['AAPL', 'TSLA', 'MSFT']
    }
    
    if initialize_gemini():
        print("✅ Gemini API initialized")
        
        # Test chat
        response = get_gemini_chat_response("What is a good investment strategy?", test_stocks)
        if response:
            print("\n" + response)
        else:
            print("❌ No response from Gemini")
    else:
        print("❌ Gemini not available (offline mode will be used)")
