from PIL import Image, ImageDraw
import os

def create_snake_icon():
    """Create a snake game icon"""
    # Create a 256x256 image with transparent background
    img = Image.new('RGBA', (256, 256), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Background circle
    draw.ellipse([8, 8, 248, 248], fill=(26, 26, 46, 255), outline=(0, 255, 136, 255), width=8)
    
    # Snake body - create a wavy snake
    snake_points = [
        (60, 120), (80, 100), (100, 120), (120, 140), (140, 120), 
        (160, 100), (180, 120), (200, 140), (220, 120)
    ]
    
    # Draw snake segments
    for i in range(len(snake_points)-1):
        x1, y1 = snake_points[i]
        x2, y2 = snake_points[i+1]
        draw.ellipse([x1-10, y1-10, x1+10, y1+10], fill=(0, 255, 136, 255))
    
    # Snake head (larger)
    draw.ellipse([202, 102, 238, 138], fill=(0, 255, 136, 255))
    
    # Snake eyes
    draw.ellipse([212, 112, 218, 118], fill=(26, 26, 46, 255))
    draw.ellipse([212, 122, 218, 128], fill=(26, 26, 46, 255))
    
    # Food/Apple
    draw.ellipse([68, 168, 92, 192], fill=(255, 68, 68, 255))
    draw.rectangle([77, 162, 83, 178], fill=(34, 139, 34, 255))
    
    # Game border elements
    draw.rectangle([40, 40, 216, 48], fill=(0, 255, 136, 77))
    draw.rectangle([40, 208, 216, 216], fill=(0, 255, 136, 77))
    draw.rectangle([40, 40, 48, 216], fill=(0, 255, 136, 77))
    draw.rectangle([208, 40, 216, 216], fill=(0, 255, 136, 77))
    
    # Score dots
    draw.ellipse([156, 66, 164, 74], fill=(255, 255, 136, 255))
    draw.ellipse([176, 66, 184, 74], fill=(255, 255, 136, 255))
    draw.ellipse([196, 66, 204, 74], fill=(255, 255, 136, 255))
    
    # Save as ICO with multiple sizes
    icon_sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]
    images = []
    
    for size in icon_sizes:
        resized = img.resize(size, Image.Resampling.LANCZOS)
        images.append(resized)
    
    # Save as ICO file
    images[0].save('snake_icon.ico', format='ICO', sizes=[(img.width, img.height) for img in images])
    print("✓ Created snake_icon.ico")

if __name__ == "__main__":
    create_snake_icon()
