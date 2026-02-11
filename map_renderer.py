#!/usr/bin/env python3
"""
Map Renderer for MysteryAdventureBot
Generates a colored graphical map of the cave system
"""

from PIL import Image, ImageDraw, ImageFont
import os
import math

# Colors
COLOR_BG = (20, 15, 30)  # Dark purple background
COLOR_CAVE = (60, 50, 80)  # Cave walls
COLOR_PATH = (100, 90, 120)  # Path connections
COLOR_CALM = (100, 200, 100)  # Green for calm locations
COLOR_TRAP = (200, 100, 100)  # Red for trap locations
COLOR_CLUE = (100, 150, 200)  # Blue for clue locations
COLOR_EXPLORE = (200, 180, 80)  # Gold for explore locations
COLOR_CURRENT = (255, 255, 0)  # Yellow for current location
COLOR_VISITED = (150, 150, 150)  # Gray for visited
COLOR_UNVISITED = (100, 100, 100)  # Dark gray for unvisited
COLOR_TEXT = (220, 220, 220)  # Light text
COLOR_LABEL = (255, 255, 255)  # White for labels

# Location data: (x, y, name, emoji, type, description)
LOCATIONS = {
    "1": (150, 100, "Coding Valley", "🏞️", "calm", "lembah penuh pengetahuan"),
    "2": (450, 120, "Bug Mountain", "🏔️", "trap", "gunung penuh jebakan"),
    "3": (80, 280, "Mirror Pool", "🌲", "clue", "kolam refleksi"),
    "4": (250, 320, "Puzzle Gate", "🗝️", "clue", "gerbang teka-teki"),
    "5": (480, 280, "Forgotten Library", "📚", "clue", "perpustakaan runtuh"),
    "6": (150, 420, "Clockwork Bazaar", "⏱️", "trap", "pasar mekanis"),
    "7": (380, 440, "Ashen Ruins", "🏚️", "explore", "reruntuhan berabu"),
    "8": (100, 390, "Whispering Orchard", "🍂", "clue", "kebun berbisik"),
}

def get_location_color(loc_type, status):
    """Get color based on location type and visit status"""
    if status == "current":
        return COLOR_CURRENT
    elif status == "visited":
        return COLOR_VISITED
    elif status == "unvisited":
        return COLOR_UNVISITED
    
    # Type-based colors for unvisited
    type_colors = {
        "calm": COLOR_CALM,
        "trap": COLOR_TRAP,
        "clue": COLOR_CLUE,
        "explore": COLOR_EXPLORE,
    }
    return type_colors.get(loc_type, COLOR_EXPLORE)

def find_font(prefer="sans", size=14):
    """Find available font"""
    font_paths = {
        "sans": [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
        ],
        "serif": [
            "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
        ]
    }
    
    for path in font_paths.get(prefer, []):
        if os.path.isfile(path):
            try:
                return ImageFont.truetype(path, size)
            except:
                pass
    return ImageFont.load_default()

