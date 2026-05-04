import aiosqlite
from config import DATABASE_PATH
import os


async def init_db():
    os.makedirs(os.path.dirname(DATABASE_PATH), exist_ok=True)
    async with aiosqlite.connect(DATABASE_PATH) as db:
        with open("db/migrations/001_init.sql", encoding="utf-8") as f:
            await db.executescript(f.read())
        # Seed faqat jadval bo'sh bo'lsagina ishlaydi
        cursor = await db.execute("SELECT COUNT(*) FROM products")
        count = (await cursor.fetchone())[0]
        if count == 0:
            with open("db/migrations/002_seed.sql", encoding="utf-8") as f:
                await db.executescript(f.read())
        # 003 migration — ustun mavjud bo'lsa xato bermaydi
        try:
            await db.execute("ALTER TABLE products ADD COLUMN currency TEXT DEFAULT 'UZS'")
        except Exception:
            pass
        await db.commit()


# ─── Users ───────────────────────────────────────────────

async def get_or_create_user(telegram_id: int, name: str, username: str = "") -> int:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute(
            "INSERT OR IGNORE INTO users (telegram_id, name, username) VALUES (?, ?, ?)",
            (telegram_id, name, username),
        )
        await db.commit()
        cursor = await db.execute("SELECT id FROM users WHERE telegram_id = ?", (telegram_id,))
        row = await cursor.fetchone()
        return row[0]


# ─── Products ────────────────────────────────────────────

async def get_categories() -> list[str]:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        cursor = await db.execute(
            "SELECT DISTINCT category FROM products WHERE is_active = 1 ORDER BY category"
        )
        rows = await cursor.fetchall()
        return [r[0] for r in rows]


async def get_series_by_category(category: str) -> list[str]:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        cursor = await db.execute(
            "SELECT DISTINCT series FROM products WHERE category = ? AND is_active = 1 ORDER BY series",
            (category,),
        )
        rows = await cursor.fetchall()
        return [r[0] for r in rows]


async def get_powers_by_series(series: str) -> list[dict]:
    """Seriya bo'yicha noyob quvvatlarni qaytaradi (9, 12, 18, 24 kabi)."""
    async with aiosqlite.connect(DATABASE_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute(
            """SELECT MIN(id) as id, btu, area_min, area_max, price, currency
               FROM products WHERE series = ? AND is_active = 1
               GROUP BY btu
               ORDER BY btu""",
            (series,),
        )
        rows = await cursor.fetchall()
        return [dict(r) for r in rows]


async def count_products_by_series(series: str) -> int:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        cursor = await db.execute(
            "SELECT COUNT(*) FROM products WHERE series = ? AND is_active = 1",
            (series,),
        )
        row = await cursor.fetchone()
        return row[0]


async def get_products_by_series(series: str, page: int, per_page: int) -> list[dict]:
    offset = page * per_page
    async with aiosqlite.connect(DATABASE_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute(
            "SELECT * FROM products WHERE series = ? AND is_active = 1 ORDER BY btu LIMIT ? OFFSET ?",
            (series, per_page, offset),
        )
        rows = await cursor.fetchall()
        return [dict(r) for r in rows]


async def get_product(product_id: int) -> dict | None:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute("SELECT * FROM products WHERE id = ?", (product_id,))
        row = await cursor.fetchone()
        return dict(row) if row else None


async def add_product(
    name: str, series: str, category: str, btu: int,
    area_min: int, area_max: int, price: int,
    features: str = "", warranty_years: int = 5, image_file_id: str = ""
) -> int:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        cursor = await db.execute(
            """INSERT INTO products
               (name, series, category, btu, area_min, area_max, price, features, warranty_years, image_file_id)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (name, series, category, btu, area_min, area_max, price, features, warranty_years, image_file_id),
        )
        await db.commit()
        return cursor.lastrowid


async def update_product_price(product_id: int, price: int):
    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute("UPDATE products SET price = ? WHERE id = ?", (price, product_id))
        await db.commit()


async def deactivate_product(product_id: int):
    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute("UPDATE products SET is_active = 0 WHERE id = ?", (product_id,))
        await db.commit()


# ─── Orders ──────────────────────────────────────────────

async def create_order(
    user_id: int, product_id: int, room_size: int,
    customer_name: str, phone: str, address: str
) -> int:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        cursor = await db.execute(
            """INSERT INTO orders (user_id, product_id, room_size, customer_name, phone, address)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (user_id, product_id, room_size, customer_name, phone, address),
        )
        await db.commit()
        return cursor.lastrowid


async def get_order(order_id: int) -> dict | None:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute(
            """SELECT o.*, p.name as product_name, p.price
               FROM orders o JOIN products p ON o.product_id = p.id
               WHERE o.id = ?""",
            (order_id,),
        )
        row = await cursor.fetchone()
        return dict(row) if row else None


async def update_order_status(order_id: int, status: str):
    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute("UPDATE orders SET status = ? WHERE id = ?", (status, order_id))
        await db.commit()


async def get_orders_by_status(status: str | None = None) -> list[dict]:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        db.row_factory = aiosqlite.Row
        if status:
            cursor = await db.execute(
                """SELECT o.*, p.name as product_name
                   FROM orders o JOIN products p ON o.product_id = p.id
                   WHERE o.status = ? ORDER BY o.created_at DESC LIMIT 50""",
                (status,),
            )
        else:
            cursor = await db.execute(
                """SELECT o.*, p.name as product_name
                   FROM orders o JOIN products p ON o.product_id = p.id
                   ORDER BY o.created_at DESC LIMIT 50"""
            )
        rows = await cursor.fetchall()
        return [dict(r) for r in rows]


async def get_order_stats() -> dict:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        cursor = await db.execute("SELECT status, COUNT(*) FROM orders GROUP BY status")
        rows = await cursor.fetchall()
        stats = {r[0]: r[1] for r in rows}
        cursor2 = await db.execute("SELECT COUNT(*) FROM service_requests")
        svc = await cursor2.fetchone()
        return {
            "total_orders": sum(stats.values()),
            "new_orders": stats.get("new", 0),
            "confirmed": stats.get("confirmed", 0),
            "delivered": stats.get("delivered", 0),
            "cancelled": stats.get("cancelled", 0),
            "total_services": svc[0],
        }


# ─── Service requests ────────────────────────────────────

async def create_service_request(
    user_id: int, problem: str, address: str, preferred_time: str
) -> int:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        cursor = await db.execute(
            "INSERT INTO service_requests (user_id, problem, address, preferred_time) VALUES (?, ?, ?, ?)",
            (user_id, problem, address, preferred_time),
        )
        await db.commit()
        return cursor.lastrowid


async def get_service_requests() -> list[dict]:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute(
            "SELECT * FROM service_requests ORDER BY created_at DESC LIMIT 50"
        )
        rows = await cursor.fetchall()
        return [dict(r) for r in rows]
