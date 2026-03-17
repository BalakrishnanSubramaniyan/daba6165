# Quick Start Guide

## 🚀 Get Started in 2 Minutes

### macOS/Linux:

1. **Navigate to project directory:**
   ```bash
   cd /Users/bala/py/daba6165
   ```

2. **Run the startup script:**
   ```bash
   chmod +x run.sh
   ./run.sh
   ```

3. **Open your browser to** `http://localhost:8501`

That's it! Start analyzing fruits and vegetables. 🥬

---

## 🪟 Windows:

1. **Navigate to project directory:**
   ```
   cd C:\path\to\daba6165
   ```

2. **Double-click** `run.bat`

3. **Open your browser to** `http://localhost:8501`

---

## Manual Setup (All Platforms):

### Step 1: Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Start API (Terminal 1)
```bash
python api.py
```

### Step 4: Start App (Terminal 2)
```bash
streamlit run app.py
```

### Step 5: Open Browser
Go to `http://localhost:8501`

---

## First Test

1. **Prepare an image** of a fruit or vegetable
   - Use your phone camera
   - Use an uploaded image
   - Use a test image

2. **Upload or capture** the image in the app

3. **Click "Analyze Image"**

4. **View results!**

---

## Troubleshooting

**API won't start?**
- Check Python is installed: `python --version`
- Try: `python3 api.py`
- Port 8000 might be in use, kill it or change in config.py

**Streamlit error?**
- Reinstall: `pip install --upgrade streamlit`
- Clear cache: `streamlit cache clear`

**Image not analyzing?**
- Try a clearer, well-lit image
- Check image is real JPG/PNG (not corrupted)
- Look at API logs for specific errors

**Can't access localhost?**
- Make sure port 8501 and 8000 aren't blocked
- Try: `http://127.0.0.1:8501`

---

## Pro Tips

- 📸 Use natural lighting for best results
- 📦 Show the whole item in frame
- 🔄 Crop/resize images if too large
- 🌐 Works on mobile browser with camera access
- 💾 Results aren't saved, refresh for new analysis

---

## Next Steps

- Read [README.md](README.md) for detailed documentation
- Check API docs at `http://localhost:8000/docs`
- Customize analysis in [api.py](api.py)
- Adjust thresholds in [config.py](config.py)

Happy detecting! 🥬✨
