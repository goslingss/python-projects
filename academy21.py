import telebot
import random
from telebot import types

TOKEN = '8483696484:AAHmiGOYReQweS74C9PCdsxtrolwMC5M6cs'
bot = telebot.TeleBot(TOKEN)

user_states = {}


questions = {
    'junior': [
        {"question": "Что такое переменная в программировании?",
         "options": ["Место для хранения данных", "Функция", "Цикл"], "correct": 0, "direction": "general"},
        {"question": "Какой язык используется для веб-разработки?", "options": ["Python", "HTML", "Assembler"],
         "correct": 1, "direction": "frontend"},
        {"question": "Что такое цикл в коде?", "options": ["Повторение действий", "Хранение данных", "Функция"],
         "correct": 0, "direction": "general"},
        {"question": "Какой инструмент для контейнеризации?", "options": ["Docker", "SQL", "HTML"], "correct": 0,
         "direction": "devops"},
        {"question": "Что такое база данных?", "options": ["Хранилище данных", "Язык", "Сервер"], "correct": 0,
         "direction": "databases"},
        {"question": "Какой язык для мобильной разработки?", "options": ["Kotlin", "C++", "SQL"], "correct": 0,
         "direction": "mobile"},
        {"question": "Что такое алгоритм?", "options": ["Последовательность шагов", "Данные", "Программа"],
         "correct": 0, "direction": "algorithms"},
        {"question": "Какой фреймворк для Python?", "options": ["Django", "HTML", "C"], "correct": 0,
         "direction": "backend"},
        {"question": "Что такое нейронная сеть?", "options": ["Модель ИИ", "База данных", "Цикл"], "correct": 0,
         "direction": "ml"},
        {"question": "Какой язык для кибербезопасности?", "options": ["Python", "Assembler", "HTML"], "correct": 0,
         "direction": "cybersecurity"},
    ],
    'middle': [
        {"question": "Что такое SQL?", "options": ["Язык запросов к БД", "Фреймворк", "Алгоритм"], "correct": 0,
         "direction": "databases"},
        {"question": "Что такое Docker?", "options": ["Виртуализация", "База данных", "Игра"], "correct": 0,
         "direction": "devops"},
        {"question": "Как работает REST API?", "options": ["Передача данных по HTTP", "Хранение", "Цикл"], "correct": 0,
         "direction": "backend"},
        {"question": "Что такое микросервис?", "options": ["Независимый сервис", "Монолит", "База"], "correct": 0,
         "direction": "architecture"},
        {"question": "Какой алгоритм для сортировки?", "options": ["QuickSort", "Bubble", "Linear"], "correct": 0,
         "direction": "algorithms"},
        {"question": "Что такое Kubernetes?", "options": ["Оркестрация контейнеров", "БД", "Язык"], "correct": 0,
         "direction": "devops"},
        {"question": "Какой инструмент для мобильного UI?", "options": ["SwiftUI", "SQL", "C"], "correct": 0,
         "direction": "mobile"},
        {"question": "Что такое TensorFlow?", "options": ["Библиотека для ML", "БД", "Сервер"], "correct": 0,
         "direction": "ml"},
        {"question": "Какой протокол для сетей?", "options": ["TCP/IP", "SQL", "HTML"], "correct": 0,
         "direction": "os_networks"},
        {"question": "Что такое уязвимость?", "options": ["Слабое место в системе", "Алгоритм", "Данные"], "correct": 0,
         "direction": "cybersecurity"},
    ],
    'senior': [
        {"question": "Что такое микросервисная архитектура?",
         "options": ["Монолит", "Разделение на сервисы", "База данных"], "correct": 1, "direction": "architecture"},
        {"question": "Как работает алгоритм сортировки слиянием?",
         "options": ["Рекурсивно делит массив", "Пузырьком", "Линейно"], "correct": 0, "direction": "algorithms"},
        {"question": "Что такое HighLoad?", "options": ["Обработка большого трафика", "БД", "Цикл"], "correct": 0,
         "direction": "backend"},
        {"question": "Какой инструмент для DevOps?", "options": ["Ansible", "HTML", "C"], "correct": 0,
         "direction": "devops"},
        {"question": "Что такое ROS?", "options": ["Фреймворк для робототехники", "БД", "Язык"], "correct": 0,
         "direction": "robotics"},
        {"question": "Какой движок для игр?", "options": ["Unreal", "SQL", "Python"], "correct": 0,
         "direction": "gamedev"},
        {"question": "Что такое криптография?", "options": ["Шифрование данных", "Алгоритм", "Сервер"], "correct": 0,
         "direction": "cybersecurity"},
        {"question": "Какой язык для ОС?", "options": ["Assembler", "HTML", "Java"], "correct": 0,
         "direction": "os_networks"},
        {"question": "Что такое компьютерное зрение?", "options": ["Обработка изображений ИИ", "БД", "Цикл"],
         "correct": 0, "direction": "ml"},
        {"question": "Какой паттерн для архитектуры?", "options": ["SOA", "Bubble", "Linear"], "correct": 0,
         "direction": "architecture"},
    ]
}

