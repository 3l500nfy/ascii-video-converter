#!/usr/bin/env python3
"""
Stream Movie as ASCII Art
Direct streaming without saving frames
"""

import cv2
import time
from ascii_video_converter import ASCIIConverter, VideoToASCII

def stream_movie_directly(video_path="movie.mp4", fps=25):
    """Stream movie directly as ASCII art"""
    
    print("=== Direct Movie Streaming ===")
    print(f"Streaming: {video_path}")
    print("Press Ctrl+C to stop")
    print()
    
    # Create converter with good dimensions for terminal
    converter = ASCIIConverter(width=120, height=60)
    video_converter = VideoToASCII(converter, fps=fps)
    
    # Stream the video
    video_converter.video_to_ascii_stream(video_path)

def main():
    print("=== ASCII Movie Streamer ===")
    print("This will stream your movie.mp4 directly as ASCII art")
    print()
    
    # Check if movie file exists
    if not os.path.exists("movie.mp4"):
        print("movie.mp4 not found!")
        print("Please make sure the video file is in the current directory.")
        return
    
    # Stream the movie at YouTube-like speed (24-30 fps)
    stream_movie_directly(fps=25)

if __name__ == "__main__":
    import os
    main() 