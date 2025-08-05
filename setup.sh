#!/bin/bash

# Setup script for ASCII Video/Image Converter Library

echo "=== ASCII Video/Image Converter Library Setup ==="
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.7 or higher."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"

# Create virtual environment if it doesn't exist
if [ ! -d "ascii_env" ]; then
    echo "Creating virtual environment..."
    python3 -m venv ascii_env
    echo "✅ Virtual environment created"
else
    echo "✅ Virtual environment already exists"
fi

# Activate virtual environment and install dependencies
echo "Installing dependencies..."
source ascii_env/bin/activate
pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

# Test the installation
echo "Testing installation..."
python simple_test.py

if [ $? -eq 0 ]; then
    echo ""
    echo "🎉 Setup completed successfully!"
    echo ""
    echo "=== Usage Examples ==="
    echo ""
    echo "1. Activate the environment:"
    echo "   source ascii_env/bin/activate"
    echo ""
    echo "2. Run examples:"
    echo "   python example_usage.py"
    echo ""
    echo "3. Convert an image:"
    echo "   python ascii_video_converter.py your_image.jpg -o output.png"
    echo ""
    echo "4. Stream a video:"
    echo "   python ascii_video_converter.py your_video.mp4 --stream"
    echo ""
    echo "5. Save video frames:"
    echo "   python ascii_video_converter.py your_video.mp4 --frames -o frames/"
    echo ""
    echo "=== Quick Start ==="
    echo "source ascii_env/bin/activate"
    echo "python simple_test.py"
else
    echo "❌ Installation test failed"
    exit 1
fi 