# === Каталог навыков ===
skills_catalog = {
    "general": "Основы программирования: переменные, циклы, функции (C, Python)",
    "frontend": "Веб-разработка: HTML, CSS, JS, TypeScript, SPA, PWA",
    "backend": "Серверная разработка: Python, Java, Go, C#, REST API, HighLoad",
    "devops": "Инфраструктура: Ansible, Docker, Kubernetes, Nginx, облака",
    "databases": "Базы данных: SQL, реляционные/нереляционные БД, MongoDB",
    "mobile": "Мобильная разработка: Android (Kotlin), iOS (Swift)",
    "algorithms": "Алгоритмы: структуры данных, графы, сортировка, оптимизация",
    "ml": "Машинное обучение: Python, TensorFlow, нейронные сети, компьютерное зрение",
    "architecture": "Архитектура ПО: UML, SOA, микросервисы, распределенные системы",
    "cybersecurity": "Кибербезопасность: криптография, сети, анализ уязвимостей",
    "robotics": "Робототехника: ROS, AVR, ARM, программирование устройств",
    "gamedev": "Игровая разработка: Unity, Unreal, C++, алгоритмы графики, ИИ",
    "os_networks": "ОС и сети: Linux, Assembler, ядро ОС, настройка сетей"
}

# === Топ профессий ===
professions = [
    {"name": "Frontend-разработчик", "salary": "100k-200k руб.", "skills": "HTML, CSS, JS, React, TypeScript"},
    {"name": "Backend-разработчик", "salary": "120k-250k руб.", "skills": "Python, Java, SQL, REST API, Docker"},
    {"name": "DevOps-инженер", "salary": "150k-300k руб.", "skills": "Ansible, Kubernetes, Linux, CI/CD"},
    {"name": "Data Scientist", "salary": "130k-280k руб.", "skills": "Python, TensorFlow, SQL, статистика"},
    {"name": "Mobile-разработчик", "salary": "110k-220k руб.", "skills": "Kotlin, Swift, Android/iOS SDK"},
    {"name": "Архитектор ПО", "salary": "160k-320k руб.", "skills": "UML, SOA, микросервисы, проектирование"},
    {"name": "Специалист по кибербезопасности", "salary": "140k-270k руб.",
     "skills": "Криптография, сети, анализ уязвимостей"},
    {"name": "GameDev-разработчик", "salary": "120k-250k руб.", "skills": "Unity, Unreal, C++, алгоритмы графики"},
    {"name": "Инженер по робототехнике", "salary": "130k-260k руб.", "skills": "ROS, AVR, ARM, электроника"},
    {"name": "Сетевой инженер", "salary": "100k-200k руб.", "skills": "Linux, сети, Assembler, ядро ОС"},
]


# === Главное меню ===
def main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add("Пройти тест", "Сыграть в мини-игру")
    markup.add("Топ профессий", "Каталог навыков", "Рекомендации")
    return markup


