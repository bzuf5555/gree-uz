# ===================== UMUMIY =====================
WELCOME = (
    "Assalomu alaykum! 👋\n\n"
    "Yozda +50 daraja issiq, qishda esa muzday sovuq — "
    "bu bizning iqlimimiz. Xonadoningizda doim qulay harorat bo'lishi uchun "
    "<b>Gree konditsionerlari</b> yetib keldi! 🌬\n\n"
    "🏆 <b>Nima uchun Gree?</b>\n"
    "✅ O'zbekiston issig'ida +53 darajagacha bemalol ishlaydi\n"
    "✅ Qishda uy isitish uchun ham ishlatsa bo'ladi\n"
    "✅ Elektr hisobingizni oyiga <b>30–50% kamaytiradi</b>\n"
    "✅ Kompressorga <b>10 yil kafolat</b> beriladi\n"
    "✅ Toshkent bo'ylab yetkazib berish — <b>bepul</b>\n\n"
    "Quyidan kerakli bo'limni tanlang 👇"
)
MAIN_MENU_PROMPT = "Quyidagi bo'limlardan birini tanlang:"
BACK = "⬅️ Orqaga"
CANCEL = "❌ Bekor qilish"
CANCEL_ACTION = "❌ Bekor qilindi. Asosiy menyu:"
TO_MAIN = "🏠 Asosiy menyu"

# ===================== MENYU TUGMALARI =====================
BTN_CATALOG = "🛒 Katalog"
BTN_ORDER = "💰 Narxlar va buyurtma"
BTN_SERVICE = "🔧 Texnik xizmat"
BTN_CONSULT = "❓ Konsultatsiya"
BTN_APP = "📱 GREE+ ilova"

# ===================== KATALOG =====================
CATALOG_CHOOSE_CATEGORY = "📂 Kategoriyani tanlang:"
CATALOG_CHOOSE_SERIES = "📋 Modelni tanlang:"
CATALOG_PRODUCTS_TITLE = "📦 <b>{series}</b> seriyasi — {page}/{total} sahifa"
CATALOG_NO_PRODUCTS = "Hozircha mahsulotlar mavjud emas."
CATALOG_NEXT = "▶️ Keyingi"
CATALOG_PREV = "◀️ Oldingi"

CATEGORY_HOME = "🏠 Uy konditsionerlari"
CATEGORY_OFFICE = "🏢 Ofis echimlari"

PRODUCT_CARD = (
    "🌬 <b>{name}</b>\n"
    "📐 Mos xona maydoni: <b>{area_min}–{area_max} m²</b>\n"
    "💰 Narx: <b>{price}</b>\n"
    "🛡 Kafolat: <b>{warranty} yil</b>\n\n"
    "ℹ️ {features}"
)
BTN_ORDER_PRODUCT = "🛒 Buyurtma berish"

# ===================== BUYURTMA =====================
ORDER_START = "✅ <b>{name}</b> buyurtma qilishni boshladingiz.\n\nXona maydonini kiriting (m²):"
ORDER_ROOM_SIZE_INVALID = "❗ Faqat raqam kiriting. Masalan: <b>25</b>"
ORDER_ROOM_SIZE_WARNING = (
    "⚠️ Bu model <b>{area_min}–{area_max} m²</b> uchun mo'ljallangan.\n"
    "Siz <b>{size} m²</b> kiritdingiz. Davom etasizmi?"
)
ORDER_CONTINUE = "✅ Ha, davom etaman"
ORDER_ENTER_NAME = "👤 Ismingizni kiriting:"
ORDER_ENTER_PHONE = "📱 Telefon raqamingizni ulashing yoki qo'lda kiriting:"
ORDER_PHONE_INVALID = "❗ Noto'g'ri format. Qaytadan kiriting yoki tugmani bosing:\n\nFormat: <code>+998901234567</code>"
ORDER_ENTER_ADDRESS = "📍 Lokatsiyangizni ulashing yoki manzilni yozing:"
BTN_SHARE_CONTACT = "📱 Kontaktimni ulashish"
BTN_SHARE_LOCATION = "📍 Lokatsiyamni ulashish"
BTN_CANCEL_REPLY = "❌ Bekor qilish"
ORDER_CONFIRM = (
    "📋 <b>Buyurtmangizni tasdiqlang:</b>\n\n"
    "🌬 Mahsulot: <b>{name}</b>\n"
    "🔢 Miqdor: <b>{quantity} dona</b>\n"
    "📐 Xona: <b>{room_size} m²</b>\n"
    "👤 Ism: <b>{customer_name}</b>\n"
    "📱 Telefon: <b>{phone}</b>\n"
    "📍 Manzil: <b>{address}</b>\n"
    "💰 Jami narx: <b>{price}</b>"
)
BTN_CONFIRM = "✅ Tasdiqlash"
BTN_CANCEL_ORDER = "❌ Bekor qilish"
ORDER_DONE = (
    "🎉 <b>Buyurtmangiz qabul qilindi!</b>\n\n"
    "📞 Operatorimiz tez orada siz bilan bog'lanadi.\n"
    "Buyurtma raqami: <b>#{order_id}</b>"
)
ORDER_CANCELLED = "❌ Buyurtma bekor qilindi."

