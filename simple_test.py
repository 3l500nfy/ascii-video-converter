#!/usr/bin/env python3
"""
Simple test script for ASCII Video/Image Converter Library
"""

import cv2
import numpy as np
from ascii_video_converter import ASCIIConverter

def main():
    print("=== Simple ASCII Converter Test ===")
    
    # Create converter
    converter = ASCIIConverter(width=60, height=30)
    
    # Create a simple test image
    print("Creating test image...")
    image = np.zeros((100, 150), dtype=np.uint8)
    
    # Draw a simple pattern
    cv2.rectangle(image, (20, 20), (130, 80), 255, -1)
    cv2.circle(image, (75, 50), 25, 128, -1)
    cv2.putText(image, "TEST", (50, 55), cv2.FONT_HERSHEY_SIMPLEX, 1, 255, 2)
    
    # Convert to ASCII
    print("Converting to ASCII...")
    ascii_art = converter.image_to_ascii(image)
    
    # Display
    print("Displaying ASCII art:")
    print("-" * 40)
    converter.display_ascii(ascii_art, clear_screen=False)
    print("-" * 40)
    
    # Save
    print("Saving as PNG...")
    converter.save_ascii_image(ascii_art, "test_output.png")
    
    print("Test completed! Check test_output.png")

if __name__ == "__main__":
    main() 