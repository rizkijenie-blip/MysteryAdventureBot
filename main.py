import time
import random
import math
import os
from map_renderer import render_map_with_stats, display_map

DELAY = 0.5

def dramatic_print(text: str):
    print(text)
    time.sleep(DELAY)

RESET = "\033[0m"
BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
ORANGE = "\033[38;5;208m"
RED = "\033[91m"

def show_health(nyawa: int):
    bar_length = 10
    filled = max(0, min(bar_length, nyawa // 10))
    if nyawa >= 100:
        color = BLUE
    elif nyawa > 70:
        color = GREEN
    elif nyawa > 40:
        color = YELLOW
    elif nyawa > 20:
        color = ORANGE
    else:
        color = RED

    filled_blocks = color + "█" * filled + RESET
    empty_blocks = "░" * (bar_length - filled)
    number = color + f"{nyawa}/100" + RESET
    print(f"❤️  {filled_blocks}{empty_blocks} {number}")


def show_entity_health(label: str, hp: int, max_hp: int):
    # generic healthbar for enemies or other entities
    pct = max(0, min(100, int(hp * 100 / max_hp))) if max_hp > 0 else 0
    bar_length = 10
    filled = max(0, min(bar_length, pct // 10))
    if pct >= 100:
        color = BLUE
    elif pct > 70:
        color = GREEN
    elif pct > 40:
        color = YELLOW
    elif pct > 20:
        color = ORANGE
    else:
        color = RED
    filled_blocks = color + "█" * filled + RESET
    empty_blocks = "░" * (bar_length - filled)
    number = color + f"{hp}/{max_hp}" + RESET
    print(f"{label} ❤️  {filled_blocks}{empty_blocks} {number}")


def show_map(visited, current_key, stats):
    """Display the graphical cave map"""
    dramatic_print("\n" + "═"*60)
    dramatic_print("[📍 MERENDER PETA GERSANG... MOHON TUNGGU]")
    dramatic_print("═"*60)
    
    try:
        # Create output directory if needed
        os.makedirs("outputs", exist_ok=True)
        
        output_path = "outputs/map_current.png"
        render_map_with_stats(
            visited=visited,
            current_key=current_key,
            stats=stats,
            output_path=output_path
        )
        dramatic_print(GREEN + f"✓ Peta telah disimpan: {output_path}" + RESET)
        dramatic_print(GREEN + "✓ Buka file PNG untuk melihat visual map dari gua!" + RESET)
        
        # Show summary
        dramatic_print("\n" + GREEN + "[RINGKASAN PETA]" + RESET)
        dramatic_print(f"  📍 Lokasi Dikunjungi: {len(visited)}/8")
        if current_key:
            dramatic_print(f"  📌 Lokasi Saat Ini: {current_key}")
        if stats:
            dramatic_print(f"  ❤️  Kesehatan: {stats.get('health', '?')}/100")
            dramatic_print(f"  💡 Insight: {stats.get('insight', '?')}")
            dramatic_print(f"  🍀 Keberuntungan: {stats.get('luck', '?')}")
        
        dramatic_print("═"*60 + "\n")
    except Exception as e:
        dramatic_print(f"⚠️  Error rendering map: {e}")
        dramatic_print("Melanjutkan tanpa map visual...")
        dramatic_print("═"*60 + "\n")


def show_inventory(inventory):
    """Display inventory items"""
    dramatic_print("\n" + "═"*60)
    dramatic_print(GREEN + "[📦 INVENTORY]" + RESET)
    dramatic_print("═"*60)
    
    if not inventory or all(v == 0 for v in inventory.values()):
        dramatic_print("Inventorimu kosong!")
    else:
        for item_name, count in inventory.items():
            if count > 0 and item_name in ITEM_TYPES:
                item_info = ITEM_TYPES[item_name]
                dramatic_print(f"  ✓ {item_info['emoji']} {item_name} x{count} - {item_info['description']}")
    
    dramatic_print("═"*60 + "\n")


def use_inventory_item(inventory, active_boosts, nyawa, luck, equipped):
    """Allow player to use inventory item"""
    available_items = {name: count for name, count in inventory.items() if count > 0}
    
    if not available_items:
        dramatic_print("Tidak ada item di inventory!")
        return nyawa, luck, inventory, active_boosts
    
    dramatic_print(GREEN + "\nItems yang bisa dipakai:" + RESET)
    items_list = list(available_items.keys())
    for i, item in enumerate(items_list, 1):
        item_info = ITEM_TYPES[item]
        dramatic_print(f"  {i}) {item_info['emoji']} {item} x{available_items[item]}")
    dramatic_print(f"  {len(items_list) + 1}) Batal")
    
    choice = input("Pilih item untuk dipakai: ").strip()
    
    if choice.isdigit() and 1 <= int(choice) <= len(items_list):
        item_idx = int(choice) - 1
        selected_item = items_list[item_idx]
        item_info = ITEM_TYPES[selected_item]
        
        # Use the item
        inventory[selected_item] -= 1
        
        if item_info['effect'] == 'health':
            nyawa = min(100, nyawa + item_info['value'])
            dramatic_print(GREEN + f"✓ {item_info['emoji']} Menggunakan {selected_item}!" + RESET)
            dramatic_print(GREEN + f"✓ HP pulih {item_info['value']} poin! HP sekarang: {nyawa}/100" + RESET)
        elif item_info['effect'] == 'damage_boost':
            active_boosts['damage'] = (item_info['value'], item_info['duration'])
            dramatic_print(GREEN + f"✓ {item_info['emoji']} {selected_item} diaktifkan!" + RESET)
            dramatic_print(GREEN + f"✓ Damage +{item_info['value']} untuk {item_info['duration']} serangan!" + RESET)
        elif item_info['effect'] == 'luck_boost':
            luck += item_info['value']
            active_boosts['luck'] = (item_info['value'], item_info['duration'])
            dramatic_print(GREEN + f"✓ {item_info['emoji']} {selected_item} diaktifkan!" + RESET)
            dramatic_print(GREEN + f"✓ Luck +{item_info['value']}! Sekarang: {luck}" + RESET)
        elif item_info['effect'] == 'defense_boost':
            active_boosts['defense'] = (item_info['value'], item_info['duration'])
            dramatic_print(GREEN + f"✓ {item_info['emoji']} {selected_item} diaktifkan!" + RESET)
            dramatic_print(GREEN + f"✓ Damage reduction {item_info['value']} untuk {item_info['duration']} serangan!" + RESET)
    
    return nyawa, luck, inventory, active_boosts



SWORD_EMOJI = "🗡️"
SKULL_EMOJI = "💀"
TROPHY = "🏆"

# Weapon emojis
WEAPON_EMOJIS = {
    "Rusty Knife": "🔪",
    "Axe of Echoes": "🪓",
    "Gleaming Rapier": "⚔️",
    "Thunder Mace": "⚒️",
    "Shadowblade": "🗡️",
    "Lightbringer": "✨",
    "Cursed Staff": "🏑"
}

# Inventory Items
ITEM_TYPES = {
    "Health Potion": {"emoji": "🧪", "effect": "health", "value": 30, "description": "Menyembuhkan 30 HP"},
    "Greater Healing": {"emoji": "💉", "effect": "health", "value": 50, "description": "Menyembuhkan 50 HP"},
    "Magical Elixir": {"emoji": "✨", "effect": "health", "value": 75, "description": "Menyembuhkan 75 HP"},
    "Strength Boost": {"emoji": "💪", "effect": "damage_boost", "value": 10, "duration": 3, "description": "DMG +10 untuk 3 serangan"},
    "Luck Charm": {"emoji": "🍀", "effect": "luck_boost", "value": 15, "duration": 3, "description": "Luck +15 untuk 3 serangan"},
    "Iron Skin": {"emoji": "🛡️", "effect": "defense_boost", "value": 5, "duration": 3, "description": "Kurangi damage incoming 5 untuk 3 serangan"},
}

WELCOME_BANNER = r"""
❓ SELAMAT DATANG DI WORLD OF MISERY ❓
"""


def play_once():
    print(WELCOME_BANNER)
    dramatic_print("Selamat datang, petualang!")

    nama = input("Siapa namamu? ")

    dramatic_print(f"{nama}, kau adalah seorang pemuda penambang pada zaman abad pertengahan.")
    dramatic_print("Suatu hari, saat menggali di kedalaman gua, kau tak sengaja menemukan jalur lain yang tersembunyi.")

    # State permainan
    nyawa = 100
    luck = random.randint(10, 40)
    insight = 0
    secret_unlocked = False
    visited = set()
    steps = 0
    met_yellow = False
    weapons_used = set()  # Track which weapons have been chosen
    
    # Inventory system
    inventory = {
        "Health Potion": 2,
        "Strength Boost": 1,
        "Luck Charm": 1,
    }
    active_boosts = {}  # Track active boost effects

    # default weapon
    def make_weapon(name, damage, crit, level=1):
        return {"name": name, "damage": damage, "crit": crit, "level": level}

    equipped = make_weapon("Rusty Knife", 8, 5)

    locations = {
        "1": {"name": "Coding Valley", "desc": "lembah bisu yang penuh bisikan pengetahuan.", "emoji": "🏞️", "type": "calm"},
        "2": {"name": "Bug Mountain", "desc": "gunung penuh jebakan dan makhluk aneh.", "emoji": "🏔️", "type": "trap"},
        "3": {"name": "Mirror Pool", "desc": "kolam yang memantulkan bayangan berbeda.", "emoji": "🌲", "type": "clue", "clues": ["Aku memantulkan gambar, tetapi bukan cermin.", "Permukaan air yang tenang penuh refleksi.", "Apa nama fenomena suara memantul?"], "answers": ["gema", "echo", "air"]},
        "4": {"name": "Puzzle Gate", "desc": "gerbang tua tersegel oleh teka-teki berlapis.", "emoji": "🗝️", "type": "clue", "clues": ["Aku membuka tanpa kunci.", "Aku memiliki telinga tetapi tidak mendengar.", "Apa yang gema adalah milik saya?"], "answers": ["pintu", "jalan", "suara"]},
        "5": {"name": "Forgotten Library", "desc": "perpustakaan runtuh berisi fragmen surat dan peta.", "emoji": "📚", "type": "clue", "clues": ["Saya memulai setiap surat dengan kesopanan.", "Saya adalah permintaan tertentu pada penerima.", "Tiga huruf, dimulai dengan D..."], "answers": ["dear", "dik", "adik"]},
        "6": {"name": "Clockwork Bazaar", "desc": "pasar mekanis dengan pedagang jam dan teka-teki waktu.", "emoji": "⏱️", "type": "trap"},
        "7": {"name": "Ashen Ruins", "desc": "reruntuhan berabu yang menyimpan rahasia lama.", "emoji": "🏚️", "type": "explore"},
        "8": {"name": "Whispering Orchard", "desc": "kebun yang berbisik — setiap daun menyimpan petunjuk kecil.", "emoji": "🍂", "type": "clue", "clues": ["Aku ditanam untuk cairan hijau yang menenangkan.", "Aku berwarna hijau dan berbentuk kecil.", "Minuman pagi, pasangan teh, aku adalah..."], "answers": ["mint", "daun mint", "minty"]}
    }

    def play_clue_puzzle(clues, answers, attempts=3):
        nonlocal insight
        dramatic_print("Kau menemukan serangkaian petunjuk. Bacalah dengan cermat.")
        for i, clue in enumerate(clues, start=1):
            dramatic_print(f"Petunjuk {i}: {clue}")
        for a in range(attempts):
            ans = input(f"Jawabanmu (percobaan {a+1}/{attempts}): ").strip().lower()
            for ok in answers:
                if ok in ans:
                    dramatic_print("Benar — rahasia terungkap.")
                    insight += 25
                    return True
            dramatic_print("Bukan itu. Petunjuk terasa samar.")
        dramatic_print("Kau gagal memecahkan teka-teki.")
        return False

    def encounter_side_character():
        meet = random.choice(["Kartografer", "Pedagang", "Pengembara", "Pendeta", "Nong", "Pejuang Kehilangan", "None"])
        if meet == "Kartografer":
            dramatic_print("\nKau bertemu seorang kartografer tua dengan peta bergaris-garis.")
            dramatic_print(YELLOW + "Kartografer:" + RESET + " 'Petualang muda, aku telah memetakan gua ini selama puluhan tahun.'")
            dramatic_print(YELLOW + "Kartografer:" + RESET + " 'Dengarkan baik-baik — tempat yang tenang menyimpan kebijaksanaan.'")
            dramatic_print(YELLOW + "Kartografer:" + RESET + " 'Tapi hati-hati dengan tempat yang penuh jebakan. Banyak yang tidak kembali.'")
            dramatic_print(YELLOW + "Kartografer:" + RESET + " 'Oh, dan satu hal — dengarkan dengan cermat. Gema adalah kunci.'")  
            dramatic_print("(Insight dan keberuntunganmu meningkat.)")
            return 15, 15
        elif meet == "Pedagang":
            dramatic_print("\nSeorang pedagang berkumis tebal menghampirimu dengan botol berkilau.")
            dramatic_print(YELLOW + "Pedagang:" + RESET + " 'Hei! Butuh ramuan kuat untuk perjalanan? Spesial hari ini saja!'")
            dramatic_print(YELLOW + "Pedagang:" + RESET + " 'Ramuan ini diperkaya dengan esensi gua. Dijamin ampuh!'")
            dramatic_print("\nApa pendapatmu? Terima atau tolak? (y/n)")
            ans = input().strip().lower()
            if ans == 'y':
                dramatic_print("\n" + YELLOW + "Pedagang:" + RESET + " 'Aman-aman saja, percayakan pada saya!'")
                dramatic_print("...namun ramuan itu mencurigakan. Saat diminum, perut bergejolak!")
                dramatic_print(YELLOW + "Pedagang:" + RESET + " 'Maaf, salah formula! Selamat tinggal!' (Dia pergi dengan terburu-buru)")
                dramatic_print("Kau terkena diare dan luka minor. Kemalangan datang!")
                return -10, -5
            else:
                dramatic_print("\nKau mengangkat tangan, menolak dengan sopan.")
                dramatic_print(YELLOW + "Pedagang:" + RESET + " 'Bah! Petualang takut-takutan! Mereka semua begini!'")
                dramatic_print("(Pedagang pergi sambil mengeluh, namun kau selamat.)")
                return 0, 0
        elif meet == "Pengembara":
            dramatic_print("\nSeorang pengembara dengan jubah lusuh menghampirimu di persimpangan.")
            dramatic_print(YELLOW + "Pengembara:" + RESET + " 'Hai, teman. Aku telah berkelana di gua ini bertahun-tahun.'")
            dramatic_print(YELLOW + "Pengembara:" + RESET + " 'Aku ingin memberikan teka-teki padamu. Jiwa yang cerdas selalu diterima di berbagai tempat.'")
            dramatic_print(YELLOW + "Pengembara:" + RESET + " 'Dengarkan dengan jelas — apa yang selalu datang tapi tak pernah tiba?'")
            ans = input("\nJawabanmu: ").strip().lower()
            if "besok" in ans or "tomorrow" in ans or "masa depan" in ans or "future" in ans:
                dramatic_print("\n" + YELLOW + "Pengembara:" + RESET + " 'Bijaksana! Kau mengerti sesuatu yang banyak orang lewatkan.'")
                dramatic_print(YELLOW + "Pengembara:" + RESET + " 'Ambil ini — pengetahuan dari pengalaman.'")
                dramatic_print("(Insight bertambah signifikan.)")
                return 0, 10
            else:
                dramatic_print("\n" + YELLOW + "Pengembara:" + RESET + " 'Hmm, tidak. Jawabanmu dangkal.'")
                dramatic_print(YELLOW + "Pengembara:" + RESET + " 'Waktu terus berjalan tanpa henti. Besok selalu tak tiba.'")
                dramatic_print("(Pengembara menghilang dalam kabut yang aneh.)")
                return 0, 0
        elif meet == "Pendeta":
            dramatic_print("\nSeorang pendeta tua dengan tunggal duduk di sudut gua, memandang cahaya aneh.")
            dramatic_print(YELLOW + "Pendeta:" + RESET + " 'Ah, perjalan baru lagi. Selalu ada yang datang memasuki kegelapan.'")
            dramatic_print(YELLOW + "Pendeta:" + RESET + " 'Tapi tahu kah kau? Gua ini punya cerita tersembunyi di dalamnya.'")
            dramatic_print(YELLOW + "Pendeta:" + RESET + " 'Ada yang bilang, di tempat yang dipenuhi air, ada jawaban atas keraguan.'")
            dramatic_print(YELLOW + "Pendeta:" + RESET + " 'Dan cerita dimulai dari huruf pertama. Selalu begitu.'")
            dramatic_print(YELLOW + "Pendeta:" + RESET + " 'Berkati perjalananmu, petualang. Semoga kau kembali.'")
            dramatic_print("(Kau merasa mendapat pencerahan.)")
            return 5, 20
        elif meet == "Nong":
            dramatic_print("\nSeorang anak laki-laki kecil dengan pakaian kusut muncul dari kegelapan.")
            dramatic_print(YELLOW + "Nong:" + RESET + " 'Kakak! Kau mencari dia, kan?'")
            dramatic_print(YELLOW + "Nong:" + RESET + " 'Raja kuning itu menunggu orang sepertimu. Orang yang tidak takut.'")
            dramatic_print(YELLOW + "Nong:" + RESET + " 'Kau harus terus maju. Jangan mundur, apapun yang terjadi.'")
            dramatic_print(YELLOW + "Nong:" + RESET + " 'Aku sudah terlalu lama di sini. Tapi kau... kau bisa keluar.'")
            dramatic_print("(Anak itu menghilang dalam cahaya redup)")
            dramatic_print("(Insight dan keberuntunganmu meningkat melalui motivasi aneh.)")
            return 5, 30
        elif meet == "Pejuang Kehilangan":
            dramatic_print("\nSeorang prajurit berbaju zirah berkarat, dengan sengatan lama di badan.")
            dramatic_print(YELLOW + "Prajurit:" + RESET + " 'Lama tidak ada yang lewat sini...'")
            dramatic_print(YELLOW + "Prajurit:" + RESET + " 'Aku pernah berusaha bertemu dia. Raja kuning. Tapi aku kalah.'")
            dramatic_print(YELLOW + "Prajurit:" + RESET + " 'Kau lebih cerdas. Kau membawa senjata yang berbeda.'")
            dramatic_print(YELLOW + "Prajurit:" + RESET + " 'Coba kekuatan senjatamu melawan orang-orangnya jika mereka menghalangimu.'")
            dramatic_print("(Prajurit memberi tahu tentang jalur tersembunyi yang lebih kuat)")
            return -5, 15
        else:
            return 0, 0

    def spawn_enemies_for_location(key):
        base = 1
        if locations[key].get('type') == 'trap':
            base = 2
        if locations[key].get('type') == 'calm':
            base = 0
        count = base + random.randint(0, 2)
        # generate mysterious English names (no numbers) and unique per encounter
        possible_names = [
            "Thornshade", "Dusk Wraith", "Void Lurker", "Ashen Hollow", "Gloom Stalker",
            "Night Whisper", "Cinder Maw", "Mire Sentinel", "Echo Fiend", "Grim Hollow"
        ]
        random.shuffle(possible_names)
        enemies = []
        for i in range(count):
            en_hp = random.randint(10, 30)
            en_atk = random.randint(4, 12)
            en_name = possible_names[i % len(possible_names)]
            enemies.append({"name": en_name, "hp": en_hp, "max_hp": en_hp, "atk": en_atk})
        return enemies

    def location_dialogue(loc):
        name = loc['name']
        if 'Coding' in name:
            dramatic_print("\nSeorang mentor muncul dengan peralatan berbisik: 'Kode adalah bahasa alam semesta.'")
            dramatic_print(YELLOW + "Temanmu:" + RESET + " 'Jaga fokusmu, ada bug di balik batu itu.'")
            dramatic_print(YELLOW + "Mentor:" + RESET + " 'Oh ya, dengarkan sekali — sesuatu yang memantul dalam gelap itu misterius.'")
            dramatic_print(YELLOW + "Mentor:" + RESET + " 'Diceritakan orang-orang: apa yang terdengar dari gua lama?'")
        elif 'Bug' in name:
            dramatic_print("\nSeorang penjelajah berbadan besar: 'Hati-hati, jalanan berubah!'")
            dramatic_print(YELLOW + "Penjaga:" + RESET + " 'Kami kehilangan banyak yang mencoba berlari di sini.'")
            dramatic_print(YELLOW + "Penjelajah:" + RESET + " 'Ada satu hal yang ingin kuingatkan — suara memantul di sini. Disebut apa ya?'")
            dramatic_print(YELLOW + "Penjaga:" + RESET + " 'Ah iya, orang zaman dulu menyebutnya gema. Ingat itu sebaik mungkin, kan?'")
        elif 'Mirror' in name or 'Pool' in name:
            dramatic_print("\n" + YELLOW + "Suara dari air yang gaib:" + RESET + " 'Apa yang kau lihat, tak selalu dirimu.'")
            dramatic_print(YELLOW + "Bayangan:" + RESET + " 'Jawablah sebelum malam turun. Teka-teki ini menguji kebijakan.'")
            dramatic_print(YELLOW + "Air berkilau:" + RESET + " 'Kuberi petunjuk — aku berbicara tanpa mulut, mendengar tanpa telinga...'")
        elif 'Library' in name:
            dramatic_print("\n" + YELLOW + "Buku-buku berbisik:" + RESET + " 'Bacalah yang tersembunyi di antara halaman.'")
            dramatic_print(YELLOW + "Seorang kurator tua:" + RESET + " 'Setiap surat dimulai dengan sesuatu yang istimewa.'")
            dramatic_print(YELLOW + "Kurator:" + RESET + " 'Dengan teh, ada yang selalu bersama. Itulah hal pertama dari surat.'")
        elif 'Puzzle' in name or 'Gate' in name:
            dramatic_print("\n" + YELLOW + "Gerbang berderet:" + RESET + " 'TEKA-TEKI BERLAPIS MENUNGGU.'")
            dramatic_print(YELLOW + "Sebuah bisikan:" + RESET + " 'Jika kau telah mendengarkan dengan baik... jahaban sudah ada.'")
        elif 'Bazaar' in name:
            dramatic_print("\n" + YELLOW + "Pedagang:" + RESET + " 'Jam lama menyimpan rahasia waktu yang hilang.'")
            dramatic_print(YELLOW + "Asisten:" + RESET + " 'Tick-tock, tick-tock... ada cangkir teh di rak sana. Aneh banget!'")
        elif 'Orchard' in name:
            dramatic_print("\n" + YELLOW + "Angin membawa bisikan:" + RESET + " 'Pilih daun yang benar dan wewangian yang tepat.'")
            dramatic_print(YELLOW + "Pohon tua:" + RESET + " 'Ada yang hijau dan kecil, sering dibuat minuman. Apa namanya?'")
        else:
            dramatic_print("\n" + YELLOW + "Temanmu:" + RESET + " 'Kau tak pernah tahu apa yang menunggu.'")

    def offer_weapon_choices():
        nonlocal weapons_used
        dramatic_print("Sebagai hadiah quest, kau ditawari beberapa senjata unik. Pilih satu:")
        
        all_choices = [
            make_weapon("Axe of Echoes", 18, 8),
            make_weapon("Gleaming Rapier", 14, 20),
            make_weapon("Thunder Mace", 22, 3),
            make_weapon("Shadowblade", 20, 12),
            make_weapon("Lightbringer", 16, 10),
            make_weapon("Cursed Staff", 15, 15)
        ]
        
        # Filter out weapons that have already been chosen
        available_choices = [w for w in all_choices if w['name'] not in weapons_used]
        
        if not available_choices:
            dramatic_print("Tidak ada senjata baru tersedia lagi. Kau mempertahankan senjatamu sekarang.")
            return None
        
        for i, w in enumerate(available_choices, start=1):
            emoji = WEAPON_EMOJIS.get(w['name'], "🗡️")
            dramatic_print(f"{i}) {emoji} {w['name']:<20} | DMG: {w['damage']:>2} | Crit: {w['crit']:>2}%")
        
        while True:
            pick = input("Pilih senjata (nomor) atau (upgrade) untuk upgrade saat ini: ").strip().lower()
            
            if pick == "upgrade":
                return "upgrade"
            
            if pick.isdigit() and 1 <= int(pick) <= len(available_choices):
                idx = int(pick) - 1
                selected = available_choices[idx]
                weapons_used.add(selected['name'])
                dramatic_print(f"Kau memilih {WEAPON_EMOJIS.get(selected['name'], '🗡️')} {selected['name']}.")
                return selected
            
            dramatic_print("Pilihan tidak valid.")

    def try_upgrade_weapon(weapon):
        nonlocal insight
        cost = 20 * weapon['level']
        
        emoji = WEAPON_EMOJIS.get(weapon['name'], "🗡️")
        dramatic_print(f"\nOpsi Upgrade {emoji} {weapon['name']}:")
        dramatic_print(f"  Level: {weapon['level']}")
        dramatic_print(f"  Damage: {weapon['damage']}, Crit: {weapon['crit']}%")
        dramatic_print(f"  Cost: {cost} insight (Insightmu: {insight})")
        
        ans = input("Ingin upgrade? (y/n): ").strip().lower()
        if ans == 'y':
            if insight >= cost:
                insight -= cost
                weapon['level'] += 1
                weapon['damage'] += 5
                weapon['crit'] += 2
                dramatic_print(GREEN + f"✓ Upgrade sukses! {emoji} {weapon['name']} sekarang:" + RESET)
                dramatic_print(f"  Level: {weapon['level']}")
                dramatic_print(f"  Damage: {weapon['damage']}, Crit: {weapon['crit']}%")
            else:
                dramatic_print(f"✗ Insight tidak mencukupi. Butuh {cost}, kau punya {insight}.")
        else:
            dramatic_print("Kau memutuskan untuk mempertahankan senjatamu.")

    # Loop perjalanan
    while nyawa > 0 and not met_yellow and steps < 20:
        show_health(nyawa)
        dramatic_print(f"Step {steps}/20 | Insight: {insight} | Luck: {luck}")
        dramatic_print(f"Current Weapon: {WEAPON_EMOJIS.get(equipped['name'], '🗡️')} {equipped['name']} [Lvl {equipped['level']}]")
        dramatic_print(f"Lokasi Dikunjungi: {len(visited)}/8")
        
        dramatic_print("\n" + "═"*60)
        dramatic_print("Di depanmu tersedia beberapa jalur:")
        dramatic_print("═"*60)
        available = [(k, v) for k, v in locations.items() if k not in visited]
        if not available:
            dramatic_print("Tak ada jalur tersisa yang belum kau kunjungi.")
            break
        for k, v in available:
            label = f"{k}) {v['emoji']}  {YELLOW}{v['name']}{RESET} — {v['desc']}"
            dramatic_print(label)
        
        dramatic_print("\n(Ketik 'map' untuk lihat peta perjalananmu)")

        pilihan = input("Jalur mana yang ingin kamu pilih? (bisa ketik 'map' untuk lihat peta): ").strip()

        # Handle map viewing
        if pilihan.lower() == 'map' or pilihan.lower() == 'peta':
            stats = {
                "health": nyawa,
                "insight": insight,
                "luck": luck,
                "steps": steps,
                "weapon": f"{WEAPON_EMOJIS.get(equipped['name'], '🗡️')} {equipped['name']} [Lvl {equipped['level']}]"
            }
            show_map(visited, None, stats)
            continue

        if pilihan not in locations:
            dramatic_print("Pilihan tidak dikenali — kau kehilangan waktu dan beberapa tenaga.")
            nyawa -= 10
            continue
        if pilihan in visited:
            dramatic_print("Sudah dikunjungi — jalur itu tak bisa dipilih lagi.")
            nyawa -= 5
            continue

        steps += 1

        d_nyawa, d_insight = encounter_side_character()
        nyawa += d_nyawa
        insight += d_insight

        loc = locations[pilihan]
        visited.add(pilihan)
        dramatic_print(f"\nKau menuju {YELLOW}{loc['name']}{RESET}.\n")

        # dialogues
        location_dialogue(loc)

        # spawn enemies
        enemies = spawn_enemies_for_location(pilihan)
        if enemies:
            dramatic_print(f"Musuh muncul! Jumlah: {len(enemies)}")
            action = input("Bertarung atau lari? (fight/flee): ").strip().lower()
            if action == 'flee' or action == 'lari':
                if random.randint(1, 100) <= (50 + luck//2):
                    dramatic_print("Kau berhasil melarikan diri.")
                    continue
                else:
                    dramatic_print("Pelarian gagal — musuh menyerang!")

            # combat loop
            while enemies and nyawa > 0:
                dramatic_print("Musuh yang tersisa:")
                for i, e in enumerate(enemies, start=1):
                    dramatic_print(f"{i}) {e['name']} ❤️  {e['hp']}/{e['max_hp']} | 🗡️  ATK:{e['atk']}")
                
                equipped_emoji = WEAPON_EMOJIS.get(equipped['name'], "🗡️")
                dramatic_print(f"Senjatamu: {equipped_emoji} {equipped['name']} (DMG: {equipped['damage']}, Crit: {equipped['crit']}%)")
                
                dramatic_print(f"\nOpsi: (1) Serang | (2) Gunakan Item | (3) Lari")
                choice = input("Pilih musuh/aksi (nomor musuh, 'item', atau 'lari'): ").strip().lower()
                
                if choice == 'item' or choice == '2':
                    nyawa, luck, inventory, active_boosts = use_inventory_item(inventory, active_boosts, nyawa, luck, equipped)
                    # Skip enemy attack when using item
                    continue
                elif choice == 'lari' or choice == '3':
                    if random.randint(1, 100) <= (50 + luck//2):
                        dramatic_print("Kau berhasil melarikan diri.")
                        break
                    else:
                        dramatic_print("Pelarian gagal — musuh menyerang!")
                
                if choice.isdigit() and 1 <= int(choice) <= len(enemies):
                    idx = int(choice) - 1
                    target = enemies[idx]
                    base = equipped['damage'] + random.randint(-2, 3)
                    
                    # Apply damage boost if active
                    if 'damage' in active_boosts:
                        boost_val, boost_turns = active_boosts['damage']
                        base += boost_val
                        boost_turns -= 1
                        if boost_turns <= 0:
                            del active_boosts['damage']
                            dramatic_print("(Damage boost wears off)")
                        else:
                            active_boosts['damage'] = (boost_val, boost_turns)
                    
                    crit_roll = random.randint(1, 100)
                    is_crit = crit_roll <= equipped['crit']
                    dmg = base * (2 if is_crit else 1)
                    target['hp'] -= dmg
                    
                    # Enhanced damage display
                    crit_text = " [CRITICAL!]" if is_crit else ""
                    print(RED + f"-{dmg}" + crit_text + RESET)
                    dramatic_print(f"Kau menyerang {target['name']} dengan {equipped_emoji} {equipped['name']}." + (" SERANGAN KRITIS!" if is_crit else ""))
                    show_entity_health(target['name'], max(0, target['hp']), target.get('max_hp', 1))
                    
                    if target['hp'] <= 0:
                        dramatic_print(RED + f"{target['name']} {SKULL_EMOJI} TEWAS." + RESET)
                        insight += 5
                        enemies.pop(idx)

                # enemies attack
                if enemies:
                    attacker = random.choice(enemies)
                    edmg = random.randint(1, attacker['atk'])
                    
                    # Apply defense boost if active
                    if 'defense' in active_boosts:
                        reduce_val, reduce_turns = active_boosts['defense']
                        edmg = max(1, edmg - reduce_val)
                        reduce_turns -= 1
                        if reduce_turns <= 0:
                            del active_boosts['defense']
                        else:
                            active_boosts['defense'] = (reduce_val, reduce_turns)
                    
                    nyawa -= edmg
                    # show enemy damage to player in red
                    print(RED + f"-{edmg}" + RESET)
                    dramatic_print(f"{attacker['name']} menyerang dan memberi {edmg} damage padamu.")
                    # show player's HP after taking damage
                    show_health(nyawa)
                    if nyawa <= 0:
                        break

            # if combat ended with player's victory (enemies cleared)
            if not enemies and nyawa > 0:
                # highlight victory in capslock, yellow, with trophy
                print(YELLOW + "KAMU MENANG!" + RESET + " " + TROPHY)
                
                # Menu pilihan setelah kemenangan
                dramatic_print("\n" + "═"*60)
                dramatic_print("Apa yang ingin kamu lakukan?")
                dramatic_print("  1) Upgrade senjata dengan insight")
                dramatic_print("  2) Restore kesehatan (HP +25)")
                dramatic_print("═"*60)
                
                victory_choice = input("Pilihan (1/2): ").strip()
                
                if victory_choice == '1':
                    dramatic_print("\nKau memilih upgrade senjata.")
                    insight_cost = 20 + equipped['level'] * 5
                    if insight >= insight_cost:
                        equipped['level'] += 1
                        equipped['damage'] += 5
                        equipped['crit'] += 2
                        insight -= insight_cost
                        emoji = WEAPON_EMOJIS.get(equipped['name'], '🗡️')
                        dramatic_print(GREEN + f"✓ Upgrade sukses! {emoji} {equipped['name']} sekarang:" + RESET)
                        dramatic_print(f"  Level: {equipped['level']}")
                        dramatic_print(f"  Damage: {equipped['damage']}, Crit: {equipped['crit']}%")
                    else:
                        dramatic_print(f"Insight tidak cukup. Butuh {insight_cost}, punya {insight}.")
                        dramatic_print("HP kamu restore +25 sebagai ganti.")
                        nyawa = min(100, nyawa + 25)
                        show_health(nyawa)
                else:
                    dramatic_print("\nKau memilih restore kesehatan.")
                    heal_amount = 25
                    nyawa = min(100, nyawa + heal_amount)
                    dramatic_print(GREEN + f"✓ HP pulih {heal_amount} poin!" + RESET)
                    show_health(nyawa)
                
                # Item treasure chance
                if random.randint(1, 100) <= 40:
                    item_drop = random.choice(list(ITEM_TYPES.keys()))
                    if item_drop not in inventory:
                        inventory[item_drop] = 0
                    inventory[item_drop] += 1
                    item_emoji = ITEM_TYPES[item_drop]['emoji']
                    dramatic_print(GREEN + f"✓ Musuh menjatuhkan... {item_emoji} {item_drop}!" + RESET)



        # effects after actions
        ltype = loc.get('type', 'explore')
        if ltype == 'calm':
            dramatic_print("Di tempat yang tenang, bisikan pengetahuan menambah wawasanmu.")
            insight += 20
            luck += 10
        elif ltype == 'trap':
            dramatic_print("Jebakan dan kilometer berbahaya menguji keberanianmu.")
            if random.randint(1, 100) > (50 - luck//2):
                dramatic_print("Kau selamat dengan luka kecil.")
                nyawa -= 10
            else:
                dramatic_print("Kecelakaan! Kau terluka parah.")
                nyawa -= 30
        elif ltype == 'clue':
            clues = loc.get('clues', [])
            answers = loc.get('answers', [])
            success = play_clue_puzzle(clues, answers)
            if success:
                dramatic_print("Petunjuk memberimu wawasan mendalam.")
                dramatic_print("Quest selesai! Sebagai hadiah, pilihlah sebuah senjata unik.")
                weapon_choice = offer_weapon_choices()
                
                if weapon_choice == "upgrade":
                    dramatic_print(f"Kau memilih untuk mengupgrade senjatamu yang sekarang.")
                    try_upgrade_weapon(equipped)
                elif weapon_choice:
                    dramatic_print(f"Kau mengganti senjatamu menjadi {WEAPON_EMOJIS.get(weapon_choice['name'], '🗡️')} {weapon_choice['name']}.")
                    equipped = weapon_choice
                    try_upgrade_weapon(equipped)
                else:
                    dramatic_print("Semua senjata untuk reward telah dimunculkan sebelumnya.")
                    # Offer upgrade instead
                    try_upgrade_weapon(equipped)
                    
                if pilihan == '4':
                    secret_unlocked = True
                    dramatic_print("Gerbang bergetar — sebuah jalan rahasia mungkin terbuka.")
            else:
                dramatic_print("Kegagalan membuatmu kelelahan dan terluka oleh jebakan magis.")
                nyawa -= 15
        else:
            dramatic_print("Kau menelusuri tempat baru dan menemukan potongan informasi.")
            insight += 10

        # Update player stats for map
        nyawa = max(0, nyawa)  # Ensure health doesn't go negative during display
        
        # Offer to view map after visiting location
        dramatic_print("\n" + "═" * 60)
        view_map_choice = input("Ingin lihat peta perjalananmu? (y/n): ").strip().lower()
        if view_map_choice == 'y' or view_map_choice == 'ya':
            stats = {
                "health": nyawa,
                "insight": insight,
                "luck": luck,
                "steps": steps,
                "weapon": f"{WEAPON_EMOJIS.get(equipped['name'], '🗡️')} {equipped['name']} [Lvl {equipped['level']}]"
            }
            show_map(visited, pilihan, stats)
        dramatic_print("═" * 60 + "\n")

        # Check condition to meet Yellow King (Multiple paths)
        yellow_king_conditions = [
            insight >= 80,  # Path 1: Through knowledge gathering
            (secret_unlocked and insight >= 50),  # Path 2: Through secret discovery
            (len(visited) >= 5 and steps >= 8 and equipped['level'] >= 2),  # Path 3: Through exploration & preparation
            (steps >= 15 and nyawa >= 40),  # Path 4: Through long survival
            (nyawa <= 20 and random.randint(1, 100) <= 30),  # Path 5: Through desperate encounter near death
        ]
        
        if any(yellow_king_conditions):
            # Calculate meeting chance based on multiple factors
            base_chance = 10
            base_chance += min(insight, 50)  # Add insight factor (max +50)
            base_chance += (len(visited) * 3)  # Add exploration factor
            base_chance += (equipped['level'] * 5)  # Add weapon preparation factor
            
            if random.randint(1, 100) <= min(base_chance, 90):  # Cap at 90%
                dramatic_print("\n" + "═"*60)
                dramatic_print("Sebuah bayangan mengerucut — sosok misterius menampakkan diri...")
                dramatic_print("Cahaya kuning aneh memancar dari keseluruhannya.")
                dramatic_print("Namanya hanya disebut dalam bisik gua: YELLOW KING.")
                dramatic_print("Ia tampak mengetahui setiap langkahmu dengan sempurna.")
                dramatic_print("═"*60)
                met_yellow = True
                break

    # akhir perjalanan
    if met_yellow and nyawa > 0:
        dramatic_print("\n" + "═"*60)
        dramatic_print("PERTEMUAN DENGAN YELLOW KING")
        dramatic_print("═"*60 + "\n")
        
        dramatic_print("Kau berdiri di hadapan Yellow King. Ia duduk di singgasananya yang tersembunyi di dalam gua.")
        dramatic_print("Yellow King: 'Akhirnya kau datang. Aku telah menunggu petualang yang membaca tanda-tanda alam.'")
        dramatic_print("Yellow King: 'Berapa banyak yang kau pelajari dalam perjalananmu? Berapa banyak rahasia yang kau buka?'")
        
        dramatic_print(f"\nPengetahuanmu (Insight): {insight}")
        dramatic_print(f"Keberuntunganmu (Luck): {luck}")
        dramatic_print(f"Senjata Akhir: {WEAPON_EMOJIS.get(equipped['name'], '🗡️')} {equipped['name']} [Level {equipped['level']}]")
        dramatic_print(f"Kesehatan Tersisa: {nyawa}")
        
        # Multiple endings based on player's stats
        if insight >= 100:
            dramatic_print("\n⭐ ENDING SEJATI: KEEPER OF ANCIENT WISDOM ⭐\n")
            dramatic_print("Yellow King mengangguk dengan puas: 'Kau telah mengumpulkan semua pengetahuan yang tersebar.'")
            dramatic_print("Yellow King: 'Sekarang aku dapat mempercayaimu untuk menjaga rahasia gua ini.'")
            dramatic_print("Yellow King: 'Kau akan menjadi penjaga baru. Sebaliknya, pengetahuan sejati dunia akan menjadi milikmu.'")
            dramatic_print("Cahaya emas turun dari atas gua, menerangi jalan menuju wawasan yang tak terbatas.")
            dramatic_print("Perjalananmu tidak berakhir — ia baru dimulai.")
        elif secret_unlocked and insight >= 50:
            dramatic_print("\n🔮 ENDING: SEEKER OF SECRETS 🔮\n")
            dramatic_print("Yellow King: 'Kau menemukan jalan rahasia. Itu menunjukkan kecerdikan sejatimu.'")
            dramatic_print("Yellow King: 'Ambil pengetahuan ini. Dunia luar tidak akan mengerti, tapi kau akan hidup berbeda.'")
            dramatic_print("Yellow King mengulurkan buku tebal berisi peta sejati dari gua.")
            dramatic_print("Kau pergi dengan pengetahuan yang dapat mengubah nasib negeri.")
        elif equipped['level'] >= 3 and luck >= 30:
            dramatic_print("\n⚔️  ENDING: WARRIOR OF DESTINY ⚔️\n")
            dramatic_print("Yellow King: 'Kau memiliki kekuatan yang langka dan keberuntungan yang berkelanjutan.'")
            dramatic_print("Yellow King: 'Pergi ke dunia dan gunakan senjatamu untuk keadilan.'")
            dramatic_print(f"Dengan senjata menakjubkan {equipped['name']} di tangan, kau meninggalkan gua.")
            dramatic_print("Media akan menulis tentang pahlawan misterius yang muncul dari kedalaman bumi.")
        elif nyawa >= 60:
            dramatic_print("\n💪 ENDING: SURVIVOR'S TRIUMPH 💪\n")
            dramatic_print("Yellow King: 'Kau bertahan menurut apa yang aku lihat. Itu sudah cukup untuk menjalani kehidupan yang bermakna.'")
            dramatic_print("Yellow King: 'Pergilah. Ceritakan kisahmu kepada siapa saja yang mau mendengarkan.'")
            dramatic_print("Kau meninggalkan gua dengan kepala tegak, bertahan dari apa yang ditakdirkan untukmu.")
        else:
            dramatic_print("\n🌙 ENDING: WHISPERS IN THE DARK 🌙\n")
            dramatic_print("Yellow King: 'Kau datang hampir terlalu terlambat. Tapi kau masih hidup.'")
            dramatic_print("Yellow King: 'Itu adalah bentuk kemenangan yang langka. Pergilah sebelum gua ini mengklaim jiwamu.'")
            dramatic_print("Dengan tergoyang, kau berjalan keluar dari gua dengan perasaan bahwa ada sesuatu yang lebih besar menunggu.")
        
        dramatic_print("\n" + "═"*60)
        dramatic_print("THANKS FOR PLAYING - WORLD OF MISERY ✨")
        dramatic_print("═"*60)
        print(TROPHY)
        
    elif nyawa > 0:
        dramatic_print("\n" + "═"*60)
        dramatic_print("Perjalanan berhenti sejenak — kau selamat untuk sekarang, namun misteri belum tuntas.")
        dramatic_print("Kau keluar dari gua dengan lebih banyak pertanyaan daripada jawaban.")
        print(SWORD_EMOJI)
        dramatic_print("═"*60)
    else:
        dramatic_print("\n" + "═"*60)
        dramatic_print(RED + "NYAWAMU HABIS. PETUALANGAN BERAKHIR." + RESET)
        dramatic_print("Jasadmu dibiarkan di kedalaman gua, menjadi bagian dari misteri berikutnya.")
        print(SKULL_EMOJI)
        dramatic_print("═"*60)


def game_utama():
    while True:
        play_once()
        lagi = input("Main lagi? (y/n): ").strip().lower()
        if lagi != 'y':
            dramatic_print("Terima kasih sudah bermain. Sampai jumpa!")
            break


if __name__ == "__main__":
    game_utama()