def render_map(visited=None, current_key=None, output_path="outputs/map.png"):
    """
    Render the cave map as a colored image
    
    Args:
        visited: Set of visited location keys
        current_key: Current location key
        output_path: Where to save the map image
    """
    if visited is None:
        visited = set()
    
    # Image dimensions
    width, height = 700, 600
    
    # Create image
    img = Image.new("RGB", (width, height), color=COLOR_BG)
    draw = ImageDraw.Draw(img)
    
    # Draw cave walls decoration
    draw.rectangle([10, 10, width-10, height-10], outline=COLOR_CAVE, width=3)
    
    # Draw decorative cave pattern
    for i in range(0, width, 40):
        draw.line([(i, 10), (i+20, 25)], fill=COLOR_CAVE, width=1)
    for i in range(0, height, 40):
        draw.line([(10, i), (25, i+20)], fill=COLOR_CAVE, width=1)
    
    # Draw paths between locations
    path_pairs = [
        ("1", "2"), ("1", "3"), ("1", "4"), ("2", "5"),
        ("3", "4"), ("3", "8"), ("4", "5"), ("4", "6"),
        ("5", "7"), ("6", "7"), ("6", "8"), ("7", "8"),
    ]
    
    for loc1, loc2 in path_pairs:
        if loc1 in LOCATIONS and loc2 in LOCATIONS:
            x1, y1 = LOCATIONS[loc1][0], LOCATIONS[loc1][1]
            x2, y2 = LOCATIONS[loc2][0], LOCATIONS[loc2][1]
            draw.line([(x1, y1), (x2, y2)], fill=COLOR_PATH, width=2)
    
    # Draw locations
    location_positions = {}
    
    for key, (x, y, name, emoji, loc_type, desc) in LOCATIONS.items():
        location_positions[key] = (x, y)
        
        # Determine status and color
        if key == current_key:
            status = "current"
            radius = 35
        elif key in visited:
            status = "visited"
            radius = 30
        else:
            status = "unvisited"
            radius = 28
        
        color = get_location_color(loc_type, status)
        
        # Draw circle for location
        draw.ellipse(
            [x - radius, y - radius, x + radius, y + radius],
            fill=color,
            outline=COLOR_TEXT,
            width=2
        )
        
        # Draw emoji in center
        # Using text instead of emoji for better compatibility
        emoji_color = (255, 255, 255) if status == "current" else (0, 0, 0)
        try:
            emoji_font = find_font("sans", size=20)
            draw.text((x - 10, y - 15), emoji, font=emoji_font, fill=emoji_color)
        except:
            pass
    
    # Draw location names below circles
    name_font = find_font("sans", size=11)
    for key, (x, y, name, emoji, loc_type, desc) in LOCATIONS.items():
        # Adjust text position based on name length
        text_width = len(name) * 6
        draw.text(
            (x - text_width // 2, y + 35),
            name,
            font=name_font,
            fill=COLOR_LABEL
        )
        
        # Draw location type indicator
        type_symbol = {"calm": "🌿", "trap": "⚠️", "clue": "❓", "explore": "🔍"}
        type_text = type_symbol.get(loc_type, "?")
        # Just use text indicator instead
        draw.text(
            (x - 15, y - 40),
            loc_type[0].upper(),
            font=name_font,
            fill=COLOR_TEXT
        )
    
    # Draw legend
    legend_x = 30
    legend_y = height - 140
    legend_font = find_font("sans", size=10)
    
    draw.text((legend_x, legend_y), "LEGEND:", font=legend_font, fill=COLOR_LABEL)
    
    legend_items = [
        (COLOR_CURRENT, "● - Current Location"),
        (COLOR_VISITED, "● - Visited"),
        (COLOR_CALM, "● - Calm (Knowledge)"),
        (COLOR_TRAP, "● - Trap (Danger)"),
        (COLOR_CLUE, "● - Clue (Puzzle)"),
        (COLOR_EXPLORE, "● - Explore"),
    ]
    
    for i, (color, text) in enumerate(legend_items):
        y_pos = legend_y + 15 + (i * 18)
        # Draw color circle
        draw.ellipse([legend_x, y_pos, legend_x + 12, y_pos + 12], fill=color, outline=COLOR_TEXT)
        # Draw text
        draw.text((legend_x + 20, y_pos - 2), text, font=legend_font, fill=COLOR_TEXT)
    
    # Draw title
    title_font = find_font("sans", size=18)
    title = "WORLD OF MISERY - CAVE MAP"
    title_width = len(title) * 10
    draw.text(
        ((width - title_width) // 2, 20),
        title,
        font=title_font,
        fill=COLOR_LABEL
    )
    
    # Draw step counter and stats area if provided
    stats_y = height - 40
    stats_font = find_font("sans", size=9)
    draw.text((legend_x, stats_y), "Use this map to track your journey through the cave system.", 
              font=stats_font, fill=COLOR_TEXT)
    
    # Save image
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    img.save(output_path)
    return output_path

def render_map_with_stats(visited=None, current_key=None, stats=None, output_path="outputs/map_with_stats.png"):
    """
    Render map with game statistics overlaid
    
    Args:
        visited: Set of visited location keys
        current_key: Current location key
        stats: Dictionary with keys: health, insight, luck, steps, weapon
        output_path: Where to save the map image
    """
    if visited is None:
        visited = set()
    if stats is None:
        stats = {}
    
    # Render base map first
    base_path = render_map(visited, current_key, output_path)
    
    # Add stats overlay
    img = Image.open(base_path)
    draw = ImageDraw.Draw(img)
    
    # Stats display background
    stats_x, stats_y = 30, 30
    stats_width, stats_height = 200, 140
    draw.rectangle(
        [stats_x, stats_y, stats_x + stats_width, stats_y + stats_height],
        fill=(20, 15, 30),
        outline=COLOR_TEXT,
        width=2
    )
    
    # Draw stats
    stats_font = find_font("sans", size=11)
    line_height = 20
    
    stat_items = [
        f"❤️  Health: {stats.get('health', '100')}/100",
        f"💡 Insight: {stats.get('insight', '0')}",
        f"🍀 Luck: {stats.get('luck', '20')}",
        f"📍 Steps: {stats.get('steps', '0')}/20",
        f"⚔️  {stats.get('weapon', 'Rusty Knife')}",
    ]
    
    for i, stat in enumerate(stat_items):
        draw.text(
            (stats_x + 10, stats_y + 10 + (i * line_height)),
            stat,
            font=stats_font,
            fill=COLOR_LABEL
        )
    
    img.save(base_path)
    print(f"✓ Map saved: {base_path}")
    return base_path

def display_map(visited=None, current_key=None):
    """
    Generate and display the map image
    Returns the path to the generated image
    """
    output_path = "outputs/map.png"
    return render_map(visited, current_key, output_path)

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Render cave map for MysteryAdventureBot")
    parser.add_argument("--visited", nargs="*", default=[], help="Visited location keys")
    parser.add_argument("--current", default=None, help="Current location key")
    parser.add_argument("--health", type=int, default=100, help="Player health")
    parser.add_argument("--insight", type=int, default=0, help="Player insight")
    parser.add_argument("--luck", type=int, default=20, help="Player luck")
    parser.add_argument("--steps", type=int, default=0, help="Steps taken")
    parser.add_argument("--weapon", default="Rusty Knife", help="Current weapon")
    parser.add_argument("--output", default="outputs/map.png", help="Output file path")
    
    args = parser.parse_args()
    
    visited_set = set(args.visited) if args.visited else set()
    stats = {
        "health": args.health,
        "insight": args.insight,
        "luck": args.luck,
        "steps": args.steps,
        "weapon": args.weapon,
    }
    
    # Render with stats
    render_map_with_stats(visited_set, args.current, stats, args.output)
    print(f"Map rendered successfully: {args.output}")
