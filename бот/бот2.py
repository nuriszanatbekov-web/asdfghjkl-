import telebot
from telebot import types

TOKEN = "7847648432:AAGA13Ba6Mw_V2SOruaaN5uFe_hqV6JwEKw"
CHANNEL_ID = "-1003216860813"

bot = telebot.TeleBot(TOKEN)
user_data = {}

# --- Локализация ---
lang = "ru"  # "ru" же "kg"

TEXTS = {
    "ru": {
        "welcome": "👋 Привет! Это *AutoMarket бот*\n\nВыберите, что хотите сделать 👇",
        "sell": "🚗 Продаю",
        "buy": "🔍 Ищу",
        "exchange": "🔁 Обмен",
        "discounts": "💸 Скидки",
        "discounts_empty": "🔥 Сегодняшние скидки пока отсутствуют.",
        "choose_type": "Выберите тип автомобиля 👇",
        "choose_brand": "Выберите марку автомобиля 👇",
        "choose_year": "Выберите год выпуска 👇",
        "enter_mileage": "Введите пробег автомобиля (например: 120000 км):",
        "enter_price": "Введите цену (например: 9500$):",
        "enter_phone": "Введите контактный номер телефона:",
        "send_photos": "📸 Отправьте 1–5 фото автомобиля, затем нажмите 'Готово'.",
        "photo_saved": "Фото сохранено ({}/5).",
        "photo_limit": "Максимум 5 фото уже сохранено.",
        "check_post": "🚘 Проверьте объявление перед публикацией:\n\nТип авто: {}\nМарка: {}\nГод: {}\nПробег: {}\nЦена: {}\nТелефон: {}\nПрофиль: {}",
        "publish": "✅ Опубликовать",
        "cancel": "❌ Отменить",
        "edit": "✏️ Изменить данные",
        "post_published": "✅ Объявление опубликовано в канал!",
        "post_cancelled": "❌ Публикация отменена.",
    },
    "kg": {
        "welcome": "👋 Салам! Бул *AutoMarket бот*\n\nЭмне кылууну каалайсыз👇",
        "sell": "🚗 Сатам",
        "buy": "🔍 Издейм",
        "exchange": "🔁 Алмашуу",
        "discounts": "💸 Жеңилдиктер",
        "discounts_empty": "🔥 Бүгүн жеңилдиктер жок.",
        "choose_type": "Унаа түрүн тандаңыз 👇",
        "choose_brand": "Унаа маркасын тандаңыз 👇",
        "choose_year": "Чыгарылган жылын тандаңыз 👇",
        "enter_mileage": "Унаанын жүрүшүн жазыңыз (мисал: 120000 км):",
        "enter_price": "Баасын жазыңыз (мисал: 9500$):",
        "enter_phone": "Телефон номерин жазыңыз:",
        "send_photos": "📸 1–5 сүрөт жибериңиз, андан кийин 'Даяр' баскычын басыңыз.",
        "photo_saved": "Сүрөт сакталды ({}/5).",
        "photo_limit": "Эң көп 5 сүрөт сакталат.",
        "check_post": "🚘 Жарнамаңызды текшериңиз:\n\nУнаа түрү: {}\nМарка: {}\nЖылы: {}\nЖүрүшү: {}\nБаасы: {}\nТелефон: {}\nПрофиль: {}",
        "publish": "✅ Жарыялоо",
        "cancel": "❌ Жокко чыгаруу",
        "edit": "✏️ Маалыматты өзгөртүү",
        "post_published": "✅ Жарнама каналга жарыяланды!",
        "post_cancelled": "❌ Жарнама жокко чыгарылды.",
    }
}

T = TEXTS[lang]  # учурда колдонулуп жаткан тил

# --- /start ---
@bot.message_handler(commands=['start'])
def start(message):
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton(T["sell"], callback_data="sell"),
        types.InlineKeyboardButton(T["buy"], callback_data="buy"),
        types.InlineKeyboardButton(T["exchange"], callback_data="exchange"),
        types.InlineKeyboardButton(T["discounts"], callback_data="discounts")
    )
    bot.send_message(
        message.chat.id,
        T["welcome"],
        parse_mode="Markdown",
        reply_markup=markup
    )

# --- Inline меню ---
@bot.callback_query_handler(func=lambda call: call.data in ["sell", "buy", "exchange", "discounts"])
def main_menu(call):
    chat_id = call.message.chat.id
    if call.data == "discounts":
        bot.send_message(chat_id, T["discounts_empty"])
        return
    ask_car_type(chat_id, call.data)

# --- Тип авто ---
def ask_car_type(chat_id, mode):
    user_data[chat_id] = {"mode": mode, "photos": []}
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton("🚙 Легковой", callback_data=f"{mode}_light"),
        types.InlineKeyboardButton("🚛 Грузовой", callback_data=f"{mode}_truck")
    )
    bot.send_message(chat_id, T["choose_type"], reply_markup=markup)

@bot.callback_query_handler(func=lambda call: "_light" in call.data or "_truck" in call.data)
def handle_car_type(call):
    chat_id = call.message.chat.id
    user_data[chat_id]["type"] = "Легковой" if "light" in call.data else "Грузовой"
    ask_car_brand(chat_id, user_data[chat_id]["type"])