# === Генерация персонализированных рекомендаций ===
def generate_recommendations(user_data):
    if not user_data or 'directions' not in user_data:
        return (
            "💡 <b>Общие рекомендации:</b>\n\n"
            "• <b>Junior</b>: освой основы — Python, Git, HTML/CSS, алгоритмы.\n"
            "• <b>Middle</b>: выбери направление (backend, frontend и т.д.) и углубляйся.\n"
            "• <b>Senior</b>: работай над архитектурой, менторством, сложными системами."
        )

    directions = user_data['directions']
    total_dirs = user_data['total_directions']
    percentages = {d: round(c / total_dirs[d] * 100, 1) for d, c in directions.items()}

    strong = [d for d, p in percentages.items() if p >= 70]
    weak = [d for d, p in percentages.items() if p < 50]

    msg = "💡 <b>Персонализированные рекомендации:</b>\n\n"

    if strong:
        msg += "✅ <b>Твои сильные стороны:</b>\n"
        for d in strong:
            name = d.replace('_', ' ').capitalize()
            msg += f"   • {name}\n"

    if weak:
        msg += "\n⚠️ <b>Что стоит подтянуть:</b>\n"
        for d in weak:
            name = d.replace('_', ' ').capitalize()
            skill_desc = skills_catalog.get(d, "изучи этот блок")
            msg += f"   • {name}: {skill_desc}\n"
    else:
        msg += "\n🚀 Ты отлично разбираешься во всех темах!"

    return msg


# === Отправка вопроса (универсальная функция) ===
def send_question(user_id, is_mini_game=False):
    data = user_states[user_id]
    level = data['level']
    idx = data['question_index']

    # Для мини-игры — случайные вопросы без повторов
    if is_mini_game:
        available = data['available_questions']
        if not available:
            finish_test_or_game(user_id, is_mini_game=True)
            return
        q_idx = random.choice(available)
        data['available_questions'].remove(q_idx)
        q = questions[level][q_idx]
        data['current_q_real_index'] = q_idx
    else:
        q = questions[level][idx]

    # Учёт направления
    data['total_directions'][q['direction']] = data['total_directions'].get(q['direction'], 0) + 1
    user_states[user_id] = data

    markup = types.InlineKeyboardMarkup()
    for i, opt in enumerate(q['options']):
        prefix = "mini" if is_mini_game else "test"
        cb = f"{prefix}|{level}|{idx if not is_mini_game else q_idx}|{i}"
        markup.add(types.InlineKeyboardButton(f"{i + 1}. {opt}", callback_data=cb))

    total = 5 if is_mini_game else len(questions[level])
    current = idx + 1 if not is_mini_game else (5 - len(data['available_questions']))

    bot.send_message(
        user_id,
        f"🎯 Вопрос {current} из {total}\n\n<b>{q['question']}</b>",
        parse_mode='HTML',
        reply_markup=markup
    )


# === Завершение теста или мини-игры ===
def finish_test_or_game(user_id, is_mini_game=False):
    data = user_states[user_id]
    level = data['level']
    total = 5 if is_mini_game else len(questions[level])
    score = data['score']
    directions = data['directions']
    total_dirs = data['total_directions']

    percentages = {}
    for d, c in directions.items():
        percentages[d] = round(c / total_dirs[d] * 100, 1)

    msg = f"🎉 <b>{'Мини-игра' if is_mini_game else 'Тест'} завершена!</b>\n\n"
    msg += f"🔹 Уровень: <b>{level.capitalize()}</b>\n"
    msg += f"🔹 Результат: <b>{score}/{total}</b>\n\n📊 <b>По направлениям:</b>\n"

    for d, p in percentages.items():
        name = d.replace('_', ' ').capitalize()
        emoji = "🔥" if p >= 80 else "💡" if p >= 60 else "🌱"
        msg += f"{emoji} {name}: {p}%\n"

    if percentages:
        top = max(percentages, key=percentages.get)
        top_name = top.replace('_', ' ').capitalize()
        msg += f"\n🚀 <b>Рекомендуем изучать:</b> {top_name}"

    bot.send_message(user_id, msg, parse_mode='HTML', reply_markup=main_menu())
    # Сохраняем данные для рекомендаций
    user_states[user_id] = {
        'state': 'menu',
        'last_test_data': data
    }


# === /start ===
@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.chat.id
    user_states[user_id] = {'state': 'menu'}
    bot.send_message(
        user_id,
        "👋 Привет! Я бот-профориентатор для Школы 21.\n\nВыбери действие:",
        reply_markup=main_menu()
    )


