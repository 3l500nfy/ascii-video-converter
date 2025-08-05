# ASCII Video/Image Converter Library - Complete Package

## 🎯 What We Created

A comprehensive Python library for converting images and videos to ASCII art with moving output support. This library can create both static ASCII art from images and animated ASCII art from videos.

## 📁 Files Created

### Core Library Files
- **`ascii_video_converter.py`** - Main library with all functionality
- **`requirements.txt`** - Python dependencies
- **`README.md`** - Comprehensive documentation

### Example and Test Files
- **`example_usage.py`** - Extensive examples showing all features
- **`simple_test.py`** - Basic test script
- **`setup.sh`** - Automated setup script

### Generated Output Files
- **`test_output.png`** - Sample ASCII art output
- **`gradient_ascii.png`** - Gradient example
- **`colored_ascii.png`** - Colored ASCII example
- **`batch_image_*.png`** - Batch processing examples

## 🚀 Quick Start

### 1. Setup (One-time)
```bash
./setup.sh
```

### 2. Activate Environment
```bash
source ascii_env/bin/activate
```

### 3. Basic Usage
```bash
python simple_test.py
```

## 🎨 Features

### ✅ Image to ASCII
- Convert any image format (JPG, PNG, etc.)
- Adjustable output dimensions
- Custom ASCII character sets
- Invert brightness option

### ✅ Video to ASCII
- Stream videos directly to terminal
- Save individual frames as images
- Adjustable FPS control
- Support for multiple video formats

### ✅ Color Support
- Preserve original image colors
- Generate colored ASCII art
- Save as colored PNG images

### ✅ Animation Support
- Create custom ASCII animations
- Loop and playback control
- Frame-by-frame processing

### ✅ Advanced Features
- Batch processing
- Real-time camera feed
- Custom character sets
- Multiple output formats

## 📖 Usage Examples

### Basic Image Conversion
```python
from ascii_video_converter import ASCIIConverter
import cv2

converter = ASCIIConverter(width=80, height=40)
image = cv2.imread("your_image.jpg")
ascii_art = converter.image_to_ascii(image)
converter.display_ascii(ascii_art)
converter.save_ascii_image(ascii_art, "output.png")
```

### Video Streaming
```python
from ascii_video_converter import ASCIIConverter, VideoToASCII

converter = ASCIIConverter(width=100, height=50)
video_converter = VideoToASCII(converter, fps=10)
video_converter.video_to_ascii_stream("your_video.mp4")
```

### Colored ASCII
```python
converter = ASCIIConverter(width=80, height=40, color=True)
colored_ascii = converter.image_to_colored_ascii(image)
converter.save_colored_ascii_image(colored_ascii, "colored.png")
```

## 🖥️ Command Line Usage

### Convert Image
```bash
python ascii_video_converter.py image.jpg -o output.png -w 100 -h 50
```

### Stream Video
```bash
python ascii_video_converter.py video.mp4 --stream -f 10
```

### Save Video Frames
```bash
python ascii_video_converter.py video.mp4 --frames -o frames_directory
```

### With Color
```bash
python ascii_video_converter.py image.jpg -c -o colored_output.png
```

## 🔧 Configuration Options

### ASCII Character Sets
```python
# Basic
basic = " .:-=+*#%@"

# Detailed
detailed = " .'`^\",:;Il!i><~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"

# Simple
simple = " .#"

# Inverted
inverted = "@%#*+=-:. "
```

### Output Dimensions
```python
# Small terminal
converter = ASCIIConverter(width=40, height=20)

# Medium (default)
converter = ASCIIConverter(width=80, height=40)

# Large terminal
converter = ASCIIConverter(width=120, height=60)
```

## 📊 Performance Tips

1. **Reduce dimensions** for faster processing
2. **Lower FPS** for smoother video playback
3. **Use grayscale** instead of color for better performance
4. **Skip frames** for long videos
5. **Use smaller character sets** for faster rendering

## 🎭 Advanced Features

### Custom Animations
```python
from ascii_video_converter import ASCIIConverter, ASCIIAnimation
import numpy as np
import cv2

converter = ASCIIConverter(width=60, height=30)
animation = ASCIIAnimation(converter)

# Create moving circle
for i in range(30):
    frame = np.zeros((100, 150), dtype=np.uint8)
    center_x = 75 + int(50 * np.sin(i * 0.2))
    center_y = 50 + int(30 * np.cos(i * 0.3))
    cv2.circle(frame, (center_x, center_y), 20, 255, -1)
    animation.add_image_frame(frame)

animation.play_animation(fps=10, loop=True)
```

### Real-time Camera
```python
import cv2
from ascii_video_converter import ASCIIConverter

converter = ASCIIConverter(width=80, height=40)
cap = cv2.VideoCapture(0)  # Use webcam

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        ascii_art = converter.image_to_ascii(frame)
        converter.display_ascii(ascii_art)
except KeyboardInterrupt:
    print("\nStopped by user")
finally:
    cap.release()
```

### Batch Processing
```python
import os
from ascii_video_converter import ASCIIConverter
import cv2

converter = ASCIIConverter(width=80, height=40)

for filename in os.listdir("images/"):
    if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
        image = cv2.imread(f"images/{filename}")
        ascii_art = converter.image_to_ascii(image)
        converter.save_ascii_image(ascii_art, f"output/{filename}_ascii.png")
```

## 🛠️ Dependencies

- **opencv-python**: Image and video processing
- **numpy**: Numerical operations  
- **Pillow**: Image manipulation and saving

## 🎯 Use Cases

1. **Terminal Art**: Create ASCII art for terminal displays
2. **Video Processing**: Convert videos to ASCII for special effects
3. **Image Analysis**: Visualize images in text format
4. **Animation**: Create moving ASCII art
5. **Education**: Teach image processing concepts
6. **Entertainment**: Create retro-style video effects

## 🚀 Getting Started

1. **Clone/Download** the files
2. **Run setup**: `./setup.sh`
3. **Activate environment**: `source ascii_env/bin/activate`
4. **Test**: `python simple_test.py`
5. **Explore examples**: `python example_usage.py`

## 📝 Notes

- The library works best with high-contrast images
- Terminal size affects display quality
- Video processing can be CPU-intensive
- Color support requires terminal compatibility
- Generated PNG files preserve the ASCII art as images

## 🎉 Success!

The library is fully functional and ready to use. You can now convert any image or video to ASCII art with moving output support! 