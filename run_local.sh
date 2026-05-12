#!/bin/bash
# Local automation runner script

set -e

echo "🚀 Claude Automation Local Runner"
echo "=================================="

# Check if .env exists
if [ ! -f .env ]; then
    echo "❌ .env file not found!"
    echo "Please create .env from .env.example and add your CLAUDE_API_KEY"
    exit 1
fi

# Create virtual environment if needed
if [ ! -d venv ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "📦 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📦 Installing dependencies..."
pip install -q -r requirements.txt

# Run automation
echo ""
echo "▶️  Running automation..."
echo "=================================="
python automation.py

echo ""
echo "✓ Automation complete!"
echo "📁 Generated content is in: generated_content/"
