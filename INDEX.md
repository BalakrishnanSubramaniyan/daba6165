# 🥬 Fruit & Vegetable Freshness Detector

> A smart web application that analyzes images of fruits and vegetables to determine if they are fresh or rotten.

## 📋 Project Overview

This project provides a complete system for detecting fruit and vegetable freshness through image analysis. It consists of:

- **Frontend:** Streamlit web application with upload and camera capture
- **Backend:** FastAPI server with image analysis engine
- **Analysis:** Computer vision-based freshness detection

### Key Features

✅ **Image Input Methods**
- Upload images from computer
- Capture images using device camera
- Mobile-friendly interface

✅ **Analysis Capabilities**
- Freshness detection (Fresh/Rotten)
- Item categorization (Fruit/Vegetable)
- Color and texture analysis
- Confidence scoring

✅ **User Experience**
- Real-time results
- Actionable recommendations
- Detailed analysis breakdown
- Responsive design

---

## 🚀 Quick Start

### Option 1: Automated Script (Recommended for macOS/Linux)
```bash
chmod +x run.sh
./run.sh
```

### Option 2: Automated Script (Windows)
```bash
run.bat
```

### Option 3: Manual Setup
```bash
# 1. Create virtual environment
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate     # Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Terminal 1 - Start API
python api.py

# 4. Terminal 2 - Start Streamlit
streamlit run app.py

# 5. Open browser
# http://localhost:8501
```

---

## 📁 Project Structure

```
daba6165/
├── app.py                   # Main Streamlit application
├── api.py                   # FastAPI backend server
├── config.py                # Configuration settings
│
├── requirements.txt         # Python dependencies
├── requirements-dev.txt     # Development dependencies
│
├── run.sh                   # Linux/macOS startup script
├── run.bat                  # Windows startup script
│
├── Dockerfile              # Docker container definition
├── docker-compose.yml      # Docker Compose configuration
│
├── .streamlit/             # Streamlit configuration
│   └── config.toml
├── .gitignore              # Git ignore rules
│
└── Documentation/
    ├── README.md           # Full documentation
    ├── QUICKSTART.md       # Quick start guide
    ├── TESTING.md          # Testing procedures
    └── TROUBLESHOOTING.md  # Common issues & solutions
```

---

## 📚 Documentation

### Getting Started
- **[QUICKSTART.md](QUICKSTART.md)** - Get running in 2 minutes
- **[README.md](README.md)** - Complete documentation

### Development & Troubleshooting
- **[TESTING.md](TESTING.md)** - How to verify installation
- **[TROUBLESHOOTING.md](TROUBLESHOOTING.md)** - Common issues & fixes

### Configuration
- **[config.py](config.py)** - Easily adjustable settings

---

## 💻 System Requirements

- **Python:** 3.8 or higher
- **RAM:** 2GB minimum (4GB recommended)
- **Storage:** 500MB for dependencies
- **Browser:** Chrome, Firefox, Edge (Safari has limited support)

---

## 🔧 Tech Stack

### Frontend
- **Streamlit** - Web UI framework
- **Pillow** - Image processing
- **Requests** - HTTP client

### Backend
- **FastAPI** - API framework
- **OpenCV** - Computer vision
- **NumPy** - Numerical computing
- **Uvicorn** - ASGI server

### DevOps
- **Docker** - Containerization
- **Docker Compose** - Multi-container orchestration

---

## 📱 Usage Example

1. **Open the app**
   ```
   http://localhost:8501
   ```

2. **Choose input method**
   - Upload an image OR
   - Capture with camera

3. **Analyze**
   - Click "Analyze Image" button
   - Wait for results (< 2 seconds)

4. **View results**
   - Freshness status
   - Confidence score
   - Color analysis
   - Recommendations

---

## 🔍 How Analysis Works

The image analysis engine evaluates:

1. **Color Analysis**
   - Dominant colors
   - Hue, saturation, brightness values
   - Color patterns indicative of rot

2. **Texture Analysis**
   - Surface smoothness
   - Bruises and soft spots
   - Edge detection variance

3. **Defect Detection**
   - Dark spots ratio
   - Overall blemishing
   - Surface degradation

