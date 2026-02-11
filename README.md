# MysteryAdventureBot

Sebuah game petualangan berbasis teks dalam bahasa Indonesia dengan mekanik exploration, combat, puzzle-solving, dan percabangan cerita.

## 🎮 Fitur Utama

### 1. **Sistem Senjata Dinamis**
- **Pilihan Senjata Unik**: 6 senjata berbeda dengan stat unik (Rusty Knife, Axe of Echoes, Gleaming Rapier, Thunder Mace, Shadowblade, Lightbringer, Cursed Staff)
- **Blocking Selection**: Senjata yang sudah dipilih tidak bisa dipilih lagi sebagai reward
- **Weapon Emojis**: Setiap senjata memiliki emoji yang unik untuk display visual
- **Sistem Upgrade**: Player bisa mengupgrade senjata yang dimiliki dengan menggunakan Insight points
- **Combat Enhancement**: Tampilan detail senjata saat bertarung, termasuk damage dan critical strike info

### 2. **Map Visualization**
- **ASCII Art Map**: Visual representasi gua dengan 8 lokasi
- **Location Status**: 
  - `●` = Lokasi saat ini
  - `✓` = Sudah dikunjungi
  - `○` = Belum dikunjungi
- **Legend**: Penjelasan simbol di setiap display
- **Full Location List**: Daftar semua lokasi dengan emoji dan status

### 3. **Percabangan Cerita Menuju Yellow King**
Game memiliki **5 jalur berbeda** untuk bertemu Yellow King:
1. **Path Pengetahuan**: Kumpulkan Insight >= 80
2. **Path Rahasia**: Buka gerbang rahasia dan kumpulkan Insight >= 50
3. **Path Penjelajah**: Kunjungi 5+ lokasi, bertahan 8+ steps, upgrade senjata level 2+
4. **Path Survival**: Bertahan 15+ steps dengan kesehatan >= 40
5. **Path Desperate**: Kesehatan <= 20 dengan peluang encounter acak

### 4. **NPC Encounters**
Bertemu berbagai karakter yang memberikan informasi, quest, dan motivasi:
- **Kartografer**: Memberikan petunjuk tentang lokasi rahasia
- **Pedagang**: Menawarkan ramuan dengan konsekuensi
- **Pengembara**: Memberikan teka-teki untuk insight
- **Pendeta**: Memberikan pencerahan spiritual
- **Nong** (anak kecil): Memberikan motivasi untuk bertemu Yellow King
- **Pejuang Kehilangan**: Bercerita tentang pengalaman melawan Yellow King

### 5. **Multiple Endings**
Setelah bertemu Yellow King, ada **4 ending berbeda** berdasarkan achievement:
- **⭐ KEEPER OF ANCIENT WISDOM** (Insight >= 100)
- **🔮 SEEKER OF SECRETS** (Secret Unlocked + Insight >= 50)
- **⚔️  WARRIOR OF DESTINY** (Weapon Level 3+ + Luck 30+)
- **💪 SURVIVOR'S TRIUMPH** (Health >= 60)
- **🌙 WHISPERS IN THE DARK** (Survival ending)

### 6. **Status Display**
- **Health Bar**: Visual representation kesehatan dengan warna gradasi
- **Enemy Health Bar**: Lihat HP musuh saat bertarung
- **Player Stats**: Insight, Luck, Step counter, Current weapon
- **Combat Detail**: Tampilan damage, critical hit indicator, weapon stats

## 🎯 Gameplay Mechanics

### Combat System
- Pilih musuh untuk diserang
- Attack damage berkisar dari weapon damage ± random
- Critical strike berdasarkan weapon crit percentage
- Enemy counter-attack random dari musuh yang masih hidup
- Victory trophy saat semua musuh tewas

### Resource Management
- **Nyawa (Health)**: 100 points to start, regenerate melalui calm locations
- **Insight**: Kumpulkan dari puzzle solving, NPC encounters, dan calm exploration
- **Luck**: Meningkat dari calm locations, affect evasion chance

### Location Types
- **Calm**: Safe place, increase Insight dan Luck, minimal enemy
- **Trap**: Dangerous, chance to take damage
- **Clue**: Puzzle location, solve untuk unlock rewards
- **Explore**: Generic exploration spots

## 📋 Cara Bermain

```bash
python main.py
```

1. Masukkan nama karakter
2. Pilih jalur untuk dijelajahi (1-8)
3. Hadapi musuh, NPC, atau teka-teki
4. Accumulate Insight dan kumpulkan senjata
5. Mencapai kondisi untuk bertemu Yellow King
6. Selesaikan dengan salah satu dari 5 ending

## 🛠️ Teknologi

- **Python 3.x**
- **ANSI Color Codes**: Untuk warna terminal
- **ASCII Art**: Untuk map visualization

## 📦 Requirements

```
Pillow>=9.0.0  (untuk render_title.py - tidak wajib untuk main game)
```

## 🎨 Color Scheme

- 🔵 **BLUE**: Excellent status (100% health)
- 💚 **GREEN**: Good status (70%+ health)
- 💛 **YELLOW**: Warning (40%+ health)
- 🧡 **ORANGE**: Danger (20%+ health)
- ❤️  **RED**: Critical status & combat info

## 🎪 Story Elements

Pemain menjadi seorang penambang yang menemukan jalur tersembunyi di gua. Melalui jelajahi, teka-teki, dan bertemu berbagai karakter, pemain dapat mengumpulkan pengetahuan untuk akhirnya bertemu **Yellow King** - entitas misterius yang konon menjaga rahasia sejati gua tersebut.

---

**Disarankan dimainkan dalam terminal dengan dukungan ANSI color codes untuk pengalaman terbaik.** ✨