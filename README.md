# 🥬 Fruit & Vegetable Freshness Detector

A Streamlit web application that analyzes images of fruits and vegetables to determine if they are fresh or rotten. Upload an image and get instant freshness analysis with detailed recommendations.

## ✨ Features

- 📤 Upload images of fruits and vegetables
- 🔍 Instant freshness analysis using computer vision
- 📊 Detailed results including:
  - Freshness status (Fresh/Rotten)
  - Confidence score
  - Color and texture analysis
  - Item categorization
  - Smart recommendations
- 🎯 Supports common fruits and vegetables
- 📱 Works on any device with a web browser
- 🚀 Deployed on Streamlit Community Cloud

## 🌐 Live Demo

Try the app now: [https://share.streamlit.io](https://share.streamlit.io)

## 📁 Project Structure

```
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── packages.txt        # System dependencies for deployment
└── README.md          # This documentation
```

## 🚀 Deployment on Streamlit Community

### Option 1: Deploy from GitHub
1. **Fork this repository** to your GitHub account
2. **Go to [share.streamlit.io](https://share.streamlit.io)**
3. **Connect your GitHub account**
4. **Select this repository**
5. **Set main file path to:** `app.py`
6. **Click Deploy!**

### Option 2: Deploy from Local
1. **Install Streamlit CLI:**
   ```bash
   pip install streamlit
   ```

2. **Login to Streamlit:**
   ```bash
   streamlit login
   ```

3. **Deploy:**
   ```bash
   streamlit deploy
   ```

## 🛠️ Local Development

### Prerequisites
- Python 3.8+
- pip

### Setup
```bash
# Clone the repository
git clone <your-repo-url>
cd fruit-vegetable-detector

# Install dependencies
pip install -r requirements.txt

# Run locally
streamlit run app.py
```

## 📊 How It Works

The app uses computer vision techniques to analyze uploaded images:

1. **Color Analysis**: Examines hue, saturation, and brightness
2. **Texture Analysis**: Detects surface quality and defects
3. **Pattern Recognition**: Identifies dark spots and bruises
4. **Scoring Algorithm**: Combines factors for freshness assessment

### Analysis Criteria
- **Freshness Score**: 0-100 (higher = fresher)
- **Confidence**: How certain the analysis is
- **Categories**: Fruit vs Vegetable detection
- **Recommendations**: Actionable advice based on results

## 🎯 Supported Items

### Fruits
- Apples, Bananas, Oranges, Tomatoes
- Strawberries, Blueberries, Plums
- And many more red/yellow/orange fruits

### Vegetables
- Lettuce, Broccoli, Peppers
- Carrots, Cabbage, Celery
- And many more green vegetables

## 📱 Usage

1. **Upload an image** of a fruit or vegetable
2. **Wait for analysis** (takes a few seconds)
3. **View results**:
   - Freshness status and confidence
   - Item details and categorization
   - Color and texture analysis
   - Personalized recommendations

## 🔧 Technical Details

### Dependencies
- **Streamlit**: Web framework
- **OpenCV**: Computer vision
- **NumPy**: Numerical computing
- **Pillow**: Image processing

### Analysis Algorithm
- HSV color space conversion
- Laplacian texture analysis
- K-means color clustering
- Weighted scoring system

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

MIT License - feel free to use and modify.

## 🙏 Acknowledgments

- Built with [Streamlit](https://streamlit.io)
- Computer vision powered by [OpenCV](https://opencv.org)
- Deployed on [Streamlit Community Cloud](https://share.streamlit.io)

---

**Made with ❤️ for fresher produce everywhere!** 🥬🍎🥕

- 📤 Upload images from your computer
- 📷 Capture images using your device's camera (mobile/desktop)
- 🔍 Real-time freshness analysis using image processing
- 📊 Detailed analysis results including:
  - Freshness status (Fresh/Rotten)
  - Confidence score
  - Color analysis
  - Texture quality
  - Item categorization
  - Smart recommendations
- 🎯 Support for fruits and vegetables
- 📱 Mobile-friendly interface

## Project Structure

```
daba6165/
├── app.py              # Streamlit frontend application
├── api.py              # FastAPI backend for image analysis
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Requirements

- Python 3.8+
- pip or conda

## Installation

### 1. Clone or navigate to the project directory:
```bash
cd /Users/bala/py/daba6165
```

### 2. Create a virtual environment (recommended):

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Option 1: Run both components

**Terminal 1 - Start the API server:**
```bash
python api.py
```
You should see:
```
Starting Fruit & Vegetable Freshness Detector API...
API will be available at: http://localhost:8000
Interactive docs available at: http://localhost:8000/docs
```

**Terminal 2 - Start the Streamlit app:**
```bash
streamlit run app.py
```
The app will open in your browser at `http://localhost:8501`

### Option 2: Quick setup script (macOS/Linux)

Create a file named `run.sh`:
```bash
#!/bin/bash
# Start API in background
python api.py &
API_PID=$!

# Wait for API to start
sleep 2

# Start Streamlit
streamlit run app.py

# Clean up on exit
trap "kill $API_PID" EXIT
```

Then run:
```bash
chmod +x run.sh
./run.sh
```

## How to Use

1. **Open the Streamlit app** in your browser (usually http://localhost:8501)

2. **Choose an input method:**
   - **Upload Image**: Click "Browse files" to select an image from your device
   - **Capture with Camera**: Click to take a photo using your device's camera

3. **Analyze the image:**
   - Click the "Analyze Image" button
   - Wait for the analysis to complete

4. **View results:**
   - See the original image and analysis results
   - Check freshness status (Fresh/Rotten)
   - Read detailed information about color, texture, and recommendations
   - Get actionable advice on whether to consume or discard the item

## Analysis Criteria

The API analyzes images based on:

- **Color Analysis**: Dominant colors and hue/saturation values
- **Texture Quality**: Surface smoothness and defects (bruises, soft spots)
- **Dark Spots Ratio**: Indicators of decay or rot
- **Item Categorization**: Automatic detection of fruit vs. vegetable and specific item types

## Freshness Scoring

- **80-100**: Very Fresh - Perfect to consume now
- **60-79**: Fresh - Good for next few days
- **40-59**: Aging - Consume soon
- **0-39**: Rotten - Do not consume

## API Documentation

When the API is running, access interactive docs at `http://localhost:8000/docs`

### Endpoints

- **POST `/analyze`** - Analyze an image for freshness
  - Form data: `file` (image file)
  - Returns: Analysis results with freshness status and recommendations

- **GET `/health`** - Health check
  - Returns: `{"status": "ok"}`

- **GET `/`** - API information
  - Returns: API details and available endpoints

## Customization

### Using Your Own API

If you have your own freshness detection API:

1. Edit `app.py` and change the `API_URL`:
   ```python
   API_URL = "https://your-api-endpoint.com"
   ```

2. The API should accept a POST request at `/analyze` with form data containing the image file.

3. Expected response format:
   ```json
   {
     "is_rotten": boolean,
     "status": "FRESH" or "ROTTEN",
     "freshness_score": 0-100,
     "confidence": 0-100,
     "category": "Fruit" or "Vegetable",
     "item_type": "specific item",
     "recommendation": "user-friendly message"
   }
   ```

### Adjusting Analysis Sensitivity

Edit the thresholds in `api.py`:
- `calculate_freshness_score()`: Adjust weight factors
- `analyze_image_quality()`: Change the rotten threshold (currently 40)

## Troubleshooting

### "Cannot connect to API server"
- Make sure the API is running: `python api.py`
- Check that it's running on `http://localhost:8000`
- Verify no firewall is blocking port 8000

### "Error processing image"
- Ensure the image is a valid format (JPG, PNG, BMP)
- Try with a clear, well-lit image
- Check that the image shows the whole fruit/vegetable

### Streamlit not starting
- Verify all dependencies are installed: `pip install -r requirements.txt`
- Try running with: `python -m streamlit run app.py`

### macOS M1/M2 Issues
If you encounter issues with opencv-python on M1/M2 Macs, try:
```bash
pip uninstall opencv-python
pip install opencv-python-headless
```

## Browser Compatibility

- Chrome/Edge: Full support
- Firefox: Full support
- Safari: Basic support (camera input may vary)
- Mobile browsers: Recommended for camera capture

## Performance Tips

- Use images with good lighting
- Capture the full fruit/vegetable in frame
- Resolution: 256x256+ works best
- Internet: Required only for API calls

## Limitations

- Analysis accuracy depends on image quality
- Works best with clear, well-lit images
- Recognizes common fruits and vegetables
- Mobile camera on some devices may need permission grant

## Future Enhancements

- Model-based classification using ML
- Multi-item detection in single image
- Shelf-life estimation
- Batch processing
- API key authentication
- Usage analytics

## License

MIT License

## Support

For issues or questions, check the Streamlit documentation (https://docs.streamlit.io) or FastAPI docs (https://fastapi.tiangolo.com).

---

**Made with ❤️ for fresher produce!**
