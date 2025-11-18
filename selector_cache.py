"""
Selector Caching Module
======================
Cache and retrieve element selectors for faster automation
"""

import json
import os
import time
from datetime import datetime, timedelta
from config import *

class SelectorCache:
    def __init__(self):
        self.cache_file = SELECTOR_CACHE_FILE
        self.cache = self.load_cache()
        
    def load_cache(self):
        """Load cache from file"""
        try:
            if os.path.exists(self.cache_file):
                with open(self.cache_file, 'r') as f:
                    cache_data = json.load(f)
                    # Check if cache is not expired
                    if self.is_cache_valid(cache_data):
                        return cache_data
        except Exception as e:
            print(f"Error loading cache: {e}")
        return {"timestamp": time.time(), "selectors": {}}
    
    def save_cache(self):
        """Save cache to file"""
        try:
            os.makedirs(os.path.dirname(self.cache_file), exist_ok=True)
            with open(self.cache_file, 'w') as f:
                json.dump(self.cache, f, indent=2)
        except Exception as e:
            print(f"Error saving cache: {e}")
    
    def is_cache_valid(self, cache_data):
        """Check if cache is still valid"""
        try:
            cache_time = cache_data.get("timestamp", 0)
            expiry_seconds = CACHE_EXPIRY_DAYS * 24 * 60 * 60
            return (time.time() - cache_time) < expiry_seconds
        except:
            return False
    
    def get_selector(self, element_name, url):
        """Get cached selector for element"""
        try:
            cache_key = f"{url}#{element_name}"
            selector_data = self.cache["selectors"].get(cache_key)
            
            if selector_data:
                # Update success count
                selector_data["success_count"] = selector_data.get("success_count", 0) + 1
                selector_data["last_used"] = time.time()
                return selector_data
        except:
            pass
        return None
    
    def cache_selector(self, element_name, url, selector_info):
        """Cache selector information"""
        try:
            cache_key = f"{url}#{element_name}"
            self.cache["selectors"][cache_key] = {
                **selector_info,
                "cached_at": time.time(),
                "success_count": selector_info.get("success_count", 1),
                "fail_count": selector_info.get("fail_count", 0)
            }
            self.save_cache()
        except Exception as e:
            print(f"Error caching selector: {e}")
    
    def mark_selector_failed(self, element_name, url, selector):
        """Mark selector as failed"""
        try:
            cache_key = f"{url}#{element_name}"
            if cache_key in self.cache["selectors"]:
                self.cache["selectors"][cache_key]["fail_count"] += 1
                # Remove if too many failures
                if self.cache["selectors"][cache_key]["fail_count"] > MAX_SELECTOR_FAILURES:
                    del self.cache["selectors"][cache_key]
                    self.save_cache()
        except:
            pass
