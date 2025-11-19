from typing import Dict, Optional
from datetime import datetime

class URLStorage:
    """In-memory storage for URLs and statistics"""
    
    def __init__(self):
        # Store URL mappings: {short_code: original_url}
        self.urls: Dict[str, str] = {}
        
        # Store statistics: {short_code: {clicks, created_at, last_accessed}}
        self.stats: Dict[str, dict] = {}
    
    def save_url(self, short_code: str, original_url: str) -> None:
        """Save shortened URL"""
        self.urls[short_code] = original_url
        self.stats[short_code] = {
            'clicks': 0,
            'created_at': datetime.now().isoformat(),
            'last_accessed': None
        }
    
    def get_url(self, short_code: str) -> Optional[str]:
        """Get original URL and increment click count"""
        if short_code in self.urls:
            # Increment click counter
            self.stats[short_code]['clicks'] += 1
            self.stats[short_code]['last_accessed'] = datetime.now().isoformat()
            return self.urls[short_code]
        return None
    
    def get_stats(self, short_code: str) -> Optional[dict]:
        """Get statistics for a short code"""
        if short_code in self.stats:
            return {
                'short_code': short_code,
                'original_url': self.urls[short_code],
                **self.stats[short_code]
            }
        return None
    
    def get_all_urls(self) -> list:
        """Get all shortened URLs with stats"""
        return [
            {
                'short_code': code,
                'original_url': url,
                **self.stats[code]
            }
            for code, url in self.urls.items()
        ]
    
    def code_exists(self, short_code: str) -> bool:
        """Check if short code already exists"""
        return short_code in self.urls
    
    def get_total_clicks(self) -> int:
        """Get total clicks across all URLs"""
        return sum(stat['clicks'] for stat in self.stats.values())

# Global storage instance
storage = URLStorage()
