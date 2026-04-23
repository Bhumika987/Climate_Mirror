echo "🌍 Climate Mirror Deployment Script"
echo "===================================="

# Check Docker is installed or not
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    echo "   Visit: https://docs.docker.com/get-docker/"
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Installing..."
    sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
    sudo chmod +x /usr/local/bin/docker-compose
fi

echo "✅ Docker and Docker Compose are ready"

# Build and run
echo ""
echo "Building Docker image..."
docker-compose build

echo ""
echo "Starting Climate Mirror application..."
docker-compose up -d

echo ""
echo "✅ Deployment complete!"
echo ""
echo "📊 Application is running at: http://localhost:8501"
echo ""
echo "📝 Useful commands:"
echo "   View logs: docker-compose logs -f"
echo "   Stop app: docker-compose down"
echo "   Restart app: docker-compose restart"
echo "   Update app: docker-compose pull && docker-compose up -d"
echo ""
echo "🌐 To deploy to cloud:"
echo "   1. Push to GitHub: git push origin main"
echo "   2. Connect to Railway/Render/AWS"
echo "   3. Set build command: docker-compose up -d"