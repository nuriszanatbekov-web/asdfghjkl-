import telebot
from telebot import types

TOKEN = "7847648432:AAGA13Ba6Mw_V2SOruaaN5uFe_hqV6JwEKw"
CHANNEL_ID = "-1003216860813"

bot = telebot.TeleBot(TOKEN)
user_data = {}  # структура: { chat_id: { "lang": "ru"/"kg"/"en", "mode": ..., "type": ..., "brand": ..., "year": ..., "mileage": ..., "price": ..., "phone": ..., "photos": [...] } }

# --- Локализация ---
TEXTS = {
    "en": {
        "welcome": "👋 Hello! This is *AutoMarket Bot*\n\nChoose what you want to do 👇",
        "sell": "🚗 Sell",
        "buy": "🔍 Buy",
        "exchange": "🔁 Exchange",
        "discounts": "💸 Discounts",
        "discounts_empty": "🔥 No discounts today.",
        "choose_type": "Choose car type 👇",
        "choose_brand": "Choose car brand 👇",
        "choose_year": "Choose year of manufacture 👇",
        "enter_mileage": "Enter the mileage (e.g., 120000 km):",
        "enter_price": "Enter the price (e.g., $9500):",
        "enter_phone": "Enter contact phone number:",
        "send_photos": "📸 Send 1–5 car photos, then press 'Done'.",
        "photo_saved": "Photo saved ({}/5).",
        "photo_limit": "Maximum 5 photos allowed.",
        "check_post": "🚘 Check your ad before publishing:\n\nCar type: {}\nBrand: {}\nYear: {}\nMileage: {}\nPrice: {}\nPhone: {}\nProfile: {}",
        "publish": "✅ Publish",
        "cancel": "❌ Cancel",
        "edit": "✏️ Edit data",
        "post_published": "✅ Announcement published to the channel!",
        "post_cancelled": "❌ Publication cancelled.",
        "choose_lang": "🌐 Choose language:",
        "added_brand": "✅ Brand: {}",
        "added_year": "✅ Year: {}",
        "send_next_photo": "📤 Send next photo..."
    },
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
        "choose_lang": "🌐 Выберите язык:",
        "added_brand": "✅ Марка: {}",
        "added_year": "✅ Год выпуска: {}",
        "send_next_photo": "📤 Отправьте следующее фото..."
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
        "choose_lang": "🌐 Тилди тандаңыз:",
        "added_brand": "✅ Марка: {}",
        "added_year": "✅ Чыгарылган жыл: {}",
        "send_next_photo": "📤 Кийинки сүрөттү жибериңиз..."
    }
}

def T_for(chat_id):
    """Вернуть словарь текстов для данного chat_id."""
    lang = user_data.get(chat_id, {}).get("lang", "ru")
    return TEXTS.get(lang, TEXTS["ru"])


# --- /start: показать выбор языка ---
@bot.message_handler(commands=['start'])
def start(message):
    chat_id = message.chat.id
    markup = types.InlineKeyboardMarkup(row_width=3)
    markup.add(
        types.InlineKeyboardButton("🇬🇧 English", callback_data="lang_en"),
        types.InlineKeyboardButton("🇷🇺 Русский", callback_data="lang_ru"),
        types.InlineKeyboardButton("🇰🇬 Кыргызча", callback_data="lang_kg")
    )
    bot.send_message(chat_id, "🌐 Выберите язык / Choose language / Тилди тандаңыз:", reply_markup=markup)


# --- Обработчик выбора языка ---
@bot.callback_query_handler(func=lambda call: call.data.startswith("lang_"))
def set_language(call):
    chat_id = call.message.chat.id
    lang_code = call.data.split("_", 1)[1]
    # Инициализируем структуру юзера
    user_data[chat_id] = {"lang": lang_code, "photos": []}
    T = T_for(chat_id)
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton(T["sell"], callback_data="sell"),
        types.InlineKeyboardButton(T["buy"], callback_data="buy"),
        types.InlineKeyboardButton(T["exchange"], callback_data="exchange"),
        types.InlineKeyboardButton(T["discounts"], callback_data="discounts")
    )
    try:
        bot.edit_message_text(
            text=T["welcome"],
            chat_id=chat_id,
            message_id=call.message.message_id,
            parse_mode="Markdown",
            reply_markup=markup
        )
    except Exception:
        # если редактирование не получилось — просто отправим новое сообщение
        bot.send_message(chat_id, T["welcome"], parse_mode="Markdown", reply_markup=markup)


