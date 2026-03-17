#!/bin/bash

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}Fruit & Vegetable Freshness Detector${NC}"
echo -e "${BLUE}========================================${NC}"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo -e "${YELLOW}Creating virtual environment...${NC}"
    python3 -m venv venv
fi

# Activate virtual environment
echo -e "${YELLOW}Activating virtual environment...${NC}"
source venv/bin/activate

# Check if dependencies are installed
if ! python -c "import streamlit" 2>/dev/null; then
    echo -e "${YELLOW}Installing dependencies...${NC}"
    pip install -q -r requirements.txt
fi

echo -e "${GREEN}✓ Environment ready${NC}"
echo ""
echo -e "${BLUE}Starting services...${NC}"
echo ""

# Start API in background
echo -e "${YELLOW}Starting API server...${NC}"
python api.py &
API_PID=$!
echo -e "${GREEN}✓ API PID: $API_PID${NC}"

# Wait for API to start
sleep 3

# Check if API is running
if ! curl -s http://localhost:8000/health > /dev/null 2>&1; then
    echo -e "${YELLOW}⚠ Waiting for API to start...${NC}"
    sleep 2
fi

# Start Streamlit
echo -e "${YELLOW}Starting Streamlit app...${NC}"
echo ""
echo -e "${GREEN}Open your browser to: http://localhost:8501${NC}"
echo -e "${GREEN}API docs available at: http://localhost:8000/docs${NC}"
echo ""
streamlit run app.py

# Cleanup on exit
trap "kill $API_PID 2>/dev/null; echo 'Stopped services'" EXIT
