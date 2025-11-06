#!/bin/bash

echo "🌸 Hi $(whoami), developer: Dev-Baron. Start date: $(date)..."
echo "========================================"

if [ ! -f "api/app.py" ]; then
    echo "❌ Error: api/app.py not found!"
    echo "Current structure:"
    ls -la
    exit 1
fi

if [ ! -f ".env" ]; then
    echo "❌ Error: .env file not found!"
    exit 1
fi

if [ ! -d "venv" ]; then
    echo "🐍 Creating virtual environment..."
    python3 -m venv venv
fi

echo "🐍 Activating virtual environment..."
source venv/bin/activate

echo "📦 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Функция для graceful shutdown
cleanup() {
    echo ""
    echo "🛑 Shutting down services..."
    kill $API_PID $BOT_PID 2>/dev/null
    exit 0
}

trap cleanup SIGINT SIGTERM

echo "🚀 Starting Japan Words API..."
uvicorn api.app:app --port 8000 --reload &
API_PID=$!

echo "⏳ Waiting for API to start..."
sleep 5

if curl -f http://127.0.0.1:8000/health >/dev/null 2>&1; then
    echo "✅ API started successfully (PID: $API_PID)"
else
    echo "⚠️ API might be starting... trying direct check"
    curl http://127.0.0.1:8000/health || echo "Health check failed, but continuing..."
fi

echo "🤖 Starting Japan Words Bot..."
python3 main.py &
BOT_PID=$!

echo "✅ Bot started successfully (PID: $BOT_PID)"
echo ""
echo "🌐 API: http://localhost:8000"
echo "🔍 Health: http://localhost:8000/health"
echo ""
echo "Press Ctrl+C to stop all services"

wait -n
cleanup