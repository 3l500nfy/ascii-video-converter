# ASCII Video/Image Converter Library

A comprehensive Python library for converting images and videos to ASCII art with moving output support. This library can create both static ASCII art from images and animated ASCII art from videos, with support for colored output and custom character sets.

## Features

- 🖼️ **Image to ASCII**: Convert any image to ASCII art
- 🎬 **Video to ASCII**: Convert videos to moving ASCII art
- 🌈 **Color Support**: Generate colored ASCII art with preserved colors
- 🎨 **Custom Characters**: Use custom ASCII character sets
- 📱 **Real-time Streaming**: Stream video directly to terminal
- 💾 **Save Output**: Save ASCII art as PNG images
- ⚙️ **Configurable**: Adjustable dimensions, FPS, and settings
- 🎭 **Animation Support**: Create custom ASCII animations

## Installation

### Prerequisites

- Python 3.7 or higher
- pip package manager

### Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install opencv-python numpy Pillow
```

## Quick Start

### Basic Image to ASCII

```python
from ascii_video_converter import ASCIIConverter
import cv2

# Create converter
converter = ASCIIConverter(width=80, height=40)

# Load image
image = cv2.imread("your_image.jpg")

# Convert to ASCII
ascii_art = converter.image_to_ascii(image)

# Display in terminal
converter.display_ascii(ascii_art)

# Save as image
converter.save_ascii_image(ascii_art, "output.png")
```

### Video to ASCII Stream

```python
from ascii_video_converter import ASCIIConverter, VideoToASCII

# Create converter
converter = ASCIIConverter(width=100, height=50)
video_converter = VideoToASCII(converter, fps=10)

# Stream video to terminal
video_converter.video_to_ascii_stream("your_video.mp4")
```

### Colored ASCII Art

```python
# Create converter with color support
converter = ASCIIConverter(width=80, height=40, color=True)

# Convert to colored ASCII
colored_ascii = converter.image_to_colored_ascii(image)

# Display (simplified in terminal)
converter.display_colored_ascii(colored_ascii)

# Save as colored image
converter.save_colored_ascii_image(colored_ascii, "colored_output.png")
```

## Command Line Usage

### Convert Image

```bash
python ascii_video_converter.py image.jpg -o output.png -w 100 -h 50
```

### Convert Video

```bash
# Stream to terminal
python ascii_video_converter.py video.mp4 --stream -f 10

# Save individual frames
python ascii_video_converter.py video.mp4 --frames -o frames_directory
```

### With Color

```bash
python ascii_video_converter.py image.jpg -c -o colored_output.png
```

## ASCII Movie Players - Speed Options

### 1. Fast Player (YouTube-like speed)
```bash
python play_movie_fast.py
```
- **Speed**: 30 FPS (like YouTube)
- **Optimized** for smooth playback
- **Best performance**
- **Direct streaming** - No frame saving needed

### 2. Standard Streamer
```bash
python stream_movie.py
```
- **Speed**: 25 FPS (good balance)
- **Standard quality**
- **Direct streaming**

### 3. Frame-based Player
```bash
python play_movie_ascii.py
```
- **Speed**: 15 FPS (slower but more detailed)
- **Uses saved frames**
- **Higher quality** but slower

### Quick Start for Movie Playback
```bash
# Activate environment
source ascii_env/bin/activate

# Play movie at YouTube-like speed
python play_movie_fast.py

# Or use standard streaming
python stream_movie.py
```

## API Reference

### ASCIIConverter Class

Main class for converting images to ASCII art.

#### Constructor

```python
ASCIIConverter(
    width=100,           # Output width in characters
    height=50,           # Output height in characters
    ascii_chars=" .:-=+*#%@",  # Characters to use (dark to light)
    invert=False,        # Invert brightness
    color=False          # Enable color output
)
```

#### Methods

- `image_to_ascii(image)` - Convert image to ASCII string
- `image_to_colored_ascii(image)` - Convert image to colored ASCII
- `display_ascii(ascii_art)` - Display ASCII art in terminal
- `display_colored_ascii(colored_ascii)` - Display colored ASCII art
- `save_ascii_image(ascii_art, filename)` - Save ASCII art as PNG
- `save_colored_ascii_image(colored_ascii, filename)` - Save colored ASCII art

### VideoToASCII Class

Class for converting videos to moving ASCII art.

#### Constructor

```python
VideoToASCII(converter, fps=10)
```

#### Methods

- `video_to_ascii_stream(video_path, output_file=None)` - Stream video to terminal
- `video_to_ascii_frames(video_path, output_dir, start_frame=0, end_frame=None)` - Save individual frames

### ASCIIAnimation Class

Class for creating custom ASCII animations.

#### Methods

- `add_frame(ascii_art)` - Add ASCII frame to animation
- `add_image_frame(image)` - Add image frame to animation
- `play_animation(fps=10, loop=True)` - Play animation
- `save_animation_frames(output_dir)` - Save all frames as images

## Examples

### Example 1: Basic Image Conversion

```python
import cv2
from ascii_video_converter import ASCIIConverter