4. **Scoring**
   - Combines factors using weighted algorithm
   - Produces 0-100 freshness score
   - Determines Fresh/Rotten status

---

## ⚙️ Configuration

### Change API Port
Edit `config.py`:
```python
API_PORT = 9000  # Change from 8000
```

### Adjust Freshness Thresholds
```python
ROTTEN_THRESHOLD = 30  # Lower = more sensitive
VERY_FRESH_THRESHOLD = 85  # Higher = stricter
```

### Customize Analysis Weights
```python
DARK_SPOTS_WEIGHT = 0.6      # Increase emphasis on defects
TEXTURE_WEIGHT = 0.2
SATURATION_WEIGHT = 0.2
```

---

## 🐳 Docker Deployment

### Using Docker Compose (Recommended)
```bash
docker-compose up
```

### Using Docker Directly
```bash
# Build
docker build -t freshness-detector .

# Run
docker run -p 8501:8501 -p 8000:8000 freshness-detector
```

---

## 🧪 Testing

Verify your installation:
```bash
bash
# Run all tests
python test_api.py

# Check dependencies
pip list
```

See [TESTING.md](TESTING.md) for detailed testing procedures.

---

## 🔗 Integration with Your API

Have your own freshness detection API? Easy integration:

1. **Edit `app.py`:**
   ```python
   API_URL = "https://your-api.com"
   ```

2. **Ensure API accepts:**
   ```
   POST /analyze
   Content-Type: multipart/form-data
   Body: file (image)
   ```

3. **Ensure API returns:**
   ```json
   {
     "is_rotten": boolean,
     "status": "FRESH" or "ROTTEN",
     "freshness_score": 0-100,
     "confidence": 0-100,
     "recommendation": "string"
   }
   ```

---

## 🚨 Common Issues

**"Cannot connect to API"**
- Make sure `python api.py` is running
- Check port 8000 is available

**"Module not found"**
- Activate virtual environment
- Run `pip install -r requirements.txt`

**"Camera not working"**
- Grant camera permission in browser
- Try Chrome/Firefox (best compatibility)

See [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for more help.

---

## 📊 Performance

- **Analysis Speed:** 0.5-2 seconds per image
- **Memory Usage:** ~200MB at startup
- **Concurrent Users:** 10+ (depends on hardware)
- **API Response Time:** < 1 second average

---

## 🔐 Security Notes

- All processing happens locally
- No images stored permanently
- No data sent outside your network (unless using external API)
- For production, add authentication and HTTPS

---

## 📈 Roadmap

Future enhancements:
- [ ] Deep learning model integration
- [ ] Multi-item detection per image
- [ ] Shelf-life prediction
- [ ] Batch processing
- [ ] Analytics dashboard
- [ ] Mobile app version
- [ ] Database for results
- [ ] API authentication

---

## 👥 Contributing

To contribute:
1. Fork the project
2. Create a feature branch
3. Make your changes
4. Submit a pull request

---

## 📝 License

MIT License - Feel free to use, modify, and distribute.

---

## 📞 Support

### Documentation Files
- [Complete Guide](README.md)
- [Quick Start](QUICKSTART.md)
- [Testing Guide](TESTING.md)
- [Troubleshooting](TROUBLESHOOTING.md)

### External Resources
- Streamlit Docs: https://docs.streamlit.io
- FastAPI Docs: https://fastapi.tiangolo.com
- OpenCV Docs: https://docs.opencv.org

---

## 🎯 Next Steps

1. **Get Started:** Read [QUICKSTART.md](QUICKSTART.md)
2. **Install:** Follow setup instructions
3. **Test:** Verify installation with [TESTING.md](TESTING.md)
4. **Use:** Start analyzing fruits and vegetables!
5. **Customize:** Modify [config.py](config.py) as needed
6. **Deploy:** Use Docker or your preferred hosting

---

## 🌟 Pro Tips

- 📸 Use good lighting for best results
- 📦 Show the whole item in frame
- 🔄 Try multiple angles for fresh-close items
- 📱 Mobile camera works great
- 💾 Clear browser cache if issues

---

**Made with ❤️ for fresher produce!**

🥬 🍎 🥕 🍊 🍓 🥬
