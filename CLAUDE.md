# CLAUDE.md — Gree.uz Telegram Bot loyihasi

Bu fayl Claude uchun ushbu loyiha bo'yicha qoidalar va kontekst.

---

## Loyiha haqida

**Maqsad:** `gree.uz` saytining funksionalligini to'liq Telegram bot orqali amalga oshirish.

**Mijoz:** My Gree Group — O'zbekistondagi Gree konditsionerlarining rasmiy distribyutori.

**Mahsulot:** Gree konditsionerlari (Fairy, Iceberg, Pular seriyalari), uy va ofis modellari, -30°C dan +53°C gacha ishlash diapazoni.

---

## Texnik stack

- **Til:** Python
- **Bot framework:** aiogram 3.x
- **Baza:** SQLite (development), PostgreSQL (production)
- **Deploy:** VPS yoki Railway
- **Konfiguratsiya:** `.env` fayl orqali (`BOT_TOKEN`, `ADMIN_GROUP_ID`, `DATABASE_URL`)

---

## Loyiha qoidalari

### Kod yozish

- Barcha handler'lar alohida fayllarda bo'lsin: `handlers/catalog.py`, `handlers/order.py`, `handlers/admin.py`
- FSM state'lari `states/` papkasida saqlash
- Ma'lumotlar bazasi so'rovlari `db/` papkasida, handler ichiga SQL yozma
- `config.py` da barcha konstantalar (narxlar, matnlar emas — faqat raqamli konstantalar)

### Matnlar (i18n)

- Barcha foydalanuvchiga ko'rinadigan matnlar `texts/uz.py` faylida saqlash
- Handler ichiga o'zbek matni to'g'ridan-to'g'ri yozma — `texts` modulidan import qil
- Hozircha faqat o'zbek tili (`uz`), kelajakda rus tili qo'shilishi mumkin

### Buyurtma jarayoni (FSM)

- Har bir bosqichda foydalanuvchiga "Bekor qilish" tugmasi bo'lsin
- Noto'g'ri kiritishda aniq xato xabari ko'rsat, botni qayta ishga tushirishni talab qilma
- Telefon raqam faqat O'zbekiston formati: `+998XXXXXXXXX` yoki `998XXXXXXXXX`

### Admin panel

- Admin ID'lar `.env` da `ADMIN_IDS=123456,789012` formatida saqlash
- Admin bo'lmagan odam `/admin` yozsa — jim yut, xato bermа
- Buyurtma kelganda admin guruhiga inline tugmali xabar: "Qabul qilindi / Rad etildi"

### Ma'lumotlar bazasi

- Har bir buyurtmada `status` maydoni: `new` → `confirmed` → `delivered` / `cancelled`
- `products` jadvalida `is_active` ustuni — o'chirmа, faqat `false` qil
- Migration fayllarini `db/migrations/` da saqlash, raqam bilan: `001_init.sql`, `002_add_series.sql`

### Xavfsizlik

- Hech qachon `BOT_TOKEN` ni koda yozma, faqat `.env` dan o'qi
- Foydalanuvchi kiritgan matnni bazaga yozishdan oldin tozala (SQL injection oldini olish)
- Rasm URL'larini bot ichida saqlash, tashqi linkka ishonma — rasmlarni Telegram'ga upload qil

---

## Fayl strukturasi

```
gree-uz/
├── CLAUDE.md
├── tasks.md
├── done.md
├── .env
├── .env.example
├── bot.py                  # Kirish nuqtasi
├── config.py               # Sozlamalar
├── texts/
│   └── uz.py               # O'zbek tilidagi barcha matnlar
├── db/
│   ├── database.py         # Baza bilan ishlash
│   ├── models.py           # Jadval sxemalari
│   └── migrations/
│       └── 001_init.sql
├── handlers/
│   ├── start.py
│   ├── catalog.py
│   ├── order.py
│   ├── service.py
│   ├── consultation.py
│   └── admin.py
├── states/
│   └── order_states.py
├── keyboards/
│   ├── inline.py
│   └── reply.py
└── utils/
    └── helpers.py
```

---

## Task boshqaruvi

- Bajariladigan ishlar: `tasks.md`
- Bajarilgan ishlar: `done.md`
- Task bajarilgach: `tasks.md` dan `[ ]` → `done.md` ga ko'chir, sana qo'sh

---

## Muhim eslatmalar

- `gree.uz` allaqachon Telegram orqali buyurtma qabul qiladi — bot shu jarayonni avtomatlashtiradi
- Konditsioner tanlashda xona maydoniga qarab tavsiya funksiyasi qo'shish mumkin (kelajak feature)
- GREE+ ilovasi (`iOS` va `Android`) mavjud — botda havola berish yetarli, integratsiya shart emas
- Kafolat: kompressorda 10 yil, qolgan qismlarda standart muddatlar