# Admin uchun yangi buyurtma xabari
ORDER_NOTIFY_ADMIN = (
    "🆕 <b>Yangi buyurtma #{order_id}</b>\n\n"
    "🌬 Mahsulot: {name}\n"
    "🔢 Miqdor: {quantity} dona\n"
    "📐 Xona: {room_size} m²\n"
    "👤 Ism: {customer_name}\n"
    "📱 Telefon: {phone}\n"
    "📍 Manzil: {address}\n"
    "💰 Jami narx: {price}"
)
BTN_ORDER_CONFIRM_ADMIN = "✅ Qabul qilindi"
BTN_ORDER_CANCEL_ADMIN = "❌ Rad etildi"
ORDER_STATUS_CONFIRMED = "✅ Buyurtma #{order_id} qabul qilindi."
ORDER_STATUS_CANCELLED = "❌ Buyurtma #{order_id} rad etildi."

# Foydalanuvchiga buyurtma holati xabari
ORDER_CONFIRMED_NOTIFY = "✅ Buyurtmangiz #{order_id} qabul qilindi! Tez orada bog'lanamiz."
ORDER_REJECTED_NOTIFY = "❌ Buyurtmangiz #{order_id} rad etildi. Konsultatsiya uchun bog'laning."

# ===================== XIZMAT =====================
SERVICE_MENU = "🔧 <b>Texnik xizmat</b>\nQuyidagini tanlang:"
BTN_SERVICE_CENTERS = "🏪 Xizmat markazlari"
BTN_CALL_MASTER = "🛠 Usta chaqirish"
BTN_WARRANTY = "🛡 Kafolat ma'lumoti"

SERVICE_CENTERS = (
    "🏪 <b>Xizmat markazlarimiz:</b>\n\n"
    "📍 <b>Toshkent (Markaziy):</b>\n"
    "   Amir Temur ko'ch., 107B\n"
    "   📞 +998 71 200-00-01\n"
    "   ⏰ Du–Shan: 9:00–18:00\n\n"
    "📍 <b>Toshkent (Chilonzor):</b>\n"
    "   Bunyodkor ko'ch., 4\n"
    "   📞 +998 71 200-00-02\n"
    "   ⏰ Du–Shan: 9:00–18:00\n\n"
    "📍 <b>Samarqand:</b>\n"
    "   Registon ko'ch., 15\n"
    "   📞 +998 66 200-00-03\n"
    "   ⏰ Du–Shan: 9:00–17:00"
)

WARRANTY_INFO = (
    "🛡 <b>Kafolat shartlari:</b>\n\n"
    "🔹 Kompressor: <b>10 yil</b>\n"
    "🔹 Issiqlik almashinuvchisi: <b>5 yil</b>\n"
    "🔹 Elektron platalar: <b>3 yil</b>\n"
    "🔹 Boshqa qismlar: <b>2 yil</b>\n\n"
    "⚠️ Kafolat faqat rasmiy o'rnatish va texnik xizmat ko'rsatilganda amal qiladi.\n\n"
    "📞 Kafolat masalalari: <b>+998 71 200-00-01</b>"
)

