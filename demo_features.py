#!/usr/bin/env python3
"""Demo of new features in MysteryAdventureBot"""

import sys
sys.path.insert(0, '/workspaces/MysteryAdventureBot')

from main import WEAPON_EMOJIS, draw_map

# Demo 1: Weapon Emojis
print("=" * 70)
print("FITUR 1: WEAPON EMOJIS & SELECTION BLOCKING")
print("=" * 70)
print("\nSenjata yang tersedia dengan emoji masing-masing:\n")
for weapon_name, emoji in WEAPON_EMOJIS.items():
    print(f"  {emoji} {weapon_name}")

print("\n✓ Fitur: Senjata yang dipilih tidak akan muncul lagi di reward berikutnya")
print("✓ Fitur: Setiap senjata memiliki emoji unik untuk display visual")

# Demo 2: Map Visualization
print("\n" + "=" * 70)
print("FITUR 2: MAP VISUALIZATION")
print("=" * 70)

locations = {
    "1": {"name": "Coding Valley", "desc": "lembah bisu.", "emoji": "🏞️", "type": "calm"},
    "2": {"name": "Bug Mountain", "desc": "gunung penuh jebakan.", "emoji": "🏔️", "type": "trap"},
    "3": {"name": "Mirror Pool", "desc": "kolam refleksi.", "emoji": "🌲", "type": "clue"},
    "4": {"name": "Puzzle Gate", "desc": "gerbang teka-teki.", "emoji": "🗝️", "type": "clue"},
    "5": {"name": "Forgotten Library", "desc": "perpustakaan runtuh.", "emoji": "📚", "type": "clue"},
    "6": {"name": "Clockwork Bazaar", "desc": "pasar mekanis.", "emoji": "⏱️", "type": "trap"},
    "7": {"name": "Ashen Ruins", "desc": "reruntuhan berabu.", "emoji": "🏚️", "type": "explore"},
    "8": {"name": "Whispering Orchard", "desc": "kebun berbisik.", "emoji": "🍂", "type": "clue"},
}

visited = {"1", "3", "5"}
current = "3"

draw_map(locations, visited, current)

# Demo 3: Yellow King Paths
print("=" * 70)
print("FITUR 3: MULTIPLE PATHS UNTUK BERTEMU YELLOW KING")
print("=" * 70)
print("\nTerdapat 5 jalur berbeda untuk bertemu Yellow King:\n")
print("  1. 📚 PATH PENGETAHUAN: Kumpulkan Insight >= 80")
print("  2. 🔓 PATH RAHASIA: Buka gerbang rahasia + Insight >= 50")
print("  3. 🗺️  PATH PENJELAJAH: Kunjungi 5+ lokasi, bertahan 8+ steps, upgrade weapon")
print("  4. ⏳ PATH SURVIVAL: Bertahan 15+ steps dengan kesehatan >= 40")
print("  5. 💀 PATH DESPERATE: Kesehatan <= 20 dengan peluang random encounter")

# Demo 4: NPC Encounters
print("\n" + "=" * 70)
print("FITUR 4: EXPANDED NPC ENCOUNTERS")
print("=" * 70)
print("\nNPC yang bertambah & memberikan jalur berbeda:\n")
npcs = [
    ("Kartografer", "Petunjuk lokasi rahasia & insight boost"),
    ("Pedagang", "Ramuan dengan consequence system"),
    ("Pengembara", "Teka-teki wisdom"),
    ("Pendeta", "Pencerahan spiritual"),
    ("Nong", "Motivasi untuk bertemu Yellow King ⭐ BARU"),
    ("Pejuang Kehilangan", "Cerita tentang Yellow King ⭐ BARU"),
]
for i, (npc, desc) in enumerate(npcs, 1):
    new_marker = " ⭐" if "BARU" in desc else ""
    print(f"  {i}. {npc}: {desc}{new_marker}")

# Demo 5: Multiple Endings
print("\n" + "=" * 70)
print("FITUR 5: MULTIPLE ENDINGS (CONDITIONAL)")
print("=" * 70)
print("\nEnding berbeda berdasarkan achievement:\n")
endings = [
    ("⭐", "KEEPER OF ANCIENT WISDOM", "Insight >= 100"),
    ("🔮", "SEEKER OF SECRETS", "Secret Unlocked + Insight >= 50"),
    ("⚔️", "WARRIOR OF DESTINY", "Weapon Level 3+ + Luck 30+"),
    ("💪", "SURVIVOR'S TRIUMPH", "Health >= 60"),
    ("🌙", "WHISPERS IN THE DARK", "Default survival ending"),
]
for emoji, ending, condition in endings:
    print(f"  {emoji} {ending:<28} ({condition})")

# Demo 6: Enhanced Combat Display
print("\n" + "=" * 70)
print("FITUR 6: ENHANCED COMBAT SYSTEM")
print("=" * 70)
print("\nPeningkatan combat display:\n")
print("  ✓ Menampilkan emoji senjata saat bertarung")
print("  ✓ Detail weapon stats (DMG, Crit%)")  
print("  ✓ Critical hit indicator")
print("  ✓ Enemy ATK stat display")
print("  ✓ Color-coded damage (RED for damage)")

# Demo 7: Weapon Upgrade System
print("\n" + "=" * 70)
print("FITUR 7: WEAPON UPGRADE SYSTEM")
print("=" * 70)
print("\nSistem upgrade senjata:\n")
print("  ✓ Upgrade cost: 20 * current_level insight")
print("  ✓ Upgrade benefits: +5 damage, +2 crit%")
print("  ✓ Option to upgrade OR switch weapon saat quest reward")
print("  ✓ Display upgrade progress (Level: X → Y)")

print("\n" + "=" * 70)
print("✨ SEMUA FITUR TELAH DIIMPLEMENTASIKAN DENGAN SUKSES ✨")
print("=" * 70)
