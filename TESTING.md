# Testing Guide

## Verifying Your Installation

Before using the application, verify everything is set up correctly:

### 1. Check Python Installation
```bash
python3 --version  # Should be 3.8+
```

### 2. Verify Virtual Environment
```bash
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows
```

### 3. Test Dependencies
```bash
python -c "import streamlit; print('Streamlit OK')"
python -c "import fastapi; print('FastAPI OK')"
python -c "import cv2; print('OpenCV OK')"
python -c "import numpy; print('NumPy OK')"
```

### 4. Test API
```bash
# Terminal 1: Start API
python api.py

# Terminal 2: Test API health
curl http://localhost:8000/health
# Should return: {"status":"ok"}
```

### 5. Test Streamlit
```bash
# In Terminal 2
streamlit run app.py

# Open: http://localhost:8501
```

---

## Unit Tests

Create a `test_api.py` file to test the API:

```python
import requests
import json
from PIL import Image
import io

# Create a test image
img = Image.new('RGB', (100, 100), color='red')
img_bytes = io.BytesIO()
img.save(img_bytes, format='PNG')
img_bytes.seek(0)

# Test analyze endpoint
files = {'file': ('test.png', img_bytes, 'image/png')}
response = requests.post('http://localhost:8000/analyze', files=files)

print("Status Code:", response.status_code)
print("Response:", json.dumps(response.json(), indent=2))

# Verify response format
if response.status_code == 200:
    data = response.json()
    required_fields = [
        'is_rotten', 'status', 'freshness_score', 'confidence',
        'category', 'item_type', 'recommendation'
    ]
    
    missing = [f for f in required_fields if f not in data]
    if missing:
        print(f"Missing fields: {missing}")
    else:
        print("✓ All required fields present")
```

Run it with:
```bash
python test_api.py
```

---

## Browser Testing

### Desktop Chrome/Firefox:
1. Navigate to `http://localhost:8501`
2. Should see the Streamlit UI
3. Try uploading an image
4. Click "Analyze Image"
5. Should see results

### Mobile Browser:
1. Find your computer's IP: `ipconfig getifaddr en0` (macOS) or `ipconfig` (Windows)
2. On mobile, navigate to: `http://<your-ip>:8501`
3. Try the camera capture feature
4. Test uploading from gallery

---

## Integration Test

Test the full flow:

```bash
# 1. Terminal 1: Start API
python api.py

# 2. Terminal 2: Start Streamlit
streamlit run app.py

# 3. Manual Testing:
# - Go to http://localhost:8501
# - Upload a test image
# - Click analyze
# - Verify results appear
# - Try camera capture
# - Take a photo
# - Click analyze again
```

---

## Performance Testing

### API Response Time
```bash
time curl -X POST -F "file=@test_image.jpg" http://localhost:8000/analyze
```

Should respond in < 2 seconds.

### Load Testing (Optional)
Install Apache Bench:
```bash
# macOS
brew install httpd

# Then
ab -n 100 -c 10 http://localhost:8000/health
```

---

## Debugging

### Enable Debug Logging
Edit `api.py` and change:
```python
logging.basicConfig(level=logging.DEBUG)  # Change from INFO
```

### Check API Logs
The API will output analysis details like:
```
INFO:     Started server process [12345]
INFO:     Analysis complete: FRESH
INFO:     Application startup complete [uvicorn]
```

### Streamlit Debug Info
Add to `app.py`:
```python
import streamlit as st
st.write(st.session_state)  # See session state
```

---

## Common Issues & Tests

### Issue: API won't start
**Test:**
```bash
python api.py
# Should show: "Starting Fruit & Vegetable Freshness Detector API..."
```

### Issue: Streamlit won't connect to API
**Test:**
```bash
curl http://localhost:8000/
# Should return API info JSON
```

### Issue: Image upload fails
**Test:**
1. Check file is < 10MB
2. Try different format (JPG vs PNG)
3. Verify image isn't corrupted:
   ```bash
   file test_image.jpg
   ```

### Issue: Camera capture not working
**Test:**
1. Give browser camera permission
2. Try different browser
3. Check browser supports getUserMedia API

---

## Browser Console Debugging

Open browser Developer Tools (F12) and check:
- **Console**: Any JavaScript errors?
- **Network**: API calls completing?
- **Application**: Session state intact?

---

## Performance Optimization Tests

If app is slow:

1. **Image Size**: Edit `api.py`
   ```python
   image_array = cv2.resize(image_array, (128, 128))  # Smaller
   ```

2. **Batch Processing**: Test with multiple images

3. **Cache Results**: Add to `app.py`
   ```python
   @st.cache_data
   def analyze_cached(file):
       # ...
   ```

---

## Automated Test Script

Save as `test_all.sh`:

```bash
#!/bin/bash

echo "Testing Fruit & Vegetable Freshness Detector"
echo "=============================================="

# Start API
echo "Starting API..."
python api.py &
API_PID=$!
sleep 3

# Test API health
echo -n "Testing API health... "
if curl -s http://localhost:8000/health > /dev/null; then
    echo "✓"
else
    echo "✗ API not responding"
    kill $API_PID
    exit 1
fi

# Test API docs
echo -n "Testing API docs... "
if curl -s http://localhost:8000/docs > /dev/null; then
    echo "✓"
else
    echo "✗ API docs not available"
fi

# Stop API
kill $API_PID
echo "✓ All tests passed!"
```

Run with:
```bash
chmod +x test_all.sh
./test_all.sh
```

---

## Verification Checklist

Run through this checklist:

- [ ] Python 3.8+ installed
- [ ] Virtual environment created and activated
- [ ] Dependencies installed (`pip list` shows all packages)
- [ ] API starts without errors
- [ ] API responds to health check
- [ ] Streamlit starts without errors
- [ ] Web UI loads in browser
- [ ] Image upload works
- [ ] Camera capture works (on supported device)
- [ ] Analyze button triggers API call
- [ ] Results display correctly
- [ ] API response includes all required fields

If all checks pass, you're ready to use the application!

---

## Getting Help

If tests fail:

1. **Check error messages** carefully
2. **Review logs** in terminal
3. **Try manual steps** to isolate issue
4. **Search** error message online
5. **Try on different:**
   - Browser
   - Device
   - Network (WiFi vs USB)
   - Python version

---

Need help? Check:
- [README.md](README.md) - Full documentation
- [QUICKSTART.md](QUICKSTART.md) - Quick setup
- Streamlit Docs: https://docs.streamlit.io
- FastAPI Docs: https://fastapi.tiangolo.com
