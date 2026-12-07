
adventurers_guild = {
    "guild_name": "Silver Dragon Adventurers Guild",
    "city": "Eldoria, Market District",
    "founded_year": 1287,
    "is_recruiting": False,
    "leadership": {
        "guild_master": "Aldric Stormborn",
        "treasurer": "Mira Goldfinger",
        "contacts": {"raven_post": "tower-3@eldoria.guild", "signal_fire": "North Hill"},
    },
    "branches": {
        "warriors_hall": {
            "leader": "Sir Bran Ironwall",
            "gold_reserve": 12500.40,
            "training_grounds": ["Sword Arena", "Siege Yard", "Shield Wall Court"],
        },
        "mages_tower": {
            "leader": "Archmage Selene Vey",
            "gold_reserve": 30200.00,
            "training_grounds": ["Arcane Library", "Elemental Chamber"],
        },
        "rangers_lodge": {
            "leader": "Fenwick Swiftarrow",
            "gold_reserve": 8750.25,
            "training_grounds": ["Archery Range", "Forest Trail"],
        },
    },
    "adventurers": [
        {
            "id": "A-101",
            "name": "Thorin Oakenhelm",
            "age": 87,
            "race": "Dwarf",
            "branch": "warriors_hall",
            "level": 14,
            "is_veteran": True,
            "inventory": ["Battle Axe", "Iron Shield", "Healing Potion"],
            "quests_completed": {"Goblin Caves": 3, "Bandit Camp": 1},
            "home_address": ("Stonebeard Street 4", "Eldoria", "Mountain Gate"),
        },
        {
            "id": "A-102",
            "name": "Lyra Moonwhisper",
            "age": 213,
            "race": "Elf",
            "branch": "mages_tower",
            "level": 19,
            "is_veteran": True,
            "inventory": ["Staff of Frost", "Spellbook", "Mana Crystal", "Healing Potion"],
            "quests_completed": {"Lich Crypt": 2, "Dragon Lair": 1, "Haunted Mill": 4},
            "home_address": ("Silverleaf Grove 1", "Eldoria", "Elven Quarter"),
        },
        {
            "id": "A-103",
            "name": "Pip Quickfingers",
            "age": 24,
            "race": "Halfling",
            "branch": "rangers_lodge",
            "level": 6,
            "is_veteran": False,
            "inventory": ["Short Bow", "Lockpicks"],
            "quests_completed": {"Lost Sheep": 5},
            "home_address": ("Burrow 12", "Shirevale", " Green Hills "),
        },
        {
            "id": "A-104",
            "name": "Grak the Unlucky",
            "age": 31,
            "race": "Orc",
            "branch": "warriors_hall",
            "level": 3,
            "is_veteran": False,
            "inventory": [],
            "quests_completed": {},
            "home_address": None,
        },
    ],
    "guild_hall_status": {
        "armory": "Stocked (78%)",
        "tavern": "Open",
        "portal": "Closed for Repairs",
    },
}
print()

# ---------------------------------------------------------------------------
# Рівень "Новачок" (доступ по ключах)
# ---------------------------------------------------------------------------
# 1. Вивести ім'я майстра гільдії (guild_master).
# 2. Вивести назву ОСТАННЬОГО тренувального майданчика вежі магів (mages_tower).
# 3. Вивести місто (другий елемент кортежу home_address) третього шукача пригод.
# 4. Вивести статус порталу (portal) з guild_hall_status.
# 5. Безпечно (через .get) спробувати дістати ключ "mascot" з гільдії
#    і вивести "Немає талісмана", якщо його не існує.


# ---------------------------------------------------------------------------
# Рівень "Мідл" (цикли та фільтрація)
# ---------------------------------------------------------------------------
# 6. Вивести ім'я та рівень (level) кожного шукача пригод.
for value in adventurers_guild.get('adventurers'):
    print(f'{value['name']} : level: {value['level']}')
# 7. Порахувати загальний запас золота (gold_reserve) всіх відділень:
gold_reserverd = 0

for value in adventurers_guild['branches'].values():
    gold_reserverd += value.get('gold_reserve')
    print(gold_reserverd)
#    а) через цикл for з лічильником;
#    б) одним рядком через sum().
gold_reserverd = 0
list_comp = [value.get('gold_reserve') for value in adventurers_guild['branches'].values()]
print(list_comp)
gold_reserverd = sum(list_comp)
print(gold_reserverd)
# 8. Вивести ID усіх ветеранів (is_veteran: True).
#    Для не-ветеранів вивести: "Шукач A-10X ще не ветеран".
# 9. Порахувати, скільки шукачів пригод мають "Healing Potion" в інвентарі.
# 10. Для кожного відділення вивести його назву та кількість майданчиків.


# ---------------------------------------------------------------------------
# Рівень "Просунутий" (агрегація, comprehension, None)
# ---------------------------------------------------------------------------
# 11. Для кожного шукача порахувати загальну кількість виконаних квестів
#     (сума значень quests_completed) і вивести "ім'я: N квестів".
for value in adventurers_guild.get('adventurers'):
    print(f'{value['name']}:{len(value['quests_completed'])}')


# 12. Знайти шукача з найвищим рівнем (підказка: max(..., key=...)).
# 13. Через dict comprehension створити словник {id: name} для всіх шукачів.
# 14. Згрупувати імена шукачів за відділенням:
#     {"warriors_hall": [...], "mages_tower": [...], ...}
# 15. Вивести квартал (третій елемент home_address) кожного шукача.
#     Врахуй, що адреса може бути None, а в рядку можуть бути зайві пробіли.
# 16. Відсортувати шукачів за віком (від молодшого) і вивести "ім'я (вік)".
# 17. Знайти відділення з найбільшим запасом золота та ім'я його лідера.
# 18. Додати новий предмет "Rusty Dagger" в інвентар Grak the Unlucky,
#     знайшовши його за ім'ям (не за індексом!), і вивести його інвентар.