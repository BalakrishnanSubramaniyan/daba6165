# Troubleshooting Guide

## Common Issues & Solutions

### Issue 1: "Cannot connect to API server"

**Error Message:**
```
❌ Cannot connect to API server
Make sure the API server is running at http://localhost:8000
```

**Solutions:**
1. **Check API is running:**
   ```bash
   ps aux | grep "python api.py"  # macOS/Linux
   tasklist | findstr "python"     # Windows
   ```

2. **Start the API:**
   ```bash
   python api.py
   ```

3. **Check port is available:**
   ```bash
   lsof -i :8000              # macOS/Linux
   netstat -ano | findstr 8000 # Windows
   ```

4. **Kill process using port 8000:**
   ```bash
   # macOS/Linux:
   lsof -ti:8000 | xargs kill -9
   
   # Windows (PowerShell as Admin):
   Get-Process -Id (Get-NetTCPConnection -LocalPort 8000).OwningProcess | Stop-Process -Force
   ```

5. **Check firewall:**
   - Temporarily disable firewall
   - Add exception for localhost:8000

---

### Issue 2: "Error: No module named 'streamlit'"

**Solutions:**
1. **Activate virtual environment:**
   ```bash
   source venv/bin/activate      # macOS/Linux
   venv\Scripts\activate         # Windows
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify installation:**
   ```bash
   pip list | grep streamlit
   python -c "import streamlit; print(streamlit.__version__)"
   ```

4. **Reinstall if needed:**
   ```bash
   pip uninstall streamlit -y
   pip install streamlit==1.28.1
   ```

---

### Issue 3: "ModuleNotFoundError: No module named 'cv2'"

**Solutions:**

**On Mac (especially M1/M2):**
```bash
pip uninstall opencv-python -y
pip install opencv-python-headless==4.8.1.78
```

**On Linux:**
```bash
pip install --upgrade opencv-python
# Or if issues persist:
pip install opencv-contrib-python
```

**On Windows:**
```bash
pip install --upgrade opencv-python
```

**If still failing:**
```bash
pip install --no-cache-dir opencv-python==4.8.1.78
```

---

### Issue 4: "RuntimeError: Failed to initialize OpenGL"

**This usually means:** OpenCV is having display issues (not critical for CLI/API)

**Solutions:**
```bash
# macOS:
brew install opencv

# Or use headless version:
pip uninstall opencv-python -y
pip install opencv-python-headless
```

---

### Issue 5: "PermissionError: [Errno 13] Permission denied: '/dev/null'"

**Solutions:**
```bash
# Make run.sh executable:
chmod +x run.sh

# Run with explicit python:
python3 api.py
python3 -m streamlit run app.py
```

---

### Issue 6: "Port 8501 is already in use"

**Error shows:**
```
OSError: [Errno 48] Address already in use
```

**Solutions:**
1. **Kill existing process:**
   ```bash
   # macOS/Linux:
   lsof -ti:8501 | xargs kill -9
   
   # Windows (PowerShell):
   Get-Process -Id (Get-NetTCPConnection -LocalPort 8501).OwningProcess | Stop-Process -Force
   ```

2. **Use different port:**
   ```bash
   streamlit run app.py --server.port 8502
   ```

3. **Change in config:**
   Edit `.streamlit/config.toml`:
   ```toml
   [server]
   port = 8502
   ```

---

### Issue 7: "Image upload not working"

**Symptoms:**
- Upload button doesn't respond
- No file is shown after selecting

**Solutions:**
1. **Check file format:**
   - Supported: JPG, JPEG, PNG, BMP
   - Not supported: GIF, WEBP, HEIC

2. **Check file size:**
   - Max 10MB (adjust in `config.py` if needed)
   - Compress large images first

3. **Check file validity:**
   ```bash
   file your_image.jpg
   # Should output: JPEG image data
   ```

4. **Browser cache:**
   - Clear browser cache (Ctrl+Shift+Del)
   - Try incognito/private mode
   - Try different browser

---

### Issue 8: "Camera capture not working"

**Symptoms:**
- Camera button shows but nothing happens
- No camera permission prompt

**Solutions:**
1. **Grant camera permission:**
   - Browser should ask, click "Allow"
   - Mobile: Settings > Browser > Camera > Allow

2. **Check browser compatibility:**
   - ✓ Chrome/Edge (recommended)
   - ✓ Firefox
   - ✓ Edge
   - ✗ Safari (limited support)

3. **Try different setup:**
   - Use http (not https) for localhost
   - Try: `http://localhost:8501`
   - Not: `http://127.0.0.1:8501`

4. **Mobile specific:**
   - Use Android Chrome (works best)
   - iPhone Safari may require HTTPS
   - Try Android Firefox as alternative

---

### Issue 9: "Analysis takes too long"

**Symptoms:**
- Spinner keeps spinning > 30 seconds
- No results appear

**Solutions:**
1. **Check API logs:**
   - Look at terminal running `python api.py`
   - See if it's processing

2. **Optimize image size:**
   - Edit `api.py`, line with `cv2.resize`:
   ```python
   image_array = cv2.resize(image_array, (128, 128))  # Faster
   ```