# --- Главное меню (sell/buy/exchange/discounts) ---
@bot.callback_query_handler(func=lambda call: call.data in ["sell", "buy", "exchange", "discounts"])
def main_menu(call):
    chat_id = call.message.chat.id
    if chat_id not in user_data:
        # если вдруг юзер не выбрал язык — по умолчанию ru
        user_data[chat_id] = {"lang": "ru", "photos": []}
    T = T_for(chat_id)
    if call.data == "discounts":
        bot.send_message(chat_id, T["discounts_empty"])
        return
    ask_car_type(chat_id, call.data)


# --- Тип авто ---
def ask_car_type(chat_id, mode):
    # mode: "sell" / "buy" / "exchange"
    if chat_id not in user_data:
        user_data[chat_id] = {"lang": "ru", "photos": []}
    user_data[chat_id]["mode"] = mode
    user_data[chat_id].setdefault("photos", [])
    T = T_for(chat_id)
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton("🚙 Легковой", callback_data=f"{mode}_light"),
        types.InlineKeyboardButton("🚛 Грузовой", callback_data=f"{mode}_truck")
    )
    bot.send_message(chat_id, T["choose_type"], reply_markup=markup)


@bot.callback_query_handler(func=lambda call: ("_light" in call.data) or ("_truck" in call.data))
def handle_car_type(call):
    chat_id = call.message.chat.id
    if chat_id not in user_data:
        user_data[chat_id] = {"lang": "ru", "photos": []}
    user_data[chat_id]["type"] = "Легковой" if "_light" in call.data else "Грузовой"
    ask_car_brand(chat_id, user_data[chat_id]["type"])


# --- Марка авто ---
def ask_car_brand(chat_id, car_type):
    T = T_for(chat_id)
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
    if chat_id not in user_data:
        user_data[chat_id] = {"lang": "ru", "photos": []}
    brand = call.data.split("_", 1)[1]
    user_data[chat_id]["brand"] = brand
    T = T_for(chat_id)
    bot.send_message(chat_id, T["added_brand"].format(brand))
    ask_car_year(chat_id)


# --- Год выпуска ---
def ask_car_year(chat_id):
    T = T_for(chat_id)
    markup = types.InlineKeyboardMarkup(row_width=3)
    # Диапазон годов: 2017..2026 (как в исходном)
    for year in range(2017, 2027):
        markup.add(types.InlineKeyboardButton(str(year), callback_data=f"year_{year}"))
    bot.send_message(chat_id, T["choose_year"], reply_markup=markup)


@bot.callback_query_handler(func=lambda call: call.data.startswith("year_"))
def handle_year(call):
    chat_id = call.message.chat.id
    if chat_id not in user_data:
        user_data[chat_id] = {"lang": "ru", "photos": []}
    year = call.data.split("_", 1)[1]
    user_data[chat_id]["year"] = year
    T = T_for(chat_id)
    bot.send_message(chat_id, T["added_year"].format(year))
    bot.send_message(chat_id, T["enter_mileage"])


# --- Пробег, цена, телефон, фото (текстовые ответы) ---
@bot.message_handler(content_types=['text'])
def handle_text(message):
    chat_id = message.chat.id
    if chat_id not in user_data:
        return
    data = user_data[chat_id]
    text = message.text.strip()

    # Если пользователь ввёл команду /start снова, предложим выбрать язык
    if text.startswith("/start"):
        start(message)
        return

    # По очереди: mileage -> price -> phone -> photos
    if "mileage" not in data:
        data["mileage"] = text
        bot.send_message(chat_id, T_for(chat_id)["enter_price"])
        return

    if "price" not in data:
        data["price"] = text
        bot.send_message(chat_id, T_for(chat_id)["enter_phone"])
        return

    if "phone" not in data:
        data["phone"] = text
        # Просим отправить фото (без inline-кнопок)
        bot.send_message(chat_id, T_for(chat_id)["send_photos"])
        return

    # Проверка готовности: "готово" (ru), "даяр"/"даяр" (kg), "done" (en)
    low = text.lower()
    if low in ["готово", "даяр", "даяp", "done"]:
        show_final_preview(chat_id)


