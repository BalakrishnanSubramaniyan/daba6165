"""
Configuration file for the application.
Modify these settings as needed.
"""

# API Configuration
API_HOST = "0.0.0.0"
API_PORT = 8000
API_DEBUG = False

# Streamlit Configuration
STREAMLIT_PORT = 8501
API_URL = "http://localhost:8000"  # Change this if API is on a different server

# Image Analysis Configuration
IMAGE_SIZE = (256, 256)  # Size to resize images for analysis

# Freshness Score Thresholds
ROTTEN_THRESHOLD = 40  # Score below this is considered rotten
VERY_FRESH_THRESHOLD = 80
FRESH_THRESHOLD = 60

# Color Detection Weights (must sum to 1.0)
DARK_SPOTS_WEIGHT = 0.5
TEXTURE_WEIGHT = 0.3
SATURATION_WEIGHT = 0.2

# Supported image formats
SUPPORTED_FORMATS = ["jpg", "jpeg", "png", "bmp"]

# Upload limits
MAX_FILE_SIZE_MB = 10  # Maximum file size in MB
