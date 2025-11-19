from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from app.url_service import shorten_url, get_original_url, get_url_stats, get_all_urls

app = FastAPI(title="URL Shortener Service", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Request models
class ShortenRequest(BaseModel):
    url: str
    custom_code: str = None

# Root endpoint - serve HTML UI
@app.get("/")
def home():
    """Serve the HTML UI"""
    return FileResponse("static/index.html")

# Shorten URL endpoint
@app.post("/shorten")
def create_short_url(request: ShortenRequest):
    """
    Create a shortened URL
    Body: {"url": "https://example.com", "custom_code": "optional"}
    """
    result = shorten_url(request.url, request.custom_code)
    
    if 'error' in result:
        raise HTTPException(status_code=400, detail=result['error'])
    
    return result

# Redirect endpoint
@app.get("/{code}")
def redirect_to_url(code: str):
    """
    Redirect short code to original URL
    Fast redirection (<100ms)
    """
    # Special routes (don't redirect)
    if code in ['admin', 'stats', 'favicon.ico']:
        raise HTTPException(status_code=404, detail="Not found")
    
    original_url = get_original_url(code)
    
    if original_url:
        # Fast redirect with 307 (Temporary Redirect)
        return RedirectResponse(url=original_url, status_code=307)
    else:
        raise HTTPException(status_code=404, detail="Short URL not found")

# Statistics endpoint
@app.get("/stats/{code}")
def get_stats(code: str):
    """Get statistics for a short code"""
    stats = get_url_stats(code)
    
    if 'error' in stats:
        raise HTTPException(status_code=404, detail=stats['error'])
    
    return stats

# Admin endpoint
@app.get("/admin")
def admin_panel():
    """Get all shortened URLs with statistics"""
    return get_all_urls()

# Health check
@app.get("/api/health")
def health():
    """Service health check"""
    return {
        "status": "healthy",
        "service": "URL Shortener",
        "version": "1.0.0"
    }
