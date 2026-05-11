#!/bin/bash
# Battle Game Startup Script

echo "🎮 Starting Battle Game..."
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 is required but not installed."
    exit 1
fi

# Install dependencies
echo "📦 Installing Python dependencies..."
pip install -r requirements.txt

# Start server
echo ""
echo "🚀 Starting Flask server on http://localhost:5000"
echo ""
python3 server.py &
SERVER_PID=$!

# Give server time to start
sleep 2

# Start frontend
echo ""
echo "🎨 Starting React frontend on http://localhost:3000"
echo ""
cd battlegame-frontend

if ! command -v npm &> /dev/null; then
    echo "❌ npm is required but not installed."
    kill $SERVER_PID
    exit 1
fi

npm install
npm run dev

# Cleanup
trap "kill $SERVER_PID" EXIT
