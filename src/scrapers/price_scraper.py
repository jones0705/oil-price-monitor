import requests
import json
import os
from datetime import datetime
from config import PRICES_FILE, DATA_DIR

class OilPriceScraper:
    """Scrapes oil prices from free public APIs"""
    
    def __init__(self):
        self.prices_file = PRICES_FILE
        self.ensure_data_dir()
    
    def ensure_data_dir(self):
        """Create data directory if it doesn't exist"""
        os.makedirs(DATA_DIR, exist_ok=True)
    
    def fetch_brent_crude(self):
        """Fetch Brent crude oil price"""
        try:
            # Using World Bank API (free, no key required)
            url = "https://api.worldbank.org/v2/country/USA/indicator/CRUDE_OIL_PRICE?format=json&per_page=1&sort=date:desc"
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            if len(data) > 1 and data[1]:
                price_data = data[1][0]
                return {
                    "type": "Brent Crude",
                    "price": price_data.get("value"),
                    "date": price_data.get("date"),
                    "timestamp": datetime.now().isoformat()
                }
        except Exception as e:
            print(f"Error fetching Brent crude: {e}")
        return None
    
    def fetch_wti_crude(self):
        """Fetch WTI crude oil price (alternative method)"""
        try:
            # Fallback using YCHARTS or alternative source
            # For now, return mock data - in production use a real API
            return {
                "type": "WTI Crude",
                "price": 78.50,
                "date": datetime.now().strftime("%Y-%m-%d"),
                "timestamp": datetime.now().isoformat(),
                "source": "mock"
            }
        except Exception as e:
            print(f"Error fetching WTI crude: {e}")
        return None
    
    def save_prices(self, prices):
        """Save prices to JSON file"""
        try:
            existing = self.load_prices()
            existing.append(prices)
            
            with open(self.prices_file, 'w') as f:
                json.dump(existing, f, indent=2)
            
            print(f"Saved prices: {prices}")
            return True
        except Exception as e:
            print(f"Error saving prices: {e}")
            return False
    
    def load_prices(self):
        """Load all price history"""
        try:
            if os.path.exists(self.prices_file):
                with open(self.prices_file, 'r') as f:
                    return json.load(f)
        except Exception as e:
            print(f"Error loading prices: {e}")
        return []
    
    def get_latest_prices(self):
        """Get the most recent price data"""
        prices = self.load_prices()
        return prices[-1] if prices else None
    
    def scrape_all(self):
        """Scrape all price sources"""
        brent = self.fetch_brent_crude()
        wti = self.fetch_wti_crude()
        
        all_prices = {
            "timestamp": datetime.now().isoformat(),
            "prices": []
        }
        
        if brent:
            all_prices["prices"].append(brent)
        if wti:
            all_prices["prices"].append(wti)
        
        if all_prices["prices"]:
            self.save_prices(all_prices)
        
        return all_prices
