import os
import random
import colorsys
import re
from PIL import Image
from collections import Counter

# --- USER SETTINGS ---
SOURCE_FOLDER = "raw_images"    
OUTPUT_FOLDER = "processed_images"  
BASE_TITLE = "Processed Image" 

def get_advanced_color_name(rgb_pixel):
    """HSV Color Detection Logic"""
    r, g, b = rgb_pixel
    h, s, v = colorsys.rgb_to_hsv(r/255.0, g/255.0, b/255.0)
    degree = h * 360

    if s < 0.15: 
        if v < 0.15: return "Black"
        elif v > 0.90: return "White"
        else: return "Grey"

    if v < 0.15: return "Black"

    if degree >= 340 or degree < 15: return "Red"
    elif 15 <= degree < 45: return "Orange"
    elif 45 <= degree < 75: return "Yellow"
    elif 75 <= degree < 160: return "Green"
    elif 160 <= degree < 260: return "Blue"
    elif 260 <= degree < 315: return "Purple"
    elif 315 <= degree < 340: return "Pink"
        
    return "Multi"

def analyze_dominant_colors(image):
    """Pixel Analysis for Color Detection"""
    img_small = image.resize((150, 150)) 
    pixels = list(img_small.getdata())
    color_counter = Counter()
    
    for p in pixels:
        if len(p) > 3 and p[3] < 128: continue
        rgb = p[:3]
        color_name = get_advanced_color_name(rgb)
        if color_name != "Multi":
            color_counter[color_name] += 1
            
    top_2 = color_counter.most_common(2)
    if not top_2: return "Multi", None
    
    primary = top_2[0][0]
    secondary = top_2[1][0] if len(top_2) > 1 else None
    return primary, secondary

def process_images():
    if not os.path.exists(OUTPUT_FOLDER): os.makedirs(OUTPUT_FOLDER)
    
    for root, dirs, files in os.walk(SOURCE_FOLDER):
        for filename in files:
            try:
                if not filename.lower().endswith(('.jpg', '.png')): continue
                
                with Image.open(os.path.join(root, filename)) as img:
                    img = img.convert("RGB")
                    c1, c2 = analyze_dominant_colors(img)
                    color_str = f"{c1}-{c2}" if c2 else c1
                    
                    new_filename = f"IMG_{color_str}_{random.randint(1000,9999)}.jpg"
                    img.save(os.path.join(OUTPUT_FOLDER, new_filename))
                    print(f"Processed: {filename} -> {new_filename}")
            except Exception as e:
                print(f"Error: {e}")

if __name__ == "__main__":
    process_images()