# --- Обработка фото ---
@bot.message_handler(content_types=['photo'])
def handle_photos(message):
    chat_id = message.chat.id
    if chat_id not in user_data:
        return
    data = user_data[chat_id]
    data.setdefault("photos", [])
    if len(data["photos"]) < 5:
        # сохраняем file_id самого большого размера
        file_id = message.photo[-1].file_id
        data["photos"].append(file_id)
        T = T_for(chat_id)
        markup = types.InlineKeyboardMarkup(row_width=2)
        markup.add(
            types.InlineKeyboardButton("➕ " + ("Add photo" if T_for(chat_id) == TEXTS["en"] else "Добавить фото" if T_for(chat_id) == TEXTS["ru"] else "Сүрөт кошуу"), callback_data="add_more_photos"),
            types.InlineKeyboardButton(T["publish"] if False else "✅ Готово", callback_data="finish_photos")
        )
        # Используем унифицированное сообщение о сохранении
        bot.send_message(chat_id, T["photo_saved"].format(len(data["photos"])), reply_markup=markup)
    else:
        bot.send_message(chat_id, T_for(chat_id)["photo_limit"])


# --- Добавить ещё фото (кнопка) ---
@bot.callback_query_handler(func=lambda call: call.data == "add_more_photos")
def add_more_photos(call):
    chat_id = call.message.chat.id
    # Убираем inline-кнопки предыдущего сообщения (если возможно)
    try:
        bot.edit_message_reply_markup(chat_id=chat_id, message_id=call.message.message_id, reply_markup=None)
    except Exception:
        pass
    bot.send_message(chat_id, T_for(chat_id)["send_next_photo"])


# --- Готово (кнопка) ---
@bot.callback_query_handler(func=lambda call: call.data == "finish_photos")
def finish_photos(call):
    chat_id = call.message.chat.id
    try:
        bot.edit_message_reply_markup(chat_id=chat_id, message_id=call.message.message_id, reply_markup=None)
    except Exception:
        pass
    show_final_preview(chat_id)


# --- Финальный preview ---
def show_final_preview(chat_id):
    if chat_id not in user_data:
        return
    data = user_data[chat_id]
    T = T_for(chat_id)

    # Получаем username профиля
    profile = "Не указано"
    try:
        username = bot.get_chat(chat_id).username
        profile = f"@{username}" if username else profile
    except Exception:
        pass

    text = T["check_post"].format(
        data.get('type', "—"),
        data.get('brand', "—"),
        data.get('year', "—"),
        data.get('mileage', "—"),
        data.get('price', "—"),
        data.get('phone', "—"),
        profile
    )

    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton(T["publish"], callback_data="publish"),
        types.InlineKeyboardButton(T["cancel"], callback_data="cancel"),
        types.InlineKeyboardButton(T["edit"], callback_data="edit_data")
    )

    # Показываем превью: если есть фото — отправляем первое фото с подписью, иначе текст
    if data.get("photos"):
        try:
            bot.send_photo(chat_id, data["photos"][0], caption=text, reply_markup=markup)
        except Exception:
            bot.send_message(chat_id, text, reply_markup=markup)
    else:
        bot.send_message(chat_id, text, reply_markup=markup)


# --- Опубликовать / Отменить / Изменить ---
@bot.callback_query_handler(func=lambda call: call.data in ["publish", "cancel", "edit_data"])
def handle_publish(call):
    chat_id = call.message.chat.id
    if chat_id not in user_data:
        return
    data = user_data.get(chat_id, {})
    T = T_for(chat_id)

    if call.data == "cancel":
        try:
            bot.edit_message_reply_markup(chat_id=chat_id, message_id=call.message.message_id, reply_markup=None)
        except Exception:
            pass
        bot.send_message(chat_id, T["post_cancelled"])
        # очищение данных пользователя (по желанию)
        user_data.pop(chat_id, None)
        return

    if call.data == "edit_data":
        # Начать заново выбор типа, сохраняя mode
        ask_car_type(chat_id, data.get("mode", "sell"))
        return

    # Формируем текст для публикации в канал
    post_text = (
        f"🚘 Новое объявление!\n\n"
        f"Тип авто: {data.get('type', '—')}\n"
        f"Марка: {data.get('brand', '—')}\n"
        f"Год: {data.get('year', '—')}\n"
        f"Пробег: {data.get('mileage', '—')}\n"
        f"Цена: {data.get('price', '—')}\n"
        f"Телефон: {data.get('phone', '—')}"
    )

    try:
        if data.get("photos"):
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
        # После публикации можно очистить данные
        user_data.pop(chat_id, None)
    except Exception as e:
        bot.send_message(chat_id, f"⚠️ Error while publishing: {e}")


# --- RUN ---
if __name__ == "__main__":
    print("🚀 AutoMarket Bot запущен...")
    bot.polling(none_stop=True)


