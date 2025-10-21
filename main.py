# ==================================================
# ЗАДАЧА 1: Игра по типу Scrabble (10 раундов, несколько игроков)


points_to_letters = {
    1: ['A', 'E', 'I', 'O', 'U', 'L', 'N', 'S', 'T', 'R', 'А', 'В', 'Е', 'И', 'Н', 'О', 'С', 'Т'],
    2: ['D', 'G', 'Д', 'К', 'Л', 'М', 'П', 'У'],
    3: ['B', 'C', 'M', 'P', 'Б', 'Г', 'Ё', 'Ь', 'Я'],
    4: ['F', 'H', 'V', 'W', 'Y', 'Р', 'Й', 'Ы'],
    5: ['K', 'Ж', 'З', 'Ч', 'Ц'],
    8: ['J', 'X', 'Ш', 'Э', 'Ю', 'Х'],
    10: ['Q', 'Z', 'Ф', 'Щ', 'Ъ']
}

# буква -> балл
letter_to_points = {}
for points, letters in points_to_letters.items():
    for letter in letters:
        letter_to_points[letter] = points

# Спрашиваем, сколько игроков
num_players = int(input("Сколько игроков? "))
players = []
scores = []

# Регистрируем игроков
for i in range(num_players):
    name = input(f"Введите имя игрока {i + 1}: ")
    players.append(name)
    scores.append(0)  # начальный счёт — 0

# Играем 10 раундов
for round_num in range(1, 11):
    print(f"\n--- Раунд {round_num} ---")
    for i in range(num_players):
        word = input(f"{players[i]}, введите слово: ").upper()
        total = 0
        for letter in word:
            if letter in letter_to_points:
                total += letter_to_points[letter]
            else:
                print(f"Буква '{letter}' не учитывается.")
        scores[i] += total
        print(f"{players[i]} получает {total} очков. Всего: {scores[i]}")

# Выводим итоги
print("\n--- Игра окончена! ---")
for i in range(num_players):
    print(f"{players[i]}: {scores[i]} очков")

# Определяем победителя
winner_index = scores.index(max(scores)) # Использовала max для определения у кого больше всего баллов
print(f"\n Победил(а) {players[winner_index]}!")

# ==================================================
# ЗАДАЧА 2: Рюкзак туриста


# Словарь: вещь -> вес в граммах
backpack = {
    'Зажигалка': 20,
    'Компас': 100,
    'Фрукты': 500,
    'Рубашка': 300,
    'Термос': 1000,
    'аптечка': 200,
    'Куртка': 600,
    'Бинокль': 400,
    'Удочка': 1300,
    'Салфетки': 40,
    'Бутерброды': 800,
    'Палатка': 5500,
    'Спальный мешок': 2500,
    'Изолента': 250,
    'Котел': 3000
}

# Спрашиваем у пользователя, сколько кг он может взять
max_weight_kg = float(input("Сколько кг вы можете взять? "))
max_weight_g = max_weight_kg * 1000  # переводим в граммы, как в словаре

print(f"\nВы можете взять вещи весом до {max_weight_g} грамм.")

# Ищем, какие вещи "легко поместятся" — то есть их вес <= max_weight_g
easy_items = []
for item, weight in backpack.items():
    if weight <= max_weight_g:
        easy_items.append(item)

# Выводим результат
print("\nВещи, которые легко поместятся в рюкзак:")
for item in easy_items:
    print(f" - {item} ({backpack[item]} г)")

# Если ничего не подошло
if len(easy_items) == 0:
    print("К сожалению, ни одна вещь не помещается в рюкзак.")

# ==================================================
# ЗАДАЧА 3: Телефонная книга

# Создаём телефонную книгу — словарь, где ключ = имя, значение = словарь с данными
note_book = {
    "Маша": {
        "tel": "+7922123561",
        "vk": "vk.com/masha321",
        "youtube": "youtube.com/masha321",
        "telegram": "t.me/masha321"
    },
    "Петя": {
        "tel": "+7912345678",
        "vk": "vk.com/petya123",
        "youtube": "youtube.com/petya123",
        "telegram": "t.me/petya123"
    },
    "Аня": {
        "tel": "+7900987654",
        "vk": "vk.com/anya456",
        "youtube": "youtube.com/anya456",
        "telegram": "t.me/anya456"
    }
}

# Просим пользователя ввести имя
user_search = input("Введите имя из списка контактов: ").capitalize()

# Проверяем, есть ли такое имя в телефонной книге
if user_search in note_book:
    print(f"\n--- Информация о {user_search} ---")
    contact = note_book[user_search]  # получаем словарь с данными
    print(f"Телефон: {contact['tel']}")
    print(f"VK: {contact['vk']}")
    print(f"YouTube: {contact['youtube']}")
    print(f"Telegram: {contact['telegram']}")
else:
    print(f"Контакт '{user_search}' не найден.")