#!/usr/bin/env python3
"""
Quick Setup Script to Add Your Gemini API Key
Run this to automatically configure your API key
"""

import os
import sys

# Your Gemini API Key from the screenshot
API_KEY = "AIzaSyBtY9qCmjAZ0aDGFzltJkFCFMZLD6BsUuY"

def add_api_key():
    """Add the API key to gemini_ai.py"""
    
    print("🔧 SmartInvest - Gemini API Key Setup")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists('market/gemini_ai.py'):
        print("❌ Error: Please run this script from the SmartInvest directory")
        print("   cd SmartInvest")
        print("   python setup_gemini_key.py")
        sys.exit(1)
    
    # Read the file
    with open('market/gemini_ai.py', 'r') as f:
        content = f.read()
    
    # Replace the placeholder with actual key
    old_line = "GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', 'YOUR_API_KEY_HERE')"
    new_line = f"GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', '{API_KEY}')"
    
    if 'YOUR_API_KEY_HERE' not in content:
        if API_KEY in content:
            print("✅ API key is already configured!")
            print(f"   Key: {API_KEY[:20]}...")
        else:
            print("⚠️  API key line not found in expected format")
            print("   Please manually edit market/gemini_ai.py line 12")
    else:
        # Replace the line
        content = content.replace(old_line, new_line)
        
        # Write back
        with open('market/gemini_ai.py', 'w') as f:
            f.write(content)
        
        print("✅ API key successfully added!")
        print(f"   Key: {API_KEY[:20]}...")
        print()
        print("📝 Next steps:")
        print("   1. Run: python manage.py runserver")
        print("   2. Open: http://127.0.0.1:8000/")
        print("   3. Try: 'Price of AAPL' (note: AAPL not APPL)")
        print()
    
    # Test the API key
    print("🧪 Testing Gemini API...")
    try:
        from market.gemini_ai import initialize_gemini
        if initialize_gemini():
            print("✅ Gemini API initialized successfully!")
        else:
            print("❌ Failed to initialize Gemini API")
    except Exception as e:
        print(f"❌ Error testing API: {e}")

if __name__ == "__main__":
    add_api_key()
