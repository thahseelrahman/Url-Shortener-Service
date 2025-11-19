import hashlib
import random
import string
from app.storage import storage

def generate_short_code(url: str, length: int = 6) -> str:
    """
    Generate a short code from URL
    Uses hash + random for uniqueness
    """
    # Method 1: Hash-based (deterministic)
    url_hash = hashlib.md5(url.encode()).hexdigest()
    code = url_hash[:length]
    
    # If code exists, use random method
    if storage.code_exists(code):
        # Method 2: Random (more unique)
        code = ''.join(random.choices(string.ascii_letters + string.digits, k=length))
        
        # Keep trying until we find unique code
        while storage.code_exists(code):
            code = ''.join(random.choices(string.ascii_letters + string.digits, k=length))
    
    return code

def shorten_url(original_url: str, custom_code: str = None) -> dict:
    """
    Shorten a URL
    Returns: {short_code, original_url, short_url}
    """
    # Validate URL
    if not original_url.startswith(('http://', 'https://')):
        original_url = 'https://' + original_url
    
    # Use custom code or generate one
    if custom_code:
        if storage.code_exists(custom_code):
            return {'error': 'Custom code already exists'}
        short_code = custom_code
    else:
        short_code = generate_short_code(original_url)
    
    # Save to storage
    storage.save_url(short_code, original_url)
    
    return {
        'short_code': short_code,
        'original_url': original_url,
        'short_url': f'http://localhost:8000/{short_code}',
        'message': 'URL shortened successfully'
    }

def get_original_url(short_code: str) -> str:
    """Get original URL from short code"""
    return storage.get_url(short_code)

def get_url_stats(short_code: str) -> dict:
    """Get statistics for a short code"""
    stats = storage.get_stats(short_code)
    if stats:
        return stats
    return {'error': 'Short code not found'}

def get_all_urls() -> list:
    """Get all URLs with statistics"""
    urls = storage.get_all_urls()
    total_clicks = storage.get_total_clicks()
    
    return {
        'total_urls': len(urls),
        'total_clicks': total_clicks,
        'urls': urls
    }
