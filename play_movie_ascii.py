#!/usr/bin/env python3
"""
Play ASCII Movie Frames Animation
"""

import os
import time
import glob
from PIL import Image
import numpy as np
from ascii_video_converter import ASCIIConverter

def extract_ascii_from_png(png_file):
    """Extract ASCII art from PNG file by reading the image and converting back"""
    
    try:
        # Read the PNG image
        img = Image.open(png_file)
        img_array = np.array(img)
        
        # Convert back to ASCII (simplified version)
        height, width = img_array.shape[:2]
        
        # Create ASCII art from the image
        ascii_art = ""
        for y in range(0, height, 8):  # Sample every 8 pixels for better resolution
            line = ""
            for x in range(0, width, 4):  # Sample every 4 pixels for better resolution
                if y < height and x < width:
                    # Get pixel value (assuming grayscale)
                    if len(img_array.shape) == 3:
                        pixel = img_array[y, x]
                        if len(pixel) >= 3:
                            # Convert RGB to grayscale
                            gray = int(0.299 * pixel[0] + 0.587 * pixel[1] + 0.114 * pixel[2])
                        else:
                            gray = pixel[0]
                    else:
                        gray = img_array[y, x]
                    
                    # Map to ASCII character with better contrast
                    if gray < 30:
                        line += " "
                    elif gray < 60:
                        line += "."
                    elif gray < 90:
                        line += ":"
                    elif gray < 120:
                        line += "="
                    elif gray < 150:
                        line += "+"
                    elif gray < 180:
                        line += "*"
                    else:
                        line += "#"
                else:
                    line += " "
            ascii_art += line + "\n"
        
        return ascii_art
        
    except Exception as e:
        print(f"Error reading {png_file}: {e}")
        return None

def play_ascii_movie(frames_dir="movie_ascii_frames", fps=10):
    """Play ASCII movie frames as animation"""
    
    # Get all frame files
    frame_files = sorted(glob.glob(os.path.join(frames_dir, "frame_*.png")))
    
    if not frame_files:
        print(f"No frame files found in {frames_dir}")
        return
    
    print(f"Found {len(frame_files)} frames")
    print("Playing ASCII movie... (Press Ctrl+C to stop)")
    print("Loading frames...")
    
    # Pre-load all ASCII frames
    ascii_frames = []
    for i, frame_file in enumerate(frame_files):
        if i % 50 == 0:  # Show progress every 50 frames
            print(f"Loading frame {i+1}/{len(frame_files)}")
        
        ascii_art = extract_ascii_from_png(frame_file)
        if ascii_art:
            ascii_frames.append(ascii_art)
    
    if not ascii_frames:
        print("No valid ASCII frames loaded!")
        return
    
    print(f"Loaded {len(ascii_frames)} frames successfully!")
    print("Starting playback...")
    time.sleep(1)
    
    # Calculate frame delay
    frame_delay = 1.0 / fps
    
    # Create converter for display
    converter = ASCIIConverter(width=100, height=50)
    
    try:
        while True:  # Loop the movie
            for i, ascii_art in enumerate(ascii_frames):
                # Display the frame
                converter.display_ascii(ascii_art)
                
                # Show frame counter
                print(f"\nFrame {i+1}/{len(ascii_frames)} - Press Ctrl+C to stop")
                
                # Wait for next frame
                time.sleep(frame_delay)
                
    except KeyboardInterrupt:
        print("\nMovie stopped by user")

def create_simple_animation():
    """Create a simple ASCII animation as fallback"""
    
    converter = ASCIIConverter(width=80, height=40)
    
    print("Creating simple ASCII animation...")
    print("Press Ctrl+C to stop")
    
    try:
        frame = 0
        while True:
            # Create a moving pattern
            ascii_art = ""
            for i in range(40):
                line = ""
                for j in range(80):
                    # Create wave pattern
                    wave = int(20 * np.sin((i + frame * 0.5) * 0.2) + 
                              20 * np.cos((j + frame * 0.3) * 0.3))
                    wave = (wave + frame) % 10
                    
                    if wave < 2:
                        line += " "
                    elif wave < 4:
                        line += "."
                    elif wave < 6:
                        line += ":"
                    elif wave < 8:
                        line += "="
                    else:
                        line += "#"
                ascii_art += line + "\n"
            
            converter.display_ascii(ascii_art)
            print(f"\nFrame {frame} - Press Ctrl+C to stop")
            time.sleep(0.1)  # 10 FPS
            frame += 1
            
    except KeyboardInterrupt:
        print("\nAnimation stopped by user")

def main():
    print("=== ASCII Movie Player ===")
    print("This will play the ASCII frames from your movie.mp4")
    print()
    
    # Check if frames directory exists
    if not os.path.exists("movie_ascii_frames"):
        print("No movie_ascii_frames directory found.")
        print("Creating a simple ASCII animation instead...")
        create_simple_animation()
        return
    
    # Check if we have frame files
    frame_files = glob.glob(os.path.join("movie_ascii_frames", "frame_*.png"))
    if not frame_files:
        print("No frame files found in movie_ascii_frames directory.")
        print("Creating a simple ASCII animation instead...")
        create_simple_animation()
        return
    
    print(f"Found {len(frame_files)} frame files")
    
    # Play the movie
    play_ascii_movie(fps=15)  # 15 FPS for smooth playback

if __name__ == "__main__":
    main() 