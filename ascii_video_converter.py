#!/usr/bin/env python3
"""
ASCII Video/Image Converter Library
Converts video frames and images to ASCII art with moving output support
"""

import cv2
import numpy as np
import os
import sys
import time
from PIL import Image, ImageDraw, ImageFont
import argparse
from typing import List, Tuple, Optional
import threading
import queue

class ASCIIConverter:
    """Main class for converting images/videos to ASCII art"""
    
    def __init__(self, width: int = 100, height: int = 50, 
                 ascii_chars: str = " .:-=+*#%@", 
                 invert: bool = False, 
                 color: bool = False):
        """
        Initialize ASCII converter
        
        Args:
            width: Output width in characters
            height: Output height in characters  
            ascii_chars: Characters to use for ASCII art (dark to light)
            invert: Invert brightness
            color: Enable color output
        """
        self.width = width
        self.height = height
        self.ascii_chars = ascii_chars if not invert else ascii_chars[::-1]
        self.invert = invert
        self.color = color
        self.font_size = 10
        self.font = None
        
        # Initialize font for PIL if color mode
        if self.color:
            try:
                self.font = ImageFont.truetype("Courier.ttf", self.font_size)
            except:
                try:
                    self.font = ImageFont.truetype("/System/Library/Fonts/Monaco.ttf", self.font_size)
                except:
                    self.font = ImageFont.load_default()
    
    def resize_image(self, image: np.ndarray) -> np.ndarray:
        """Resize image to target dimensions"""
        aspect_ratio = image.shape[1] / image.shape[0]
        new_width = int(self.height * aspect_ratio * 2)  # *2 for character aspect ratio
        
        if new_width > self.width:
            new_width = self.width
            new_height = int(self.width / aspect_ratio / 2)
        else:
            new_height = self.height
            
        return cv2.resize(image, (new_width, new_height))
    
    def image_to_ascii(self, image: np.ndarray) -> str:
        """Convert image to ASCII string"""
        # Convert to grayscale
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        else:
            gray = image
            
        # Resize image
        resized = self.resize_image(gray)
        
        # Convert to ASCII
        ascii_art = ""
        for row in resized:
            for pixel in row:
                # Map pixel value to ASCII character
                char_index = int(pixel / 255 * (len(self.ascii_chars) - 1))
                ascii_art += self.ascii_chars[char_index]
            ascii_art += "\n"
            
        return ascii_art
    
    def image_to_colored_ascii(self, image: np.ndarray) -> List[List[Tuple[str, Tuple[int, int, int]]]]:
        """Convert image to colored ASCII with color information"""
        # Resize image
        resized = self.resize_image(image)
        
        # Convert BGR to RGB
        rgb_image = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)
        gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
        
        # Convert to ASCII with color
        ascii_art = []
        for i, row in enumerate(gray):
            ascii_row = []
            for j, pixel in enumerate(row):
                # Map pixel value to ASCII character
                char_index = int(pixel / 255 * (len(self.ascii_chars) - 1))
                char = self.ascii_chars[char_index]
                
                # Get color from original image
                color = tuple(rgb_image[i, j])
                ascii_row.append((char, color))
            ascii_art.append(ascii_row)
            
        return ascii_art
    
    def display_ascii(self, ascii_art: str, clear_screen: bool = True):
        """Display ASCII art on terminal"""
        if clear_screen:
            os.system('cls' if os.name == 'nt' else 'clear')
        print(ascii_art, end='', flush=True)
    
    def display_colored_ascii(self, ascii_art: List[List[Tuple[str, Tuple[int, int, int]]]], 
                            clear_screen: bool = True):
        """Display colored ASCII art (simplified for terminal)"""
        if clear_screen:
            os.system('cls' if os.name == 'nt' else 'clear')
        
        for row in ascii_art:
            for char, color in row:
                # Simplified color output (you can enhance this)
                print(char, end='')
            print()
    
    def save_ascii_image(self, ascii_art: str, filename: str, 
                        bg_color: str = "black", text_color: str = "white"):
        """Save ASCII art as an image file"""
        # Calculate image dimensions
        lines = ascii_art.strip().split('\n')
        max_width = max(len(line) for line in lines)
        height = len(lines)
        
        # Create PIL image
        img_width = max_width * self.font_size
        img_height = height * self.font_size
        
        image = Image.new('RGB', (img_width, img_height), bg_color)
        draw = ImageDraw.Draw(image)
        
        # Draw ASCII characters
        y = 0
        for line in lines:
            draw.text((0, y), line, fill=text_color, font=self.font)
            y += self.font_size
        
        # Save image
        image.save(filename)
        print(f"ASCII art saved as {filename}")
    
    def save_colored_ascii_image(self, ascii_art: List[List[Tuple[str, Tuple[int, int, int]]]], 
                                filename: str):
        """Save colored ASCII art as an image file"""
        if not self.font:
            print("Font not available for colored output")
            return
            
        height = len(ascii_art)
        width = len(ascii_art[0]) if height > 0 else 0
        
        # Create PIL image
        img_width = width * self.font_size
        img_height = height * self.font_size
        
        image = Image.new('RGB', (img_width, img_height), (0, 0, 0))
        draw = ImageDraw.Draw(image)
        
        # Draw colored ASCII characters
        for i, row in enumerate(ascii_art):
            for j, (char, color) in enumerate(row):
                x = j * self.font_size
                y = i * self.font_size
                draw.text((x, y), char, fill=color, font=self.font)
        
        # Save image
        image.save(filename)
        print(f"Colored ASCII art saved as {filename}")


