#!/usr/bin/env python3
"""
Fast ASCII Movie Player
YouTube-like playback speed
"""

import cv2
import time
from ascii_video_converter import ASCIIConverter, VideoToASCII

def play_movie_fast(video_path="movie.mp4", fps=30):
    """Play movie at YouTube-like speed"""
    
    print("=== Fast ASCII Movie Player ===")
    print(f"Playing: {video_path}")
    print(f"Speed: {fps} FPS (YouTube-like)")
    print("Press Ctrl+C to stop")
    print()
    
    # Create converter optimized for speed
    converter = ASCIIConverter(
        width=100,  # Slightly smaller for better performance
        height=50,
        ascii_chars=" .:-=+*#%@"  # Standard character set
    )
    
    video_converter = VideoToASCII(converter, fps=fps)
    
    # Stream the video
    video_converter.video_to_ascii_stream(video_path)

def main():
    print("=== Fast ASCII Movie Player ===")
    print("YouTube-like playback speed")
    print()
    
    # Check if movie file exists
    import os
    if not os.path.exists("movie.mp4"):
        print("movie.mp4 not found!")
        print("Please make sure the video file is in the current directory.")
        return
    
    # Play at YouTube-like speed (30 FPS)
    play_movie_fast(fps=30)

if __name__ == "__main__":
    main() 