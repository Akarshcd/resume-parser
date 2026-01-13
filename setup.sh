#!/bin/bash

echo "🚀 Resume Parser Setup Script"
echo "=============================="
echo ""

# Check if virtual environment exists
if [ ! -d "ml-env" ]; then
    echo "❌ Virtual environment 'ml-env' not found!"
    echo "Creating virtual environment..."
    python3 -m venv ml-env
fi

# Activate virtual environment
echo "📦 Activating virtual environment..."
source ml-env/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Download spaCy model
echo "⬇️  Downloading spaCy English model..."
python -m spacy download en_core_web_sm

# Create necessary directories
echo "📁 Creating directories..."
mkdir -p data/raw_resumes
mkdir -p data/labeled/raw_text
mkdir -p data/training
mkdir -p models

echo ""
echo "✅ Setup complete!"
echo ""
echo "📋 Next steps:"
echo "1. Place PDF resumes in: data/raw_resumes/"
echo "2. Run: python src/preprocess.py"
echo "3. Run: python src/setup_label_studio.py"
echo "4. Run: label-studio start"
echo "5. Follow the README.md for annotation guide"
echo ""
echo "📖 Read ANNOTATION_GUIDE.md before starting annotation"
echo ""
