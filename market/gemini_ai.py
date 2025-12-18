"""
Gemini AI Handler
Uses Google's Gemini API to fetch real-time stock information
"""
import google.generativeai as genai
import os
import re


# ⚠️ IMPORTANT: Add your Gemini API key here or as environment variable
# Get your free API key from: https://makersuite.google.com/app/apikey
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', 'AIzaSyBtY9qCmjAZ0aDGFzltJkFCFMZLD6BsUuY')


def initialize_gemini():
    """
    Initialize Gemini API with your API key
    """
    if GEMINI_API_KEY and GEMINI_API_KEY != 'YOUR_API_KEY_HERE':
        genai.configure(api_key=GEMINI_API_KEY)
        return True
    return False


def get_stock_price_gemini(symbol):
    """
    Get stock price using Gemini AI
    
    Args:
        symbol (str): Stock symbol (e.g., 'AAPL', 'TSLA')
        
    Returns:
        str: Formatted response with stock price
    """
    try:
        # Initialize Gemini
        if not initialize_gemini():
            return None  # API key not set
        
        # Create the model
        model = genai.GenerativeModel('gemini-pro')
        
        # Create a detailed prompt for stock information
        prompt = f"""
Please provide the current stock price information for {symbol.upper()}.

Include:
1. Company name
2. Current price (in USD)
3. Today's change (dollar amount and percentage)
4. Previous close price
5. Today's high and low (if available)

Format the response clearly and concisely. If the stock symbol is invalid or you cannot find current information, clearly state that.

Important: Provide actual current data if available. If you don't have real-time access, state that clearly.
"""
        
        # Generate response
        response = model.generate_content(prompt)
        
        if not response or not response.text:
            return None
        
        # Parse and format the response
        gemini_response = response.text.strip()
        
        # Check if Gemini couldn't find the stock
        if any(word in gemini_response.lower() for word in ['cannot find', 'invalid', 'not available', "don't have access"]):
            return None
        
        # Format with nice styling
        formatted_response = f"""🤖 **Gemini AI Stock Data for {symbol.upper()}**

{gemini_response}

💡 *Powered by Google Gemini AI*"""
        
        return formatted_response
        
    except Exception as e:
        print(f"Gemini API error: {e}")
        return None


def compare_stocks_gemini(stock1, stock2):
    """
    Compare two stocks using Gemini AI
    
    Args:
        stock1 (str): First stock symbol
        stock2 (str): Second stock symbol
        
    Returns:
        str: Comparison result
    """
    try:
        # Initialize Gemini
        if not initialize_gemini():
            return None
        
        # Create the model
        model = genai.GenerativeModel('gemini-pro')
        
        # Create comparison prompt
        prompt = f"""
Compare these two stocks: {stock1.upper()} vs {stock2.upper()}

Provide:
1. Current price for both stocks
2. Today's performance (change and %)
3. Which stock is performing better today
4. Price difference between them

Keep the response concise and well-formatted.
"""
        
        # Generate response
        response = model.generate_content(prompt)
        
        if not response or not response.text:
            return None
        
        gemini_response = response.text.strip()
        
        formatted_response = f"""📊 **Stock Comparison: {stock1.upper()} vs {stock2.upper()}**

{gemini_response}

💡 *Powered by Google Gemini AI*"""
        
        return formatted_response
        
    except Exception as e:
        print(f"Gemini comparison error: {e}")
        return None


def get_market_analysis_gemini(query):
    """
    Get general market analysis using Gemini
    
    Args:
        query (str): User's market question
        
    Returns:
        str: Market analysis response
    """
    try:
        # Initialize Gemini
        if not initialize_gemini():
            return None
        
        # Create the model
        model = genai.GenerativeModel('gemini-pro')
        
        # Generate response
        response = model.generate_content(f"""
As a financial assistant, answer this query: {query}

Provide helpful, accurate information about stocks and markets. Keep responses concise and practical.
""")
        
        if not response or not response.text:
            return None
        
        return f"""💡 **Market Insight**

{response.text.strip()}

🤖 *Powered by Google Gemini AI*"""
        
    except Exception as e:
        print(f"Gemini analysis error: {e}")
        return None


# Test function
if __name__ == "__main__":
    print("Testing Gemini Integration...")
    print("="*50)
    
    result = get_stock_price_gemini("AAPL")
    if result:
        print(result)
    else:
        print("❌ Gemini API key not configured or API error")
        print("Add your API key to the GEMINI_API_KEY variable")
