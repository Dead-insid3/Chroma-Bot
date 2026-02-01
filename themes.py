# CHROMA Theme Library
# Para adicionar novos temas, siga o formato: "chave": {"roles": [], "nicks": [], "colors": []}

db = {
    # --- TEMAS GERAIS ---
    "fps": {
        "roles": ["Sniper", "Rusher", "Camper", "Tryhard", "MVP", "Noob", "Pro Player", "Capitão", "Bot"],
        "nicks": ["{user} 404", "iAm{user}", "xX_{user}_Xx", "Lagado", "AFK", "Smurf", "AimGod", "Tóxico"],
        "colors": [0x00FF00, 0xFF0000, 0x00FFFF, 0xFFA500, 0x32CD32]
    },
    "rpg": {
        "roles": ["Paladino", "Mago", "Ladino", "Bardo", "Clérigo", "Necromante", "Rei", "Guardião", "Ferreiro"],
        "nicks": ["Sir {user}", "Lord {user}", "Mestre {user}", "O Sábio", "O Bravo", "Dark {user}", "Elf {user}"],
        "colors": [0xFFD700, 0xC0C0C0, 0x8B4513, 0x4B0082, 0x800000]
    },
    "tech": {
        "roles": ["SysAdmin", "FullStack", "Backend", "Bug Hunter", "Root", "Hacker", "Bot", "Tester"],
        "nicks": ["< {user} />", "sudo {user}", "dev.{user}", "System32", "Error 404", "Null", "Localhost"],
        "colors": [0x0000FF, 0x808080, 0x00CED1, 0x4682B4]
    },

    # --- AESTHETICS ---
    "soft": {
        "roles": ["Angel", "Dreamer", "Baby", "Honey", "Softie", "Star", "Moon Child", "Love"],
        "nicks": ["Sweet {user}", "{user} <3", "Baby {user}", "🌸 {user}", "✨ {user}", "Mochi", "Bunny"],
        "colors": [0xFFB6C1, 0xFFFACD, 0xE6E6FA, 0xF0FFF0, 0xFFE4E1]
    },
    "dark": {
        "roles": ["Witch", "Vampire", "Void", "Shadow", "Ghost", "Reaper", "Phantom", "Omen"],
        "nicks": ["Lua", "Blood", "Hex", "Grim", "Abyss", "Nocturne", "Eclipse", "Crow"],
        "colors": [0x000000, 0x540038, 0x2F3136, 0x483D8B]
    }
}

def get_themes_list():
    return [(k.upper(), k) for k in db.keys()]