class VideoToASCII:
    """Class for converting videos to moving ASCII art"""
    
    def __init__(self, converter: ASCIIConverter, fps: int = 10):
        """
        Initialize video converter
        
        Args:
            converter: ASCIIConverter instance
            fps: Target frames per second for output
        """
        self.converter = converter
        self.fps = fps
        self.frame_delay = 1.0 / fps
        
    def video_to_ascii_stream(self, video_path: str, output_file: Optional[str] = None):
        """Convert video to streaming ASCII art"""
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            print(f"Error: Could not open video {video_path}")
            return
        
        frame_count = 0
        start_time = time.time()
        
        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                
                frame_count += 1
                
                # Convert frame to ASCII
                if self.converter.color:
                    ascii_frame = self.converter.image_to_colored_ascii(frame)
                    self.converter.display_colored_ascii(ascii_frame)
                else:
                    ascii_frame = self.converter.image_to_ascii(frame)
                    self.converter.display_ascii(ascii_frame)
                
                # Control frame rate
                elapsed = time.time() - start_time
                target_time = frame_count * self.frame_delay
                if elapsed < target_time:
                    time.sleep(target_time - elapsed)
                
                # Save frame if output file specified
                if output_file:
                    frame_filename = f"{output_file}_frame_{frame_count:04d}.png"
                    if self.converter.color:
                        self.converter.save_colored_ascii_image(ascii_frame, frame_filename)
                    else:
                        self.converter.save_ascii_image(ascii_frame, frame_filename)
                        
        except KeyboardInterrupt:
            print("\nVideo playback stopped by user")
        finally:
            cap.release()
    
    def video_to_ascii_frames(self, video_path: str, output_dir: str, 
                             start_frame: int = 0, end_frame: Optional[int] = None):
        """Convert video to individual ASCII frame images"""
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            print(f"Error: Could not open video {video_path}")
            return
        
        # Create output directory
        os.makedirs(output_dir, exist_ok=True)
        
        frame_count = 0
        saved_count = 0
        
        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                
                frame_count += 1
                
                # Skip frames before start_frame
                if frame_count < start_frame:
                    continue
                
                # Stop at end_frame
                if end_frame and frame_count > end_frame:
                    break
                
                # Convert frame to ASCII
                if self.converter.color:
                    ascii_frame = self.converter.image_to_colored_ascii(frame)
                    filename = os.path.join(output_dir, f"frame_{saved_count:04d}.png")
                    self.converter.save_colored_ascii_image(ascii_frame, filename)
                else:
                    ascii_frame = self.converter.image_to_ascii(frame)
                    filename = os.path.join(output_dir, f"frame_{saved_count:04d}.png")
                    self.converter.save_ascii_image(ascii_frame, filename)
                
                saved_count += 1
                print(f"Saved frame {saved_count}")
                
        finally:
            cap.release()
            print(f"Saved {saved_count} frames to {output_dir}")


