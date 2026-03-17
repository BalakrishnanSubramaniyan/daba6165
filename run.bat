@echo off
REM Colors and output for Windows

echo ========================================
echo Fruit ^& Vegetable Freshness Detector
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if dependencies are installed
python -c "import streamlit" >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -q -r requirements.txt
)

echo Environment ready
echo.
echo Starting services...
echo.

REM Start API in background
echo Starting API server...
start python api.py
echo API started in background
timeout /t 3 /nobreak

REM Start Streamlit
echo Starting Streamlit app...
echo.
echo Open your browser to: http://localhost:8501
echo API docs available at: http://localhost:8000/docs
echo.
streamlit run app.py

pause
