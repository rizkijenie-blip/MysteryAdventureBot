#!/usr/bin/env python3
"""
MAP VIEWING FEATURE - QUICK REFERENCE GUIDE
============================================

This document explains how the graphical map viewing feature works.
"""

GUIDE = """
╔════════════════════════════════════════════════════════════════════════════╗
║                    🗺️  MAP VIEWING FEATURE GUIDE  🗺️                      ║
╚════════════════════════════════════════════════════════════════════════════╝

### FITUR UTAMA ###

1. INTERACTIVE MAP COMMAND
   ├─ Kapan saja saat di menu pilihan lokasi
   ├─ Ketik: "map" atau "peta"
   ├─ Map akan di-render menjadi PNG
   └─ Auto kembali ke menu setelah viewing

2. POST-LOCATION MAP VIEW
   ├─ Setelah menyelesaikan satu lokasi
   ├─ Opsi: "Ingin lihat peta perjalananmu? (y/n)"
   ├─ Melihat map terupdate dengan lokasi terbaru
   └─ Lihat stats real-time (health, insight, luck)

3. AUTO RENDERING
   ├─ Map otomatis di-render saat diminta
   ├─ Disimpan ke: outputs/map_current.png
   ├─ Format: PNG (700x600 pixels)
   └─ Quality: High-resolution dengan colors

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

### MAP VISUALIZATION ###

┌─ COLOR CODING ─────────────────────────────────────────────┐
│                                                              │
│ 🟡 YELLOW  = Current Location (Lokasi Sekarang)           │
│ ⚫ GRAY    = Visited Location (Sudah Dikunjungi)           │
│ 🟢 GREEN   = Calm Zone (Aman, Penuh Pengetahuan)          │
│ 🔴 RED    = Trap Zone (Berbahaya, Jebakan)                │
│ 🔵 BLUE   = Clue Zone (Puzzle, Hadiah Senjata)            │
│ 🟠 GOLD   = Explore Zone (Eksplorasi Umum)                │
│                                                              │
└────────────────────────────────────────────────────────────┘

┌─ MAP ELEMENTS ─────────────────────────────────────────────┐
│                                                              │
│ ✓ Location Circles    - Posisi lokasi di gua              │
│ ✓ Connected Lines     - Jalur antar lokasi                │
│ ✓ Location Labels     - Nama tempat dan tipe              │
│ ✓ Legend              - Penjelasan simbol                  │
│ ✓ Stats Overlay       - Health, Insight, Luck, Steps      │
│ ✓ Cave Decorations    - Border dengan pola gua            │
│ ✓ Title              - "WORLD OF MISERY - CAVE MAP"       │
│                                                              │
└────────────────────────────────────────────────────────────┘

┌─ LOCATIONS ON MAP ─────────────────────────────────────────┐
│                                                              │
│ 1) 🏞️  Coding Valley       - Calm, lembah pengetahuan   │
│ 2) 🏔️  Bug Mountain        - Trap, gunung jebakan       │
│ 3) 🌲 Mirror Pool          - Clue, kolam refleksi       │
│ 4) 🗝️  Puzzle Gate         - Clue, gerbang tekateki     │
│ 5) 📚 Forgotten Library   - Clue, perpustakaan          │
│ 6) ⏱️  Clockwork Bazaar    - Trap, pasar mekanis        │
│ 7) 🏚️  Ashen Ruins         - Explore, reruntuhan        │
│ 8) 🍂 Whispering Orchard  - Clue, kebun berbisik        │
│                                                              │
└────────────────────────────────────────────────────────────┘

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

### GAME FLOW WITH MAP VIEWING ###

Step 1: Start Game
   └─ Player bermain normal

Step 2: At Location Selection Menu
   ├─ Lihat pilihan lokasi
   ├─ BISA ketik "map" untuk lihat map
   │  └─ Map di-render & ditampilkan
   │     └─ Otomatis kembali ke menu pilihan
   └─ Atau pilih lokasi untuk berkunjung

Step 3: After Visiting Location
   ├─ Selesai dengan teka-teki/combat/jebakan
   ├─ Muncul prompt: "Ingin lihat peta perjalananmu? (y/n)"
   │  ├─ Jika y/ya → Map di-render dengan lokasi terupdate
   │  │              Show ringkasan (dikunjungi berapa, stats)
   │  └─ Jika n/tidak → Langsung kembali ke menu
   └─ Repeat

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

### EXAMPLE GAMEPLAY ###

┌─ Scenario 1: View Map Anytime ─────────────────────────────┐
│                                                              │
│ Stop {steps}/20 | Insight: 30 | Luck: 20                  │
│ Current Weapon: 🔪 Rusty Knife [Lvl 1]                    │
│ Lokasi Dikunjungi: 2/8                                     │
│                                                              │
│ Di depanmu tersedia beberapa jalur:                        │
│ 1) 🏞️  Coding Valley — ...                                │
│ 2) 🏔️  Bug Mountain — ...                                 │
│ (Ketik 'map' untuk lihat peta perjalananmu)               │
│ Jalur mana?: map                                           │
│                                                              │
│ [📍 MERENDER PETA GERSANG... MOHON TUNGGU]             │
│ ✓ Peta telah disimpan: outputs/map_current.png           │
│ [RINGKASAN PETA]                                           │
│   📍 Lokasi Dikunjungi: 2/8                              │
│   ❤️  Kesehatan: 100/100                                │
│   💡 Insight: 30                                           │
│   🍀 Keberuntungan: 20                                     │
│                                                              │
│ [Kembali ke menu]                                          │
│                                                              │
└────────────────────────────────────────────────────────────┘

┌─ Scenario 2: View Map After Location ──────────────────────┐
│                                                              │
│ [Setelah menyelesaikan Coding Valley]                      │
│ ...                                                          │
│ Kau selesai dengan explore                                 │
│ Ingin lihat peta perjalananmu? (y/n): y                   │
│                                                              │
│ [📍 MERENDER PETA GERSANG... MOHON TUNGGU]             │
│ ✓ Peta telah disimpan: outputs/map_current.png           │
│ ✓ Buka file PNG untuk melihat visual map dari gua!       │
│ [RINGKASAN PETA]                                           │
│   📍 Lokasi Dikunjungi: 1/8                              │
│   📌 Lokasi Saat Ini: 1                                   │
│   ❤️  Kesehatan: 85/100                                 │
│   💡 Insight: 50                                           │
│   🍀 Keberuntungan: 30                                     │
│                                                              │
│ [Melanjutkan permainan]                                    │
│                                                              │
└────────────────────────────────────────────────────────────┘

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

### FILES GENERATED ###

outputs/
├── map_current.png         ← Current game state map (auto-updated)
├── test_map_basic.png      ← Test map (no visits)
├── test_map_visited.png    ← Test map (some visits)
├── test_map_stats.png      ← Test map (with stats)
└── test_map_advanced.png   ← Test map (many visits)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

### TECHNICAL INFO ###

File Handling:
- Map renderer: map_renderer.py
- Map display: show_map() function in main.py
- Output dir: Auto-created if not exist
- File format: PNG (image/png)
- Resolution: 700×600 pixels
- Size: ~30-35 KB per map

Dependencies:
- Pillow (PIL) for image generation

Error Handling:
- Try-except block untuk rendering errors
- Fallback message jika ada error
- Game tetap berjalan meski map error

Performance:
- Map rendering ~1-2 detik per render
- PNG dibuat in-memory sebelum disimpan
- No blocking/lag pada game loop

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

### TIPS & TRICKS ###

1. Check Map Progress
   - Lihat map frequently untuk track exploration
   - Warna menunjukkan tipe lokasi dan status visit
   - Bantu dengan strategi jelaur mana next

2. Stats Tracking
   - Map menampilkan real-time stats
   - Lihat health, insight, luck progression
   - Monitor weapon upgrades

3. Spatial Awareness
   - Map menunjukkan connectionnya antar lokasi
   - Plankan rute optimal untuk survival
   - Hindari trap zones kalau dalam kondisi kritical

4. Memory Aid
   - Screenshot map untuk reference
   - Bantu ingat nama dan tipe lokasi
   - Track yang sudah dikunjungi vs belum

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Happy Exploring! 🗺️✨
"""

if __name__ == "__main__":
    print(GUIDE)
