FROM python:3.11-slim

# Set environment variables for Python and Streamlit
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    STREAMLIT_SERVER_PORT=7860 \
    STREAMLIT_SERVER_ADDRESS=0.0.0.0 \
    STREAMLIT_SERVER_HEADLESS=true \
    STREAMLIT_BROWSER_GATHER_USAGE_STATS=false

# Create a non-root user with UID 1000 for Hugging Face Spaces compatibility
RUN useradd -m -u 1000 user

# Set the working directory
WORKDIR /app

# Copy requirements.txt first to leverage Docker layer caching
COPY --chown=user:user requirements.txt /app/requirements.txt

# Install dependencies using pip and --no-cache-dir to optimize image size
RUN pip install --no-cache-dir -r /app/requirements.txt

# Copy the entire project into the container
COPY --chown=user:user . /app

# Switch to the non-root user
USER user

# Expose port 7860
EXPOSE 7860

# Start the Streamlit application
CMD ["streamlit", "run", "streamlit_app.py", "--server.port=7860", "--server.address=0.0.0.0"]