# Create converter
converter = ASCIIConverter(width=80, height=40)

# Load and convert image
image = cv2.imread("photo.jpg")
ascii_art = converter.image_to_ascii(image)

# Display and save
converter.display_ascii(ascii_art)
converter.save_ascii_image(ascii_art, "photo_ascii.png")
```

### Example 2: Custom Character Set

```python
# Use custom characters for different effects
custom_chars = " .'`^\",:;Il!i><~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"

converter = ASCIIConverter(
    width=80, 
    height=40, 
    ascii_chars=custom_chars,
    invert=True
)
```

### Example 3: Video Processing

```python
from ascii_video_converter import ASCIIConverter, VideoToASCII

# Create converter
converter = ASCIIConverter(width=100, height=50, color=True)
video_converter = VideoToASCII(converter, fps=15)

# Process video
video_converter.video_to_ascii_stream("movie.mp4", "output_frames")
```

### Example 4: Custom Animation

```python
import numpy as np
import cv2
from ascii_video_converter import ASCIIConverter, ASCIIAnimation

# Create converter and animation
converter = ASCIIConverter(width=60, height=30)
animation = ASCIIAnimation(converter)

# Create frames
for i in range(30):
    frame = np.zeros((100, 150), dtype=np.uint8)
    center_x = 75 + int(50 * np.sin(i * 0.2))
    center_y = 50 + int(30 * np.cos(i * 0.3))
    cv2.circle(frame, (center_x, center_y), 20, 255, -1)
    animation.add_image_frame(frame)

# Play animation
animation.play_animation(fps=10, loop=True)
```

## Configuration Options

### ASCII Character Sets

Different character sets for various effects:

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

Adjust dimensions based on your terminal size:

```python
# Small (for small terminals)
converter = ASCIIConverter(width=40, height=20)

# Medium (default)
converter = ASCIIConverter(width=80, height=40)

# Large (for large terminals)
converter = ASCIIConverter(width=120, height=60)
```

## Performance Tips

1. **Reduce dimensions** for faster processing
2. **Lower FPS** for smoother video playback
3. **Use grayscale** instead of color for better performance
4. **Skip frames** for long videos
5. **Use smaller character sets** for faster rendering

## Troubleshooting

### Common Issues

1. **Font not found**: The library will fall back to default font
2. **Video not playing**: Check if OpenCV can read the video format
3. **Poor quality**: Increase dimensions or use better character sets
4. **Slow performance**: Reduce dimensions or FPS

### Error Messages

- `Could not open video`: Check video file path and format
- `Could not load image`: Check image file path and format
- `Font not available`: Install system fonts or use default

## File Structure

```
ascii-video-converter/
├── ascii_video_converter.py    # Main library
├── example_usage.py            # Example scripts
├── simple_test.py              # Basic test script
├── play_movie_fast.py          # Fast movie player (30 FPS)
├── stream_movie.py             # Standard movie streamer (25 FPS)
├── play_movie_ascii.py         # Frame-based player (15 FPS)
├── requirements.txt            # Dependencies
├── setup.sh                    # Automated setup script
├── README.md                   # This file
└── generated_outputs/          # Output directory (created automatically)
```

## Dependencies

- **opencv-python**: Image and video processing
- **numpy**: Numerical operations
- **Pillow**: Image manipulation and saving

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Examples Gallery

Run the example script to see various effects:

```bash
python example_usage.py
```

This will generate several example outputs demonstrating different features of the library.

## Advanced Usage

### Batch Processing

```python
import os
from ascii_video_converter import ASCIIConverter
import cv2

converter = ASCIIConverter(width=80, height=40)

# Process all images in a directory
for filename in os.listdir("images/"):
    if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
        image = cv2.imread(f"images/{filename}")
        ascii_art = converter.image_to_ascii(image)
        converter.save_ascii_image(ascii_art, f"output/{filename}_ascii.png")
```

### Real-time Camera Feed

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

This library provides a complete solution for converting images and videos to ASCII art with extensive customization options and real-time capabilities. 