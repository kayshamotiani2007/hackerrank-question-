import os
import xml.sax.saxutils as xml_escape
from PIL import Image

RAMP = " .`:-=+*cs#%@"  # bright (sparse) -> dark (dense)

def image_to_ascii(image_path, width=90):
    img = Image.open(image_path).convert('L')
    aspect_ratio = img.height / img.width
    height = int(width * aspect_ratio * 0.55)
    img = img.resize((width, height))
    
    lines = []
    for y in range(height):
        line = ""
        for x in range(width):
            pixel = img.getpixel((x, y))
            ramp_idx = int((pixel / 255) * (len(RAMP) - 1))
            line += RAMP[ramp_idx]
        lines.append(line)
    return lines

def build_svg(lines, output_path="avi-ascii.svg"):
    font_size = 10
    line_height = 12
    width = len(lines[0]) * 7 + 30
    height = len(lines) * line_height + 40
    
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">\n'
    svg += '  <style>\n'
    svg += '    .bg { fill: #0d1117; rx: 6px; }\n'
    svg += '    .ascii { font-family: monospace; font-size: 10px; fill: #8b949e; white-space: pre; }\n'
    svg += '  </style>\n'
    svg += '  <rect width="100%" height="100%" class="bg"/>\n'
    svg += '  <text x="15" y="20" class="ascii">\n'
    
    for line in lines:
        safe_line = xml_escape.escape(line)
        svg += f'    <tspan x="15" dy="{line_height}">{safe_line}</tspan>\n'
        
    svg += '  </text>\n</svg>'
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"ASCII SVG generated successfully at {output_path}!")

if __name__ == "__main__":
    # Points to source-prepped.png in the project root
    script_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(script_dir)
    image_path = os.path.join(root_dir, "source-prepped.png")
    output_path = os.path.join(root_dir, "avi-ascii.svg")
    
    if os.path.exists(image_path):
        lines = image_to_ascii(image_path)
        build_svg(lines, output_path)
    else:
        print(f"Error: Could not find '{image_path}'. Make sure prep_photo.py ran successfully!")