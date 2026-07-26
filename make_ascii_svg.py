import cv2
import numpy as np

RAMP = " .`:-=+*cs#%@"  # Bright (sparse) to dark (dense)

def image_to_ascii(image_path, width=90):
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise FileNotFoundError(f"Could not load image at {image_path}")
        
    aspect_ratio = img.shape[0] / img.shape[1]
    height = int(width * aspect_ratio * 0.55)  # Font aspect ratio correction
    resized = cv2.resize(img, (width, height))
    
    ascii_rows = []
    ramp_len = len(RAMP)
    for row in resized:
        line = ""
        for pixel in row:
            char_idx = int((pixel / 255) * (ramp_len - 1))
            line += RAMP[char_idx]
        ascii_rows.append(line)
    return ascii_rows

def build_svg(ascii_rows, output_path="avi-ascii.svg"):
    line_height = 14
    char_width = 8
    width = len(ascii_rows[0]) * char_width + 20
    height = len(ascii_rows) * line_height + 20

    svg_lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '  <style>',
        '    .ascii { font-family: monospace; font-size: 11px; fill: #c9d1d9; white-space: pre; }',
        '  </style>',
        '  <rect width="100%" height="100%" fill="#0d1117" rx="6"/>',
        '  <text x="10" y="20" class="ascii">'
    ]

    for idx, row in enumerate(ascii_rows):
        y_pos = 20 + (idx * line_height)
        # Escape HTML special characters
        row_escaped = row.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        svg_lines.append(f'    <tspan x="10" y="{y_pos}">{row_escaped}</tspan>')

    svg_lines.append('  </text>')
    svg_lines.append('</svg>')

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(svg_lines))
    print(f"ASCII SVG saved to {output_path}")

if __name__ == "__main__":
    import os

# Automatically points to the directory where this .py file lives
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_PATH = os.path.join(SCRIPT_DIR, "source-prepped.png")

rows = image_to_ascii(IMAGE_PATH)
    rows = image_to_ascii("source-prepped.png")
    build_svg(rows)