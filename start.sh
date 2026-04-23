echo "🚀 Starting Climate Mirror Application..."

# Start Ollama in background
echo "Starting Ollama..."
ollama serve &

# Wait for Ollama to be ready
echo "Waiting for Ollama to start..."
sleep 15

# Check if Ollama is running
if curl -s http://localhost:11434/api/tags > /dev/null; then
    echo "✅ Ollama is running"
    
    # Check if model exists
    MODEL_EXISTS=$(curl -s http://localhost:11434/api/tags | grep -o "llama3.2:3b" || echo "")
    
    if [ -z "$MODEL_EXISTS" ]; then
        echo "Downloading llama3.2:3b model..."
        ollama pull llama3.2:3b
        echo "✅ Model downloaded"
    else
        echo "✅ Model already exists"
    fi
else
    echo "⚠️ Ollama not responding, running in fallback mode"
fi

# Check and create models if needed
if [ ! -f "models/cluster_model.pkl" ]; then
    echo "Creating ML models..."
    python setup_models.py || echo "⚠️ Could not create models, will use fallback"
fi

# Start Streamlit
echo "Starting Streamlit app..."
echo "📊 App will be available at: http://localhost:8501"
exec streamlit run streamlit_app.py \
    --server.port=8501 \
    --server.address=0.0.0.0 \
    --server.headless=true \
    --browser.serverAddress="0.0.0.0" \
    --server.enableCORS=false \
    --server.enableXsrfProtection=false