import sys
import cv2
import numpy as np
from PIL import Image
from rembg import remove

def prep_image(input_path, output_path="source-prepped.png"):
    # 1. Remove Background
    with open(input_path, 'rb') as f:
        img_data = f.read()
    subject_bytes = remove(img_data)
    
    # 2. Convert to OpenCV Format
    nparr = np.frombuffer(subject_bytes, np.uint8)
    img_rgba = cv2.imdecode(nparr, cv2.IMREAD_UNCHANGED)
    
    # Extract Alpha channel as mask
    alpha = img_rgba[:, :, 3]
    gray = cv2.cvtColor(img_rgba[:, :, :3], cv2.COLOR_BGR2GRAY)
    
    # 3. Apply CLAHE (Boost local contrast)
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
    enhanced = clahe.apply(gray)
    
    # 4. Composite over pure white background
    white_bg = np.ones_like(gray, dtype=np.uint8) * 255
    alpha_factor = alpha / 255.0
    final = (enhanced * alpha_factor + white_bg * (1 - alpha_factor)).astype(np.uint8)
    
    cv2.imwrite(output_path, final)
    print(f"Prepped photo saved to {output_path}")

if __name__ == "__main__":
    photo_path = sys.argv[1] if len(sys.argv) > 1 else "source-photo.jpg"
    prep_image(photo_path)