3. **Check image quality:**
   - Try smaller file
   - Try different image format
   - Retake photo with better lighting

4. **System resources:**
   - Close other apps
   - Check CPU usage (`top` or Task Manager)
   - Restart both services

---

### Issue 10: "Bad image analysis results"

**Symptoms:**
- Fresh fruit detected as rotten (or vice versa)
- Incorrect category detected

**This is expected** - the included API uses:
- Basic image analysis
- Color and texture detection
- Not deep learning model

**To improve:**
1. **Use your own ML model:**
   - Edit `api.py` function `analyze_image_quality()`
   - Replace with your trained model

2. **Adjust thresholds:**
   - Edit `api.py` function `calculate_freshness_score()`
   - Change weights in `config.py`

3. **Use production API:**
   - Replace `API_URL` in `app.py`
   - Point to real ML-based service

---

### Issue 11: "Streamlit app won't start"

**Error:**
```
ModuleNotFoundError: No module named 'streamlit'
```

**Or:**
```
Failed to download frontend
```

**Solutions:**
```bash
# Clear Streamlit cache:
streamlit cache clear

# Reinstall:
pip uninstall streamlit -y
pip install streamlit==1.28.1

# Try with verbose output:
streamlit run app.py --logger.level=debug

# Try with different config:
streamlit run app.py --server.runOnSave=false
```

---

### Issue 12: "API returns 500 error"

**Error:**
```json
{"detail": "Internal server error"}
```

**Solutions:**
1. **Check API logs:**
   - Look at terminal output
   - Should show the actual error

2. **Common causes:**
   - Invalid image format
   - Out of memory
   - Corrupted file

3. **Test with simple curl:**
   ```bash
   curl -F "file=@test.jpg" http://localhost:8000/analyze
   ```

4. **Try different image:**
   - Test with smaller image
   - Try different format (JPG vs PNG)

---

### Issue 13: "CORS errors in browser console"

**Browser console shows:**
```
Access to XMLHttpRequest has been blocked by CORS policy
```

**Solutions:**
- Should be fixed already (CORS enabled in `api.py`)
- If still seeing:
  ```bash
  # Check if API is responding:
  curl -I http://localhost:8000/
  
  # Restart both services
  ```

---

### Issue 14: "Python version mismatch"

**Check version:**
```bash
python --version
python3 --version
```

**Requirements:** Python 3.8+

**If using Python 2:**
```bash
# Install Python 3:
brew install python3    # macOS
apt install python3.10  # Linux
# Or download from python.org for Windows
```

---

### Issue 15: "Virtual environment issues"

**Delete and recreate:**
```bash
# Remove old venv:
rm -rf venv

# Create fresh:
python3 -m venv venv

# Activate:
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Install fresh:
pip install -r requirements.txt
```

---

## System-Specific Guides

### macOS Issues

**M1/M2 Chip:**
```bash
# Use ARM64 versions:
pip install --upgrade --force-reinstall opencv-python-headless

# Or use conda:
conda create -n freshness python=3.10
conda activate freshness
conda install opencv numpy pillow
pip install streamlit fastapi uvicorn
```

**Homebrew conflicts:**
```bash
# Check what's installed:
brew list | grep python
brew list | grep opencv

# Clean up:
brew uninstall python opencv
brew autoremove
```

### Windows Issues

**Run as Administrator:**
- Some Python packages need admin rights
- Right-click Command Prompt/PowerShell
- Select "Run as administrator"

**Path issues:**
- Python might not be in PATH
- Use full path: `C:\Python310\python.exe`
- Or reinstall Python with "Add to PATH" checked

### Linux Issues

**Missing system packages:**
```bash
# Ubuntu/Debian:
sudo apt install python3-dev libatlas-base-dev

# Fedora/RHEL:
sudo dnf install python3-devel

# Then reinstall:
pip install --upgrade opencv-python
```

---

## Getting More Help

1. **Check logs:**
   - API Terminal: Look for error messages
   - Browser Console: F12 > Console tab
   - Streamlit logs: If running in terminal

2. **Restart services:**
   ```bash
   # Kill all Python processes (caution!)
   pkill -f "python"
   
   # Or use run.sh/run.bat to restart clean
   ```

3. **Start fresh:**
   ```bash
   # Complete reset:
   rm -rf venv
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

4. **Enable debug mode:**
   - Edit `api.py`: Change log level to DEBUG
   - Edit `app.py`: Add `st.write(response)` to see raw responses

5. **Document the issue:**
   - Screenshots of error
   - Full error message (not just screenshot)
   - Steps to reproduce
   - Python version
   - OS and browser used

---

## Still Stuck?

Try these resources:
- **Streamlit:** https://docs.streamlit.io/knowledge-base/troubleshooting
- **FastAPI:** https://fastapi.tiangolo.com/
- **Python:** https://www.python.org/downloads/
- **OpenCV:** https://docs.opencv.org/

---

**Last Resort - Complete Reinstall:**
```bash
# Backup your code
cp app.py app_backup.py

# Delete everything
rm -rf venv .streamlit __pycache__ *.pyc

# Start over
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run again
./run.sh
```