MASTER_ENTER_PROBLEM = "🛠 Muammoni tasvirlab bering:"
MASTER_ENTER_ADDRESS = "📍 Manzilingizni kiriting:"
MASTER_ENTER_TIME = "⏰ Qulay vaqtni kiriting (masalan: Ertaga 14:00–16:00):"
MASTER_CONFIRM = (
    "📋 <b>Xizmat so'rovini tasdiqlang:</b>\n\n"
    "🔧 Muammo: <b>{problem}</b>\n"
    "📍 Manzil: <b>{address}</b>\n"
    "⏰ Qulay vaqt: <b>{preferred_time}</b>"
)
MASTER_DONE = (
    "✅ <b>Xizmat so'rovingiz qabul qilindi!</b>\n\n"
    "Usta tez orada siz bilan bog'lanadi.\n"
    "So'rov raqami: <b>#{request_id}</b>"
)

MASTER_NOTIFY_ADMIN = (
    "🛠 <b>Yangi xizmat so'rovi #{request_id}</b>\n\n"
    "👤 Foydalanuvchi: {user_name}\n"
    "📱 Telegram: @{username}\n"
    "🔧 Muammo: {problem}\n"
    "📍 Manzil: {address}\n"
    "⏰ Qulay vaqt: {preferred_time}"
)

# ===================== KONSULTATSIYA =====================
CONSULT_MENU = "❓ <b>Konsultatsiya</b>\nQuyidagini tanlang:"
BTN_FAQ = "📖 Ko'p so'raladigan savollar"
BTN_ASK = "✉️ Savol yuborish"

FAQ_TEXT = (
    "📖 <b>Ko'p beriladigan savollar:</b>\n\n"

    "❓ <b>Qaysi konditsioner menga mos keladi?</b>\n"
    "▶️ Xona o'lchamiga qarab tanlanadi:\n"
    "   — 15–25 m² (kichik xona) → <b>9-li model</b>\n"
    "   — 25–35 m² (o'rta xona) → <b>12-li model</b>\n"
    "   — 35–50 m² (katta xona) → <b>18-li model</b>\n"
    "   — 50–70 m² (zal yoki ofis) → <b>24-li model</b>\n\n"

    "❓ <b>O'rnatish xizmati bormi?</b>\n"
    "▶️ Ha, o'rnatish xizmati mavjud. O'rnatish alohida to'lanadi — "
    "narx o'rnatish murakkabligiga qarab belgilanadi. "
    "Batafsil ma'lumot uchun operatorga murojaat qiling.\n\n"

    "❓ <b>Yetkazib berish pullikmi?</b>\n"
    "▶️ Toshkent shahri bo'ylab yetkazib berish <b>bepul</b>. "
    "Viloyatlarga yetkazish bo'yicha operator bilan alohida kelishiladi.\n\n"

    "❓ <b>Inverter konditsioner va oddiysi qanday farq qiladi?</b>\n"
    "▶️ <b>Oddiy</b> konditsioner yoqiladi va o'chadi — har safar yoqilganda ko'p elektr sarflaydi.\n"
    "   <b>Inverter</b> esa doim bir tekis, sekin ishlaydi — elektrni <b>30–50% kamaytiradi</b> "
    "va xonani har doim bir xil haroratda ushlab turadi. Oyiga to'lanadigan elektr pulini sezilarli kamaytiradi.\n\n"

    "❓ <b>Kafolat qancha muddat?</b>\n"
    "▶️ Konditsionerning asosiy qismi (kompressor) uchun — <b>10 yil</b>.\n"
    "   Qolgan qismlar uchun — <b>2 yildan 5 yilgacha</b>.\n\n"

    "❓ <b>To'lovni qanday amalga oshirish mumkin?</b>\n"
    "▶️ <b>Naqd pul</b> yoki <b>bo'lib to'lash</b> (muddatli to'lov) bilan to'lash mumkin. "
    "Bo'lib to'lash shartlari haqida operatorimizga yozing."
)