class ASCIIAnimation:
    """Class for creating animated ASCII art"""
    
    def __init__(self, converter: ASCIIConverter):
        self.converter = converter
        self.frames = []
    
    def add_frame(self, ascii_art: str):
        """Add a frame to the animation"""
        self.frames.append(ascii_art)
    
    def add_image_frame(self, image: np.ndarray):
        """Add an image frame to the animation"""
        if self.converter.color:
            ascii_frame = self.converter.image_to_colored_ascii(image)
            self.frames.append(ascii_frame)
        else:
            ascii_frame = self.converter.image_to_ascii(image)
            self.frames.append(ascii_frame)
    
    def play_animation(self, fps: int = 10, loop: bool = True):
        """Play the animation"""
        frame_delay = 1.0 / fps
        
        try:
            while True:
                for frame in self.frames:
                    if isinstance(frame, str):
                        self.converter.display_ascii(frame)
                    else:
                        self.converter.display_colored_ascii(frame)
                    
                    time.sleep(frame_delay)
                
                if not loop:
                    break
                    
        except KeyboardInterrupt:
            print("\nAnimation stopped by user")
    
    def save_animation_frames(self, output_dir: str):
        """Save all animation frames as images"""
        os.makedirs(output_dir, exist_ok=True)
        
        for i, frame in enumerate(self.frames):
            if isinstance(frame, str):
                filename = os.path.join(output_dir, f"frame_{i:04d}.png")
                self.converter.save_ascii_image(frame, filename)
            else:
                filename = os.path.join(output_dir, f"frame_{i:04d}.png")
                self.converter.save_colored_ascii_image(frame, filename)


def main():
    """Main function for command line usage"""
    parser = argparse.ArgumentParser(description="Convert images/videos to ASCII art")
    parser.add_argument("input", help="Input image or video file")
    parser.add_argument("-o", "--output", help="Output file or directory")
    parser.add_argument("-w", "--width", type=int, default=100, help="Output width")
    parser.add_argument("--height", type=int, default=50, help="Output height")
    parser.add_argument("-c", "--color", action="store_true", help="Enable color output")
    parser.add_argument("-i", "--invert", action="store_true", help="Invert brightness")
    parser.add_argument("-f", "--fps", type=int, default=10, help="Frames per second for video")
    parser.add_argument("--stream", action="store_true", help="Stream video to terminal")
    parser.add_argument("--frames", action="store_true", help="Save individual frames")
    
    args = parser.parse_args()
    
    # Create converter
    converter = ASCIIConverter(
        width=args.width,
        height=args.height,
        color=args.color,
        invert=args.invert
    )
    
    # Check if input is video or image
    if args.input.lower().endswith(('.mp4', '.avi', '.mov', '.mkv', '.webm')):
        # Video processing
        video_converter = VideoToASCII(converter, args.fps)
        
        if args.stream:
            video_converter.video_to_ascii_stream(args.input, args.output)
        elif args.frames:
            output_dir = args.output or "ascii_frames"
            video_converter.video_to_ascii_frames(args.input, output_dir)
        else:
            video_converter.video_to_ascii_stream(args.input)
    else:
        # Image processing
        image = cv2.imread(args.input)
        if image is None:
            print(f"Error: Could not load image {args.input}")
            return
        
        if args.color:
            ascii_art = converter.image_to_colored_ascii(image)
            converter.display_colored_ascii(ascii_art)
            if args.output:
                converter.save_colored_ascii_image(ascii_art, args.output)
        else:
            ascii_art = converter.image_to_ascii(image)
            converter.display_ascii(ascii_art)
            if args.output:
                converter.save_ascii_image(ascii_art, args.output)


if __name__ == "__main__":
    main() 