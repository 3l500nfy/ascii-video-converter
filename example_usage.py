#!/usr/bin/env python3
"""
Example usage of the ASCII Video/Image Converter Library
"""

import cv2
import numpy as np
from ascii_video_converter import ASCIIConverter, VideoToASCII, ASCIIAnimation

def example_1_image_to_ascii():
    """Example 1: Convert a single image to ASCII art"""
    print("=== Example 1: Image to ASCII ===")
    
    # Create converter
    converter = ASCIIConverter(width=80, height=40)
    
    # Create a simple test image (gradient)
    image = np.zeros((200, 300, 3), dtype=np.uint8)
    for i in range(200):
        for j in range(300):
            image[i, j] = [min(j, 255), min(i, 255), min((i + j) // 2, 255)]
    
    # Convert to ASCII
    ascii_art = converter.image_to_ascii(image)
    
    # Display
    converter.display_ascii(ascii_art)
    
    # Save
    converter.save_ascii_image(ascii_art, "gradient_ascii.png")

def example_2_colored_ascii():
    """Example 2: Convert image to colored ASCII art"""
    print("\n=== Example 2: Colored ASCII ===")
    
    # Create converter with color support
    converter = ASCIIConverter(width=60, height=30, color=True)
    
    # Create a colorful test image
    image = np.zeros((150, 200, 3), dtype=np.uint8)
    for i in range(150):
        for j in range(200):
            image[i, j] = [
                min(int(255 * i / 150), 255),  # Red gradient
                min(int(255 * j / 200), 255),  # Green gradient
                128  # Blue constant
            ]
    
    # Convert to colored ASCII
    colored_ascii = converter.image_to_colored_ascii(image)
    
    # Display (simplified in terminal)
    converter.display_colored_ascii(colored_ascii)
    
    # Save as colored image
    converter.save_colored_ascii_image(colored_ascii, "colored_ascii.png")

def example_3_video_stream():
    """Example 3: Stream video to ASCII in terminal"""
    print("\n=== Example 3: Video Stream ===")
    
    # Create converter
    converter = ASCIIConverter(width=100, height=50)
    video_converter = VideoToASCII(converter, fps=5)
    
    # Create a simple animated video (if you have a video file)
    # video_converter.video_to_ascii_stream("your_video.mp4")
    
    # For demo, create a simple animation
    print("Creating demo animation...")
    animation = ASCIIAnimation(converter)
    
    # Add frames to animation
    for i in range(30):
        # Create moving circle
        frame = np.zeros((100, 150), dtype=np.uint8)
        center_x = 75 + int(50 * np.sin(i * 0.2))
        center_y = 50 + int(30 * np.cos(i * 0.3))
        
        # Draw circle
        cv2.circle(frame, (center_x, center_y), 20, 255, -1)
        
        animation.add_image_frame(frame)
    
    # Play animation
    animation.play_animation(fps=10, loop=False)

def example_4_custom_ascii_chars():
    """Example 4: Using custom ASCII characters"""
    print("\n=== Example 4: Custom ASCII Characters ===")
    
    # Custom ASCII character set
    custom_chars = " .'`^\",:;Il!i><~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"
    
    # Create converter with custom characters
    converter = ASCIIConverter(
        width=80, 
        height=40, 
        ascii_chars=custom_chars,
        invert=True
    )
    
    # Create test image
    image = np.random.randint(0, 255, (100, 150), dtype=np.uint8)
    
    # Convert to ASCII
    ascii_art = converter.image_to_ascii(image)
    
    # Display
    converter.display_ascii(ascii_art)

def example_5_batch_processing():
    """Example 5: Batch process multiple images"""
    print("\n=== Example 5: Batch Processing ===")
    
    converter = ASCIIConverter(width=60, height=40)
    
    # Create multiple test images
    for i in range(5):
        # Create different patterns
        if i == 0:
            image = np.random.randint(0, 255, (100, 150), dtype=np.uint8)
        elif i == 1:
            image = np.zeros((100, 150), dtype=np.uint8)
            cv2.rectangle(image, (20, 20), (130, 80), 255, -1)
        elif i == 2:
            image = np.zeros((100, 150), dtype=np.uint8)
            cv2.circle(image, (75, 50), 30, 255, -1)
        elif i == 3:
            image = np.zeros((100, 150), dtype=np.uint8)
            for x in range(0, 150, 10):
                cv2.line(image, (x, 0), (x, 100), 255, 1)
        else:
            image = np.zeros((100, 150), dtype=np.uint8)
            for y in range(0, 100, 10):
                cv2.line(image, (0, y), (150, y), 255, 1)
        
        # Convert and save
        ascii_art = converter.image_to_ascii(image)
        converter.save_ascii_image(ascii_art, f"batch_image_{i}.png")
        print(f"Saved batch_image_{i}.png")

def example_6_real_image():
    """Example 6: Process a real image (if available)"""
    print("\n=== Example 6: Real Image Processing ===")
    
    # Try to load a real image
    image_paths = [
        "test_image.jpg",
        "test_image.png", 
        "sample.jpg",
        "sample.png"
    ]
    
    converter = ASCIIConverter(width=100, height=50)
    
    for path in image_paths:
        try:
            image = cv2.imread(path)
            if image is not None:
                print(f"Processing {path}...")
                ascii_art = converter.image_to_ascii(image)
                converter.display_ascii(ascii_art)
                converter.save_ascii_image(ascii_art, f"real_{path.replace('.', '_')}.png")
                break
        except Exception as e:
            print(f"Could not process {path}: {e}")
    else:
        print("No real images found. Creating a demo image...")
        # Create a demo image
        demo_image = np.zeros((200, 300, 3), dtype=np.uint8)
        cv2.putText(demo_image, "ASCII ART", (50, 100), cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 3)
        cv2.rectangle(demo_image, (20, 20), (280, 180), (255, 255, 255), 2)
        
        ascii_art = converter.image_to_ascii(demo_image)
        converter.display_ascii(ascii_art)
        converter.save_ascii_image(ascii_art, "demo_ascii.png")

def main():
    """Run all examples"""
    print("ASCII Video/Image Converter Library - Examples")
    print("=" * 50)
    
    try:
        example_1_image_to_ascii()
        example_2_colored_ascii()
        example_3_video_stream()
        example_4_custom_ascii_chars()
        example_5_batch_processing()
        example_6_real_image()
        
        print("\n" + "=" * 50)
        print("All examples completed!")
        print("Check the generated PNG files for results.")
        
    except KeyboardInterrupt:
        print("\nExamples stopped by user")
    except Exception as e:
        print(f"Error running examples: {e}")

if __name__ == "__main__":
    main() 