# === Обработка текстовых сообщений ===
@bot.message_handler(func=lambda m: True)
def handle_text(message):
    user_id = message.chat.id
    text = message.text.strip()
    state = user_states.get(user_id, {}).get('state', 'menu')

    if text == "Пройти тест":
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add("Junior", "Middle", "Senior")
        bot.send_message(user_id, "Выбери свой уровень:", reply_markup=markup)
        user_states[user_id] = {'state': 'waiting_for_level', 'is_mini_game': False}

    elif text == "Сыграть в мини-игру":
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add("Junior", "Middle", "Senior")
        bot.send_message(user_id, "Выбери уровень для мини-игры (5 случайных вопросов):", reply_markup=markup)
        user_states[user_id] = {'state': 'waiting_for_level', 'is_mini_game': True}

    elif state == 'waiting_for_level' and text in ['Junior', 'Middle', 'Senior']:
        level = text.lower()
        is_mini_game = user_states[user_id].get('is_mini_game', False)

        base_state = {
            'state': 'answering_questions',
            'level': level,
            'score': 0,
            'directions': {},
            'total_directions': {},
            'question_index': 0,
            'is_mini_game': is_mini_game
        }

        if is_mini_game:
            all_indices = list(range(len(questions[level])))
            selected = random.sample(all_indices, min(5, len(all_indices)))
            base_state['available_questions'] = selected
            base_state['question_index'] = 0
        else:
            base_state['question_index'] = 0

        user_states[user_id] = base_state
        send_question(user_id, is_mini_game=is_mini_game)

    elif text == "Топ профессий":
        text_prof = "🏆 <b>Топ IT-профессий:</b>\n"
        for prof in professions:
            text_prof += f"\n🔹 <b>{prof['name']}</b>\n   💰 Зарплата: {prof['salary']}\n   🛠️ Навыки: {prof['skills']}\n"
        bot.send_message(user_id, text_prof, parse_mode='HTML', reply_markup=main_menu())

    elif text == "Каталог навыков":
        text_skills = "📚 <b>Каталог навыков в IT:</b>\n"
        for direction, skills in skills_catalog.items():
            name = direction.replace('_', ' ').capitalize()
            text_skills += f"\n🔸 <b>{name}</b>: {skills}"
        bot.send_message(user_id, text_skills, parse_mode='HTML', reply_markup=main_menu())

    elif text == "Рекомендации":
        last_data = user_states.get(user_id, {}).get('last_test_data')
        rec_msg = generate_recommendations(last_data)
        bot.send_message(user_id, rec_msg, parse_mode='HTML', reply_markup=main_menu())

    else:
        bot.send_message(user_id, "Неизвестная команда. Используй кнопки!", reply_markup=main_menu())


# === Обработка callback-ов ===
@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    user_id = call.message.chat.id
    data = call.data

    if data.startswith(("test|", "mini|")):
        is_mini = data.startswith("mini|")
        prefix = "mini|" if is_mini else "test|"
        parts = data[len(prefix):].split("|")
        if len(parts) != 3:
            bot.answer_callback_query(call.id, "❌ Ошибка данных.")
            return

        level, q_idx_str, opt_str = parts
        q_idx = int(q_idx_str)
        selected = int(opt_str)

        user_data = user_states.get(user_id)
        if not user_data or user_data.get('state') != 'answering_questions':
            bot.answer_callback_query(call.id, "Сессия завершена.")
            return

        q = questions[level][q_idx]
        correct = q['correct']

        if selected == correct:
            user_data['score'] += 1
            user_data['directions'][q['direction']] = user_data['directions'].get(q['direction'], 0) + 1
            resp = "✅ <b>Правильно!</b> Отлично!"
        else:
            resp = f"❌ <b>Неверно.</b>\nПравильный ответ: <i>{q['options'][correct]}</i>"

        bot.edit_message_text(
            chat_id=user_id,
            message_id=call.message.message_id,
            text=f"🎯 Вопрос:\n\n{q['question']}\n\n{resp}",
            parse_mode='HTML'
        )

        # Переход к следующему
        if is_mini:
            if not user_data['available_questions']:  # больше нет вопросов
                finish_test_or_game(user_id, is_mini_game=True)
            else:
                bot.send_message(user_id, "➡️ Следующий вопрос...")
                send_question(user_id, is_mini_game=True)
        else:
            user_data['question_index'] += 1
            if user_data['question_index'] >= len(questions[level]):
                finish_test_or_game(user_id, is_mini_game=False)
            else:
                bot.send_message(user_id, "➡️ Следующий вопрос...")
                send_question(user_id, is_mini_game=False)

        bot.answer_callback_query(call.id)


# === Запуск ===
if __name__ == "__main__":
    print("✅ Бот запущен и готов к работе!")
    bot.polling(none_stop=True)