# --- Марка авто ---
def ask_car_brand(chat_id, car_type):
    markup = types.InlineKeyboardMarkup(row_width=2)
    if car_type == "Легковой":
        markup.add(
            types.InlineKeyboardButton("Mercedes-Benz", callback_data="brand_Mercedes-Benz"),
            types.InlineKeyboardButton("BMW", callback_data="brand_BMW"),
            types.InlineKeyboardButton("Toyota", callback_data="brand_Toyota"),
            types.InlineKeyboardButton("Honda", callback_data="brand_Honda")
        )
    else:
        markup.add(
            types.InlineKeyboardButton("Volvo Trucks", callback_data="brand_Volvo"),
            types.InlineKeyboardButton("Scania", callback_data="brand_Scania"),
            types.InlineKeyboardButton("MAN", callback_data="brand_MAN"),
            types.InlineKeyboardButton("KAMAZ", callback_data="brand_KAMAZ")
        )
    bot.send_message(chat_id, T["choose_brand"], reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith("brand_"))
def handle_brand(call):
    chat_id = call.message.chat.id
    user_data[chat_id]["brand"] = call.data.split("_")[1]
    bot.send_message(chat_id, f"✅ Марка: {user_data[chat_id]['brand']}")
    ask_car_year(chat_id)

# --- Год выпуска ---
def ask_car_year(chat_id):
    markup = types.InlineKeyboardMarkup(row_width=3)
    for year in range(2017, 2027):
        markup.add(types.InlineKeyboardButton(str(year), callback_data=f"year_{year}"))
    bot.send_message(chat_id, T["choose_year"], reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith("year_"))
def handle_year(call):
    chat_id = call.message.chat.id
    user_data[chat_id]["year"] = call.data.split("_")[1]
    bot.send_message(chat_id, f"✅ Год выпуска: {user_data[chat_id]['year']}")
    bot.send_message(chat_id, T["enter_mileage"])

# --- Пробег, цена, телефон, фото ---
@bot.message_handler(content_types=['text'])
def handle_text(message):
    chat_id = message.chat.id
    if chat_id not in user_data:
        return
    data = user_data[chat_id]
    text = message.text

    if "mileage" not in data:
        data["mileage"] = text
        bot.send_message(chat_id, T["enter_price"])
        return
    if "price" not in data:
        data["price"] = text
        bot.send_message(chat_id, T["enter_phone"])
        return
    if "phone" not in data:
        data["phone"] = text
        show_photo_instruction(chat_id)
        return

    if text.lower() in ["готово", "даяp"]:  # орусча же кыргызча
        show_final_preview(chat_id)

# --- Фото жиберүү ---
def show_photo_instruction(chat_id):
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton("⬅️ Назад", callback_data="back_to_price"),
        types.InlineKeyboardButton("✅ Готово", callback_data="finish_photos")
    )
    bot.send_message(chat_id, T["send_photos"], reply_markup=markup)

@bot.message_handler(content_types=['photo'])
def handle_photos(message):
    chat_id = message.chat.id
    if chat_id not in user_data:
        return
    data = user_data[chat_id]
    if len(data["photos"]) < 5:
        data["photos"].append(message.photo[-1].file_id)
        bot.send_message(chat_id, T["photo_saved"].format(len(data["photos"])))
    else:
        bot.send_message(chat_id, T["photo_limit"])

# --- Готово басылганда ---
@bot.callback_query_handler(func=lambda call: call.data == "finish_photos")
def finish_photos(call):
    chat_id = call.message.chat.id
    bot.edit_message_reply_markup(chat_id, call.message.message_id, reply_markup=None)
    show_final_preview(chat_id)

# --- Финальный preview (түзөтүү кошулган) ---
def show_final_preview(chat_id):
    data = user_data[chat_id]
    username = bot.get_chat(chat_id).username
    profile = f"@{username}" if username else "Не указано"

    text = T["check_post"].format(
        data.get('type'), data.get('brand'), data.get('year'),
        data.get('mileage'), data.get('price'), data.get('phone'), profile
    )

    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton(T["publish"], callback_data="publish"),
        types.InlineKeyboardButton(T["cancel"], callback_data="cancel"),
        types.InlineKeyboardButton(T["edit"], callback_data="edit_data")
    )

    if data["photos"]:
        bot.send_photo(chat_id, data["photos"][0], caption=text, reply_markup=markup)
    else:
        bot.send_message(chat_id, text, reply_markup=markup)

# --- Опубликовать / Отменить / Изменить ---
@bot.callback_query_handler(func=lambda call: call.data in ["publish", "cancel", "edit_data"])
def handle_publish(call):
    chat_id = call.message.chat.id
    data = user_data.get(chat_id, {})

    if call.data == "cancel":
        bot.edit_message_reply_markup(chat_id, call.message.message_id, reply_markup=None)
        bot.send_message(chat_id, T["post_cancelled"])
        return
    if call.data == "edit_data":
        ask_car_type(chat_id, data.get("mode"))
        return

    post_text = (
        f"🚘 Новое объявление!\n\n"
        f"Тип авто: {data.get('type')}\n"
        f"Марка: {data.get('brand')}\n"
        f"Год: {data.get('year')}\n"
        f"Пробег: {data.get('mileage')}\n"
        f"Цена: {data.get('price')}\n"
        f"Телефон: {data.get('phone')}"
    )

    try:
        if data["photos"]:
            media_group = []
            for i, photo_id in enumerate(data["photos"]):
                if i == 0:
                    media_group.append(types.InputMediaPhoto(photo_id, caption=post_text))
                else:
                    media_group.append(types.InputMediaPhoto(photo_id))
            bot.send_media_group(CHANNEL_ID, media_group)
        else:
            bot.send_message(CHANNEL_ID, post_text)

        bot.send_message(chat_id, T["post_published"])
    except Exception as e:
        bot.send_message(chat_id, f"⚠️ Ошибка при публикации: {e}")

# --- RUN ---
print("🚀 AutoMarket Bot запущен...")
bot.polling(none_stop=True)
