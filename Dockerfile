FROM python:3.10-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    libsm6 \
    libxext6 \
    libxrender-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY app.py .
COPY api.py .
COPY config.py .

# Create Streamlit config
RUN mkdir -p ~/.streamlit
RUN echo "\
[server]\n\
headless = true\n\
port = 8501\n\
enableXsrfProtection = false\n\
\n\
[client]\n\
toolbarMode = \"viewer\"\n\
" > ~/.streamlit/config.toml

# Expose ports
EXPOSE 8000 8501

# Run both services
CMD ["sh", "-c", "python api.py & streamlit run app.py"]
