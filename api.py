from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import cv2
import numpy as np
from PIL import Image
import io
import uvicorn
from typing import Dict, Any
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Fruit & Vegetable Freshness Detector API")

# Add CORS middleware to allow requests from Streamlit
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def analyze_image_quality(image_array: np.ndarray) -> Dict[str, Any]:
    """
    Analyze image quality to determine if fruit/vegetable is rotten.
    This is a mock implementation that uses color and texture analysis.
    """
    
    # Convert BGR to HSV for better color analysis
    hsv = cv2.cvtColor(image_array, cv2.COLOR_BGR2HSV)
    
    # Calculate color statistics
    mean_hue = np.mean(hsv[:, :, 0])
    mean_saturation = np.mean(hsv[:, :, 1])
    mean_value = np.mean(hsv[:, :, 2])
    
    # Analyze texture using Laplacian (edge detection)
    gray = cv2.cvtColor(image_array, cv2.COLOR_BGR2GRAY)
    laplacian = cv2.Laplacian(gray, cv2.CV_64F)
    texture_variance = np.var(laplacian)
    
    # Analyze for dark spots/bruises (low brightness areas)
    lower_brightness = np.sum(mean_value < 80) / (image_array.shape[0] * image_array.shape[1])
    
    # Get dominant color
    dominant_color = get_dominant_color(image_array)
    
    # Determine category and item type based on color
    category, item_type, color_name = categorize_item(mean_hue, mean_saturation)
    
    # Calculate freshness score (0-100)
    # Factors: low dark spots, good texture, appropriate color saturation
    freshness_score = calculate_freshness_score(
        lower_brightness, 
        texture_variance, 
        mean_saturation
    )
    
    # Determine if rotten based on freshness score
    is_rotten = freshness_score < 40
    texture_quality = "Poor" if texture_variance < 100 else "Good" if texture_variance < 1000 else "Excellent"
    
    # Generate recommendation
    recommendation = generate_recommendation(
        is_rotten,
        freshness_score,
        category,
        item_type
    )
    
    return {
        "is_rotten": bool(is_rotten),
        "status": "ROTTEN" if is_rotten else "FRESH",
        "freshness_score": round(float(freshness_score), 1),
        "confidence": round(float(min(abs(freshness_score - 50) + 50, 100)), 1),
        "category": category,
        "item_type": item_type,
        "dominant_color": dominant_color,
        "texture_quality": texture_quality,
        "color_analysis": {
            "hue": round(float(mean_hue), 1),
            "saturation": round(float(mean_saturation), 1),
            "brightness": round(float(mean_value), 1)
        },
        "recommendation": recommendation,
        "details": {
            "dark_spots_ratio": round(float(lower_brightness), 3),
            "texture_variance": round(float(texture_variance), 1)
        }
    }

def get_dominant_color(image_array: np.ndarray) -> str:
    """Get the dominant color of the image."""
    # Reshape to a 2D array of pixels
    pixels = image_array.reshape((-1, 3))
    pixels = np.float32(pixels)
    
    # K-means clustering
    criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 10, 1.0)
    _, _, centers = cv2.kmeans(pixels, 1, None, criteria, 10, cv2.KMEANS_RANDOM_CENTERS)
    
    # Get the dominant color
    dominant = centers[0].astype(int)
    
    # Convert BGR to color name
    color_name = bgr_to_color_name(dominant)
    return color_name

def bgr_to_color_name(bgr: np.ndarray) -> str:
    """Convert BGR color to a readable color name."""
    b, g, r = int(bgr[0]), int(bgr[1]), int(bgr[2])
    
    if r > 150 and g < 100 and b < 100:
        return "Red"
    elif r > 150 and g > 100 and b < 100:
        return "Orange"
    elif r > 150 and g > 150 and b < 100:
        return "Yellow"
    elif r < 100 and g > 150 and b < 100:
        return "Green"
    elif r < 100 and g < 100 and b > 150:
        return "Blue"
    elif r > 100 and g < 100 and b > 100:
        return "Purple"
    elif r > 150 and g > 150 and b > 150:
        return "Light"
    else:
        return "Brown/Dark"

