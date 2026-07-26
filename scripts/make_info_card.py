def build_card(output_path="info-card.svg"):
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="490" height="300" viewBox="0 0 490 300">
  <style>
    .bg { fill: #0d1117; rx: 6px; }
    .title { font-family: monospace; font-size: 14px; fill: #58a6ff; font-weight: bold; }
    .label { font-family: monospace; font-size: 13px; fill: #7ee787; font-weight: bold; }
    .text { font-family: monospace; font-size: 13px; fill: #c9d1d9; }
    .dim { font-family: monospace; font-size: 13px; fill: #8b949e; }
  </style>
  <rect width="100%" height="100%" class="bg"/>
  
  <text x="25" y="40" class="title">kaysha@github ~ $ neofetch</text>
  <text x="25" y="55" class="dim">------------------------------------</text>
  
  <text x="25" y="90" class="label">OS<tspan class="text">: Developer Ecosystem</tspan></text>
  <text x="25" y="120" class="label">Role<tspan class="text">: Full-Stack / Python Developer</tspan></text>
  <text x="25" y="150" class="label">Stack<tspan class="text">: Python, OpenCV, Git, REST APIs</tspan></text>
  <text x="25" y="180" class="label">Focus<tspan class="text">: Building cool profile tooling &amp; APIs</tspan></text>
  <text x="25" y="210" class="label">Status<tspan class="text">: 🟢 Open to collaboration</tspan></text>
  
  <text x="25" y="255" class="dim">------------------------------------</text>
  <circle cx="30" cy="275" r="7" fill="#21262d"/>
  <circle cx="50" cy="275" r="7" fill="#ff7b72"/>
  <circle cx="70" cy="275" r="7" fill="#7ee787"/>
  <circle cx="90" cy="275" r="7" fill="#ffa657"/>
  <circle cx="110" cy="275" r="7" fill="#79c0ff"/>
  <circle cx="130" cy="275" r="7" fill="#d2a8ff"/>
</svg>'''
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"{output_path} generated successfully!")

if __name__ == "__main__":
    build_card()