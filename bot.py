import telebot
from telebot import types
from datetime import datetime

bot = telebot.TeleBot("8832877624:AAESXUqX7QoVt83lQudYGJSCBnQHX73rgUQ")

# Ma'lumotlar
user_data = {}

xizmatlar = {
    "💈 Soch olish": "45 daqiqa | 30,000 so'm",
    "🪒 Soqol olish": "30 daqiqa | 20,000 so'm",
    "✂️ Soch + Soqol": "70 daqiqa | 45,000 so'm",
    "💆 Bosh massaji": "20 daqiqa | 15,000 so'm"
}

vaqtlar = ["09:00", "10:00", "11:00", "12:00", "13:00",
           "14:00", "15:00", "16:00", "17:00", "18:00"]

band_vaqtlar = ["11:00", "14:00"]

# START
@bot.message_handler(commands=['start'])
def start(message):
    user_data[message.chat.id] = {}
    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(
        types.InlineKeyboardButton("📅 Navbat olish", callback_data="navbat"),
        types.InlineKeyboardButton("ℹ️ Bizning haqimizda", callback_data="haqida"),
        types.InlineKeyboardButton("📞 Bog'lanish", callback_data="boglanish")
    )
    bot.send_message(
        message.chat.id,
        f"✨ *Xush kelibsiz!*\n\n"
        f"🏪 *Elite Sartaroshxona*\n"
        f"━━━━━━━━━━━━━━━\n"
        f"⏰ Ish vaqti: 09:00 - 19:00\n"
        f"📍 Manzil: Toshkent, Chilonzor\n"
        f"━━━━━━━━━━━━━━━\n\n"
        f"Quyidagi bo'limlardan birini tanlang 👇",
        parse_mode="Markdown",
        reply_markup=markup
    )

# INLINE TUGMALAR
@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    chat_id = call.message.chat.id

    if call.data == "navbat":
        markup = types.InlineKeyboardMarkup(row_width=1)
        for xizmat, malumot in xizmatlar.items():
            markup.add(types.InlineKeyboardButton(
                f"{xizmat} | {malumot}",
                callback_data=f"xizmat_{xizmat}"
            ))
        markup.add(types.InlineKeyboardButton("🔙 Orqaga", callback_data="bosh"))
        bot.edit_message_text(
            "💼 *Xizmat turini tanlang:*\n\n"
            "━━━━━━━━━━━━━━━",
            chat_id,
            call.message.message_id,
            parse_mode="Markdown",
            reply_markup=markup
        )

    elif call.data.startswith("xizmat_"):
        xizmat = call.data.replace("xizmat_", "")
        user_data[chat_id]["xizmat"] = xizmat
        markup = types.InlineKeyboardMarkup(row_width=3)
        tugmalar = []
        for vaqt in vaqtlar:
            if vaqt in band_vaqtlar:
                tugmalar.append(types.InlineKeyboardButton(
                    f"🔴 {vaqt}", callback_data="band"
                ))
            else:
                tugmalar.append(types.InlineKeyboardButton(
                    f"🟢 {vaqt}", callback_data=f"vaqt_{vaqt}"
                ))
        markup.add(*tugmalar)
        markup.add(types.InlineKeyboardButton("🔙 Orqaga", callback_data="navbat"))
        bot.edit_message_text(
            f"⏰ *Vaqt tanlang:*\n\n"
            f"🟢 Bo'sh | 🔴 Band\n"
            f"━━━━━━━━━━━━━━━",
            chat_id,
            call.message.message_id,
            parse_mode="Markdown",
            reply_markup=markup
        )

    elif call.data == "band":
        bot.answer_callback_query(call.id, "❌ Bu vaqt band! Boshqa vaqt tanlang.", show_alert=True)

    elif call.data.startswith("vaqt_"):
        vaqt = call.data.replace("vaqt_", "")
        user_data[chat_id]["vaqt"] = vaqt
        band_vaqtlar.append(vaqt)
        xizmat = user_data[chat_id].get("xizmat", "")
        narx = xizmatlar.get(xizmat, "")
        bugun = datetime.now().strftime("%d.%m.%Y")
        markup = types.InlineKeyboardMarkup(row_width=2)
        markup.add(
            types.InlineKeyboardButton("🏠 Bosh menu", callback_data="bosh"),
            types.InlineKeyboardButton("📅 Yana navbat", callback_data="navbat")
        )
        bot.edit_message_text(
            f"✅ *Navbat muvaffaqiyatli band qilindi!*\n\n"
            f"━━━━━━━━━━━━━━━\n"
            f"💼 Xizmat: *{xizmat}*\n"
            f"💰 Narx: *{narx}*\n"
            f"📅 Sana: *{bugun}*\n"
            f"⏰ Vaqt: *{vaqt}*\n"
            f"━━━━━━━━━━━━━━━\n\n"
            f"⚠️ Vaqtdan 30 daqiqa oldin keling!\n"
            f"📞 Bekor qilish: +998 90 123 45 67",
            chat_id,
            call.message.message_id,
            parse_mode="Markdown",
            reply_markup=markup
        )

    elif call.data == "haqida":
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("🔙 Orqaga", callback_data="bosh"))
        bot.edit_message_text(
            "ℹ️ *Elite Sartaroshxona haqida*\n\n"
            "━━━━━━━━━━━━━━━\n"
            "⭐️ Bizda 10 yillik tajriba\n"
            "👨‍💼 5 ta professional usta\n"
            "😊 1000+ mamnun mijoz\n"
            "🏆 Sifat kafolati\n"
            "━━━━━━━━━━━━━━━\n\n"
            "📍 Toshkent, Chilonzor tumani\n"
            "⏰ Har kuni: 09:00 - 19:00",
            chat_id,
            call.message.message_id,
            parse_mode="Markdown",
            reply_markup=markup
        )

    elif call.data == "boglanish":
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("🔙 Orqaga", callback_data="bosh"))
        bot.edit_message_text(
            "📞 *Bog'lanish*\n\n"
            "━━━━━━━━━━━━━━━\n"
            "📱 Tel: +998 90 123 45 67\n"
            "💬 Telegram: @sartarosh_uz\n"
            "📍 Manzil: Chilonzor, 5-uy\n"
            "⏰ 09:00 - 19:00\n"
            "━━━━━━━━━━━━━━━",
            chat_id,
            call.message.message_id,
            parse_mode="Markdown",
            reply_markup=markup
        )

    elif call.data == "bosh":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("📅 Navbat olish", callback_data="navbat"),
            types.InlineKeyboardButton("ℹ️ Bizning haqimizda", callback_data="haqida"),
            types.InlineKeyboardButton("📞 Bog'lanish", callback_data="boglanish")
        )
        bot.edit_message_text(
            "✨ *Xush kelibsiz!*\n\n"
            "🏪 *Elite Sartaroshxona*\n"
            "━━━━━━━━━━━━━━━\n"
            "⏰ Ish vaqti: 09:00 - 19:00\n"
            "📍 Manzil: Toshkent, Chilonzor\n"
            "━━━━━━━━━━━━━━━\n\n"
            "Quyidagi bo'limlardan birini tanlang 👇",
            chat_id,
            call.message.message_id,
            parse_mode="Markdown",
            reply_markup=markup
        )

bot.polling()