def categorize_item(hue: float, saturation: float) -> tuple:
    """Categorize the item as fruit or vegetable based on color."""
    # Hue ranges: 0-180 in OpenCV
    # Red: 0-10, 170-180
    # Yellow: 20-30
    # Green: 35-85
    # Blue: 100-130
    
    if (hue < 10 or hue > 170) and saturation > 50:
        return "Fruit", "Tomato/Apple/Strawberry", "Red"
    elif 15 < hue < 35 and saturation > 50:
        return "Fruit", "Banana/Orange", "Yellow"
    elif 35 < hue < 85:
        if saturation > 100:
            return "Vegetable", "Lettuce/Broccoli/Pepper", "Green"
        else:
            return "Vegetable", "Cabbage/Celery", "Light Green"
    elif 100 < hue < 130:
        return "Fruit", "Blueberry/Plum", "Blue"
    else:
        return "Produce", "Unknown", "Mixed"

def calculate_freshness_score(dark_spots: float, texture_variance: float, saturation: float) -> float:
    """
    Calculate freshness score (0-100).
    Higher score = fresher.
    """
    # Dark spots reduce freshness (bruises/rot)
    dark_spots_score = max(0, 100 - (dark_spots * 200))
    
    # Good texture indicates freshness (not mushy)
    texture_score = min(100, (texture_variance / 1500) * 100)
    
    # Good saturation indicates freshness
    saturation_score = min(100, (saturation / 155) * 100)
    
    # Weighted average
    freshness = (dark_spots_score * 0.5) + (texture_score * 0.3) + (saturation_score * 0.2)
    
    return max(0, min(100, freshness))

def generate_recommendation(is_rotten: bool, freshness_score: float, category: str, item_type: str) -> str:
    """Generate user recommendation based on analysis."""
    if is_rotten:
        if freshness_score < 20:
            return f"🚫 This {item_type.lower()} is very rotten. Do NOT consume. Dispose of it immediately."
        else:
            return f"⚠️ This {item_type.lower()} shows signs of rotting. Use it soon or discard it."
    else:
        if freshness_score > 80:
            return f"✅ This {item_type.lower()} is very fresh! Perfect to consume now."
        elif freshness_score > 60:
            return f"✅ This {item_type.lower()} is fresh. Good to eat for the next few days."
        else:
            return f"⏰ This {item_type.lower()} is still edible but should be consumed soon."

@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    """
    Analyze an uploaded image for fruit/vegetable freshness.
    """
    try:
        # Read the uploaded file
        contents = await file.read()
        
        # Convert to PIL Image
        image_pil = Image.open(io.BytesIO(contents)).convert('RGB')
        
        # Convert to OpenCV format (BGR)
        image_array = cv2.cvtColor(np.array(image_pil), cv2.COLOR_RGB2BGR)
        
        # Resize for consistent analysis
        image_array = cv2.resize(image_array, (256, 256))
        
        # Analyze the image
        result = analyze_image_quality(image_array)
        
        logger.info(f"Analysis complete: {result['status']}")
        
        return JSONResponse(content=result)
    
    except Exception as e:
        logger.error(f"Error processing image: {str(e)}")
        return JSONResponse(
            status_code=400,
            content={"error": str(e)}
        )

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "ok"}

@app.get("/")
async def root():
    """Root endpoint with API info."""
    return {
        "name": "Fruit & Vegetable Freshness Detector API",
        "version": "1.0",
        "description": "API to analyze images of fruits and vegetables for freshness",
        "endpoints": {
            "analyze": "/analyze (POST) - Analyze an image",
            "health": "/health (GET) - Health check",
            "docs": "/docs - Interactive API documentation"
        }
    }

if __name__ == "__main__":
    print("Starting Fruit & Vegetable Freshness Detector API...")
    print("API will be available at: http://localhost:8000")
    print("Interactive docs available at: http://localhost:8000/docs")
    uvicorn.run(app, host="0.0.0.0", port=8000)
