#!/usr/bin/env python3
"""
Map Renderer Demo and Testing
Shows how the cave system map looks
"""

import sys
import os
sys.path.insert(0, '/workspaces/MysteryAdventureBot')

from map_renderer import render_map, render_map_with_stats, LOCATIONS

print("=" * 70)
print("CAVE MAP RENDERER - DEMONSTRATION")
print("=" * 70)

print("\n📍 LOCATIONS IN CAVE SYSTEM:\n")
for key, (x, y, name, emoji, loc_type, desc) in LOCATIONS.items():
    print(f"  {key}) {emoji} {name:<25} | Type: {loc_type:<7} | {desc}")

print("\n" + "=" * 70)
print("RENDERING MAPS...")
print("=" * 70)

# Test 1: Basic map
print("\n🗺️  Test 1: Basic map (no locations visited)")
output1 = "outputs/test_map_basic.png"
render_map(visited=set(), current_key=None, output_path=output1)
print(f"✓ Saved: {output1}")

# Test 2: Map with some visited locations
print("\n🗺️  Test 2: Map with visited locations")
visited = {"1", "3", "4"}
output2 = "outputs/test_map_visited.png"
render_map(visited=visited, current_key="4", output_path=output2)
print(f"✓ Saved: {output2}")

# Test 3: Map with statistics
print("\n🗺️  Test 3: Map with player statistics")
stats = {
    "health": 85,
    "insight": 45,
    "luck": 25,
    "steps": 5,
    "weapon": "🗡️ Gleaming Rapier [Lvl 2]"
}
visited = {"1", "3", "4", "5"}
output3 = "outputs/test_map_stats.png"
render_map_with_stats(visited=visited, current_key="5", stats=stats, output_path=output3)
print(f"✓ Saved: {output3}")

# Test 4: Full map with many visited
print("\n🗺️  Test 4: Map with many locations visited")
visited = {"1", "2", "3", "4", "5", "6", "7"}
stats = {
    "health": 45,
    "insight": 78,
    "luck": 35,
    "steps": 18,
    "weapon": "⚔️ Thunder Mace [Lvl 3]"
}
output4 = "outputs/test_map_advanced.png"
render_map_with_stats(visited=visited, current_key="7", stats=stats, output_path=output4)
print(f"✓ Saved: {output4}")

print("\n" + "=" * 70)
print("✅ ALL MAPS GENERATED SUCCESSFULLY!")
print("=" * 70)
print("\n📁 Output files:")
print(f"  - {output1}")
print(f"  - {output2}")
print(f"  - {output3}")
print(f"  - {output4}")
print("\n💡 Tip: Open these PNG files to see the graphical cave maps!")
print("=" * 70)
