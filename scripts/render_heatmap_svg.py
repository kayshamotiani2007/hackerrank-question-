import json

PALETTE = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353", "#69f0a0"]

def render():
    with open('data/contributions.json') as f:
        days = json.load(f)
        
    box_size = 11
    box_gap = 3
    cols = 53
    
    width = cols * (box_size + box_gap) + 40
    height = 7 * (box_size + box_gap) + 40
    
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">\n'
    svg += '  <rect width="100%" height="100%" fill="#0d1117" rx="6"/>\n'
    svg += '  <g transform="translate(20, 20)">\n'
    
    for idx, day in enumerate(days):
        col = idx // 7
        row = idx % 7
        if col >= cols:
            break
            
        x = col * (box_size + box_gap)
        y = row * (box_size + box_gap)
        color = PALETTE[min(day['level'], 5)]
        
        svg += f'    <rect x="{x}" y="{y}" width="{box_size}" height="{box_size}" rx="2" fill="{color}"/>\n'
        
    svg += '  </g>\n</svg>'
    
    with open('contrib-heatmap.svg', 'w') as f:
        f.write(svg)
    print("contrib-heatmap.svg generated successfully!")

if __name__ == "__main__":
    render()