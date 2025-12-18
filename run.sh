#!/bin/bash

# SmartInvest Quick Start Script

echo "🚀 Starting SmartInvest..."
echo ""

# Check if migrations are needed
if [ ! -f "db.sqlite3" ]; then
    echo "📦 Setting up database..."
    python manage.py migrate
    echo ""
fi

echo "✅ Starting development server..."
echo "📱 Open your browser to: http://127.0.0.1:8000/"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python manage.py runserver