CONSULT_ENTER_QUESTION = "✉️ Savolingizni yozing, operator tez orada javob beradi:"
CONSULT_QUESTION_SENT = "✅ Savolingiz yuborildi! Operator tez orada javob beradi."

CONSULT_NOTIFY_ADMIN = (
    "❓ <b>Yangi savol</b>\n\n"
    "👤 Foydalanuvchi: {user_name}\n"
    "📱 Telegram: @{username} (ID: {user_id})\n\n"
    "💬 Savol: {question}"
)
CONSULT_REPLY_HINT = "Javob berish uchun foydalanuvchiga to'g'ridan-to'g'ri yozing: @{username}"

# ===================== GREE+ ILOVA =====================
APP_TEXT = (
    "📱 <b>GREE+ ilovasi</b>\n\n"
    "Smartfoningizdan konditsioningizni boshqaring:\n\n"
    "✅ Harorat va rejimni o'zgartirish\n"
    "✅ Jadval va taymer sozlash\n"
    "✅ Energiya sarfini kuzatish\n"
    "✅ Wi-Fi orqali uzoqdan boshqarish\n\n"
    "📲 Yuklab olish:"
)
BTN_APP_STORE = "🍎 App Store"
BTN_GOOGLE_PLAY = "🤖 Google Play"
APP_STORE_URL = "https://apps.apple.com/app/gree/id1449924814"
GOOGLE_PLAY_URL = "https://play.google.com/store/apps/details?id=com.gree.ewpe"

# ===================== ADMIN =====================
ADMIN_ONLY = "⛔ Ruxsat yo'q."
ADMIN_MENU = "⚙️ <b>Admin panel</b>\nNimani qilmoqchisiz?"
BTN_ADMIN_ORDERS = "📋 Buyurtmalar"
BTN_ADMIN_SERVICES = "🔧 Xizmat so'rovlari"
BTN_ADMIN_ADD_PRODUCT = "➕ Mahsulot qo'shish"
BTN_ADMIN_STATS = "📊 Statistika"

ADMIN_ORDERS_EMPTY = "📋 Hozircha buyurtmalar yo'q."
ADMIN_ORDERS_TITLE = "📋 <b>Buyurtmalar ({status}):</b>\n\n"
ORDER_ROW = "#{id} | {name} | {phone} | {status}\n"

ADMIN_STATS = (
    "📊 <b>Statistika:</b>\n\n"
    "📦 Jami buyurtmalar: <b>{total_orders}</b>\n"
    "🆕 Yangi: <b>{new_orders}</b>\n"
    "✅ Tasdiqlangan: <b>{confirmed}</b>\n"
    "🚚 Yetkazilgan: <b>{delivered}</b>\n"
    "❌ Bekor: <b>{cancelled}</b>\n\n"
    "🛠 Xizmat so'rovlari: <b>{total_services}</b>"
)

ADMIN_ADD_CATEGORY = "Kategoriyani tanlang:"
ADMIN_ADD_SERIES = "Seriya nomini kiriting (masalan: Fairy):"
ADMIN_ADD_NAME = "Mahsulot nomini kiriting (masalan: Gree Fairy 12):"
ADMIN_ADD_BTU = "BTU qiymatini kiriting (masalan: 12000):"
ADMIN_ADD_AREA_MIN = "Minimal xona maydoni (m²) kiriting:"
ADMIN_ADD_AREA_MAX = "Maksimal xona maydoni (m²) kiriting:"
ADMIN_ADD_PRICE = "Narxni kiriting (so'm, faqat raqam, masalan: 5800000):"
ADMIN_ADD_FEATURES = "Xususiyatlarni kiriting (yoki /skip yozing):"
ADMIN_ADD_WARRANTY = "Kafolat yillarini kiriting (masalan: 5):"
ADMIN_ADD_PHOTO = "Mahsulot rasmini yuboring (yoki /skip yozing):"
ADMIN_PRODUCT_ADDED = "✅ Mahsulot muvaffaqiyatli qo'shildi! ID: #{product_id}"
ADMIN_INPUT_INVALID = "❗ Noto'g'ri qiymat. Qaytadan kiriting:"
