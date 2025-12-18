"""
Update NEPSE Data from OHLC CSV
Run this script to automatically update stock prices in nepse_data.py
"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smartinvest.settings')
django.setup()

from market.ohlc_importer import (
    get_latest_price_by_symbol,
    get_top_traded_stocks,
    get_all_symbols_from_ohlc
)


# Define sectors manually (you can enhance this)
SECTOR_MAPPING = {
    # Commercial Banks
    'NABIL': 'Commercial Banks',
    'NICA': 'Commercial Banks',
    'EBL': 'Commercial Banks',
    'SBL': 'Commercial Banks',
    'GBIME': 'Commercial Banks',
    'PRVU': 'Commercial Banks',
    'CZBIL': 'Commercial Banks',
    'NIBL': 'Commercial Banks',
    'SCB': 'Commercial Banks',
    'KBL': 'Commercial Banks',
    'MEGA': 'Commercial Banks',
    'ADBL': 'Development Banks',
    
    # Hydropower
    'HIDCL': 'Hydropower',
    'CHCL': 'Hydropower',
    'UPPER': 'Hydropower',
    'NHPC': 'Hydropower',
    'UMHL': 'Hydropower',
    'RURU': 'Hydropower',
    'SHPC': 'Hydropower',
    
    # Insurance
    'NLIC': 'Life Insurance',
    'NIL': 'Non-Life Insurance',
    'SICL': 'Non-Life Insurance',
    'UNL': 'Non-Life Insurance',
    'HGI': 'Non-Life Insurance',
    
    # Finance
    'BOKL': 'Finance',
    'GFCL': 'Finance',
    'GUFL': 'Finance',
    
    # Hotels
    'OHL': 'Hotels',
    'SHL': 'Hotels',
    
    # Others
    'NIFRA': 'Investment',
    'HIDCLPO': 'Hydropower Debenture',
}


def get_company_name(symbol):
    """Get proper company name (can be enhanced)"""
    names = {
        'NABIL': 'Nabil Bank Limited',
        'NICA': 'NIC Asia Bank Limited',
        'EBL': 'Everest Bank Limited',
        'SBL': 'Sanima Bank Limited',
        'GBIME': 'Global IME Bank Limited',
        'PRVU': 'Prabhu Bank Limited',
        'CZBIL': 'Citizen Bank International Limited',
        'NIBL': 'Nepal Investment Bank Limited',
        'SCB': 'Standard Chartered Bank Nepal Limited',
        'KBL': 'Kumari Bank Limited',
        'MEGA': 'Mega Bank Nepal Limited',
        'ADBL': 'Agricultural Development Bank Limited',
        'HIDCL': 'Hydroelectricity Investment and Development Company Limited',
        'CHCL': 'Chilime Hydropower Company Limited',
        'UPPER': 'Upper Tamakoshi Hydropower Limited',
        'NHPC': 'National Hydropower Company Limited',
        'UMHL': 'United Modi Hydropower Limited',
        'NLIC': 'Nepal Life Insurance Company Limited',
        'NIL': 'Nepal Insurance Company Limited',
        'SICL': 'Shikhar Insurance Company Limited',
        'BOKL': 'BOK Finance Limited',
        'GFCL': 'Goodwill Finance Limited',
    }
    return names.get(symbol, f'{symbol} Company Limited')


def update_nepse_data_file(top_n=50):
    """
    Generate and update nepse_data.py with latest OHLC data
    
    Args:
        top_n (int): Number of top traded stocks to include
    """
    print(f"🔄 Updating NEPSE data from OHLC.csv...")
    print("=" * 60)
    
    # Get top traded stocks
    symbols = get_top_traded_stocks(top_n)
    print(f"📊 Processing {len(symbols)} stocks...")
    
    # Group by sector
    sectors = {}
    
    for symbol in symbols:
        data = get_latest_price_by_symbol(symbol)
        if not data:
            continue
        
        sector = SECTOR_MAPPING.get(symbol, 'Others')
        
        if sector not in sectors:
            sectors[sector] = {}
        
        sectors[sector][symbol] = {
            'name': get_company_name(symbol),
            'ltp': data['ltp'],
            'change': data['change'],
            'prev_close': data['prev_close'],
            'high': data['high'],
            'low': data['low'],
            'volume': int(data['volume']),
            'sector': sector,
        }
    
    # Generate Python code
    code = '''"""
NEPSE Stock Data - Auto-generated from OHLC.csv
Last updated: {date}
Total stocks: {total}
"""

# ==============================================================================
# 🔧 AUTO-GENERATED FROM OHLC.CSV
# ==============================================================================
# To update prices, run: python update_from_ohlc.py
# Or manually edit the values below
# ==============================================================================

'''.format(
        date=data.get('date', 'Unknown'),
        total=len(symbols)
    )
    
    # Add each sector
    all_stocks_dict = "ALL_NEPSE_STOCKS = {\n"
    
    for sector_name, stocks in sectors.items():
        safe_name = sector_name.upper().replace(' ', '_').replace('-', '_')
        code += f"# {sector_name}\n"
        code += f"{safe_name}_STOCKS = {{\n"
        
        for symbol, stock_data in stocks.items():
            code += f"    '{symbol}': {{\n"
            code += f"        'name': '{stock_data['name']}',\n"
            code += f"        'ltp': {stock_data['ltp']},\n"
            code += f"        'change': {stock_data['change']},\n"
            code += f"        'prev_close': {stock_data['prev_close']},\n"
            code += f"        'high': {stock_data['high']},\n"
            code += f"        'low': {stock_data['low']},\n"
            code += f"        'volume': {stock_data['volume']},\n"
            code += f"        'sector': '{stock_data['sector']}'\n"
            code += f"    }},\n"
            
            all_stocks_dict += f"    '{symbol}': {safe_name}_STOCKS['{symbol}'],\n"
        
        code += "}\n\n"
    
    all_stocks_dict += "}\n"
    code += all_stocks_dict
    
    # Add helper functions
    code += '''

def get_stock_by_symbol(symbol):
    """Get stock data by symbol"""
    return ALL_NEPSE_STOCKS.get(symbol.upper())


def get_all_symbols():
    """Get list of all available stock symbols"""
    return sorted(ALL_NEPSE_STOCKS.keys())


def get_stocks_by_sector(sector):
    """Get all stocks in a specific sector"""
    return {
        symbol: data 
        for symbol, data in ALL_NEPSE_STOCKS.items() 
        if data['sector'] == sector
    }


def get_all_sectors():
    """Get list of all sectors"""
    sectors = set(stock['sector'] for stock in ALL_NEPSE_STOCKS.values())
    return sorted(sectors)
'''
    
    # Write to file
    output_path = 'market/nepse_data.py'
    with open(output_path, 'w') as f:
        f.write(code)
    
    print(f"✅ Updated {output_path}")
    print(f"📊 Total stocks: {len(symbols)}")
    print(f"📁 Sectors: {len(sectors)}")
    for sector_name, stocks in sectors.items():
        print(f"   • {sector_name}: {len(stocks)} stocks")
    
    print("\n🎉 Done! Stock data updated from OHLC.csv")


if __name__ == "__main__":
    update_nepse_data_file(top_n=50)
