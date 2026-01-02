#!/usr/bin/env python
"""
Create an animated GIF background for the hero section
"""

from PIL import Image, ImageDraw
import os

def create_animated_gif():
    """Create an animated GIF background"""
    frames = []
    width, height = 1920, 600
    
    # Color palette
    colors = [
        (138, 174, 224),  # Primary blue
        (177, 201, 239),  # Secondary blue
        (213, 222, 239),  # Accent blue
        (240, 243, 250),  # Light accent
    ]
    
    # Create 20 frames for smooth animation
    for frame_num in range(20):
        # Create image with gradient background
        img = Image.new('RGB', (width, height), color=(255, 255, 255))
        draw = ImageDraw.Draw(img, 'RGBA')
        
        # Draw gradient-like background with animated circles
        for i in range(0, width, 100):
            for j in range(0, height, 100):
                # Calculate position offset based on frame
                offset = (frame_num * 5) % 100
                x = i + offset
                y = j + (frame_num * 3) % 100
                
                # Draw semi-transparent circles
                color_idx = (i + j + frame_num) % len(colors)
                color = colors[color_idx]
                alpha = int(30 + 20 * (frame_num % 2))
                
                draw.ellipse(
                    [x - 50, y - 50, x + 50, y + 50],
                    fill=color + (alpha,)
                )
        
        # Draw gradient overlay
        for y in range(height):
            alpha = int(100 * (1 - y / height))
            color = (138, 174, 224, alpha)
            draw.line([(0, y), (width, y)], fill=color)
        
        frames.append(img)
    
    # Save as animated GIF
    media_path = 'media'
    if not os.path.exists(media_path):
        os.makedirs(media_path)
    
    gif_path = os.path.join(media_path, 'hero-bg.gif')
    frames[0].save(
        gif_path,
        save_all=True,
        append_images=frames[1:],
        duration=100,
        loop=0,
        optimize=False
    )
    
    print(f"✓ Created animated GIF: {gif_path}")
    return gif_path

if __name__ == '__main__':
    create_animated_gif()
