from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.filters.callback_data import CallbackData
from texts import uz
from utils.helpers import format_price


class CatalogCD(CallbackData, prefix="cat"):
    action: str
    category: str = ""
    series: str = ""
    product_id: int = 0
    page: int = 0
    qty: int = 1


class OrderCD(CallbackData, prefix="ord"):
    action: str
    product_id: int = 0
    order_id: int = 0
    qty: int = 1


class ServiceCD(CallbackData, prefix="svc"):
    action: str


class ConsultCD(CallbackData, prefix="cns"):
    action: str


class AdminCD(CallbackData, prefix="adm"):
    action: str
    order_id: int = 0
    status: str = ""
    category: str = ""


# ─── Asosiy menyu ─────────────────────────────────────────

def main_menu_kb() -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    b.button(text=uz.BTN_CATALOG, callback_data=CatalogCD(action="categories"))
    b.button(text=uz.BTN_SERVICE, callback_data=ServiceCD(action="menu"))
    b.button(text=uz.BTN_CONSULT, callback_data=ConsultCD(action="menu"))
    b.button(text=uz.BTN_APP, callback_data="app")
    b.adjust(1)
    return b.as_markup()


# ─── Katalog ──────────────────────────────────────────────

def categories_kb(categories: list[str]) -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    labels = {"Uy": uz.CATEGORY_HOME, "Ofis": uz.CATEGORY_OFFICE}
    for cat in categories:
        b.button(text=labels.get(cat, cat), callback_data=CatalogCD(action="series", category=cat))
    b.button(text=uz.BACK, callback_data="main_menu")
    b.adjust(1)
    return b.as_markup()


def series_kb(series_list: list[str], category: str) -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    for s in series_list:
        b.button(text=f"🌬 {s}", callback_data=CatalogCD(action="products", category=category, series=s, page=0))
    b.button(text=uz.BACK, callback_data=CatalogCD(action="categories"))
    b.adjust(1)
    return b.as_markup()


def power_kb(products: list[dict], category: str, series: str) -> InlineKeyboardMarkup:
    """9 / 12 / 18 / 24 tugmalari."""
    b = InlineKeyboardBuilder()
    for p in products:
        power = p["btu"] // 1000
        b.button(
            text=f"{power}  ({p['area_min']}–{p['area_max']} m²)",
            callback_data=CatalogCD(action="quantity", category=category, series=series, product_id=p["id"], qty=1),
        )
    b.button(text=uz.BACK, callback_data=CatalogCD(action="series", category=category))
    b.adjust(2)
    return b.as_markup()


def quantity_kb(product_id: int, qty: int, category: str, series: str) -> InlineKeyboardMarkup:
    """Miqdor tanlash: ➖ N ➕ + Buyurtma berish."""
    b = InlineKeyboardBuilder()
    minus_cd = CatalogCD(action="quantity", product_id=product_id, qty=max(1, qty - 1), category=category, series=series)
    plus_cd  = CatalogCD(action="quantity", product_id=product_id, qty=min(10, qty + 1), category=category, series=series)
    count_cd = CatalogCD(action="qty_noop", product_id=product_id, qty=qty, category=category, series=series)
    b.button(text="➖", callback_data=minus_cd)
    b.button(text=f"{qty} dona", callback_data=count_cd)
    b.button(text="➕", callback_data=plus_cd)
    b.button(text="🛒 Buyurtma berish", callback_data=OrderCD(action="start", product_id=product_id, qty=qty))
    b.button(text=uz.BACK, callback_data=CatalogCD(action="products", category=category, series=series))
    b.adjust(3, 1, 1)
    return b.as_markup()


def product_detail_kb(product_id: int, category: str, series: str) -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    b.button(text=uz.BTN_ORDER_PRODUCT, callback_data=OrderCD(action="start", product_id=product_id))
    b.button(
        text=uz.BACK,
        callback_data=CatalogCD(action="products", category=category, series=series, page=0),
    )
    b.button(text=uz.TO_MAIN, callback_data="main_menu")
    b.adjust(1)
    return b.as_markup()


# ─── Buyurtma ─────────────────────────────────────────────

def order_warning_kb(product_id: int) -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    b.button(text=uz.ORDER_CONTINUE, callback_data=OrderCD(action="continue", product_id=product_id))
    b.button(text=uz.CANCEL, callback_data=OrderCD(action="cancel"))
    b.adjust(1)
    return b.as_markup()


def order_confirm_kb() -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    b.button(text=uz.BTN_CONFIRM, callback_data=OrderCD(action="confirm"))
    b.button(text=uz.BTN_CANCEL_ORDER, callback_data=OrderCD(action="cancel"))
    b.adjust(2)
    return b.as_markup()


def cancel_kb() -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    b.button(text=uz.CANCEL, callback_data=OrderCD(action="cancel"))
    b.adjust(1)
    return b.as_markup()


def admin_order_action_kb(order_id: int) -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    b.button(
        text=uz.BTN_ORDER_CONFIRM_ADMIN,
        callback_data=AdminCD(action="order_status", order_id=order_id, status="confirmed"),
    )
    b.button(
        text=uz.BTN_ORDER_CANCEL_ADMIN,
        callback_data=AdminCD(action="order_status", order_id=order_id, status="cancelled"),
    )
    b.adjust(2)
    return b.as_markup()


# ─── Xizmat ───────────────────────────────────────────────

def service_menu_kb() -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    b.button(text=uz.BTN_SERVICE_CENTERS, callback_data=ServiceCD(action="centers"))
    b.button(text=uz.BTN_CALL_MASTER, callback_data=ServiceCD(action="master"))
    b.button(text=uz.BTN_WARRANTY, callback_data=ServiceCD(action="warranty"))
    b.button(text=uz.BACK, callback_data="main_menu")
    b.adjust(1)
    return b.as_markup()


def service_back_kb() -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    b.button(text=uz.BACK, callback_data=ServiceCD(action="menu"))
    b.adjust(1)
    return b.as_markup()


def service_confirm_kb() -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    b.button(text=uz.BTN_CONFIRM, callback_data=ServiceCD(action="confirm"))
    b.button(text=uz.CANCEL, callback_data=ServiceCD(action="cancel"))
    b.adjust(2)
    return b.as_markup()


# ─── Konsultatsiya ────────────────────────────────────────

def consult_menu_kb() -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    b.button(text=uz.BTN_FAQ, callback_data=ConsultCD(action="faq"))
    b.button(text=uz.BTN_ASK, callback_data=ConsultCD(action="ask"))
    b.button(text=uz.BACK, callback_data="main_menu")
    b.adjust(1)
    return b.as_markup()


def consult_back_kb() -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    b.button(text=uz.BACK, callback_data=ConsultCD(action="menu"))
    b.adjust(1)
    return b.as_markup()


# ─── GREE+ ilova ──────────────────────────────────────────

def app_kb() -> InlineKeyboardMarkup:
    from texts.uz import APP_STORE_URL, GOOGLE_PLAY_URL, BTN_APP_STORE, BTN_GOOGLE_PLAY
    b = InlineKeyboardBuilder()
    b.button(text=BTN_APP_STORE, url=APP_STORE_URL)
    b.button(text=BTN_GOOGLE_PLAY, url=GOOGLE_PLAY_URL)
    b.button(text=uz.BACK, callback_data="main_menu")
    b.adjust(2, 1)
    return b.as_markup()


# ─── Admin ────────────────────────────────────────────────

def admin_menu_kb() -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    b.button(text=uz.BTN_ADMIN_ORDERS, callback_data=AdminCD(action="orders"))
    b.button(text=uz.BTN_ADMIN_SERVICES, callback_data=AdminCD(action="services"))
    b.button(text=uz.BTN_ADMIN_ADD_PRODUCT, callback_data=AdminCD(action="add_product"))
    b.button(text=uz.BTN_ADMIN_STATS, callback_data=AdminCD(action="stats"))
    b.adjust(2, 2)
    return b.as_markup()


def admin_category_kb() -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    b.button(text=uz.CATEGORY_HOME, callback_data=AdminCD(action="set_category", category="Uy"))
    b.button(text=uz.CATEGORY_OFFICE, callback_data=AdminCD(action="set_category", category="Ofis"))
    b.adjust(2)
    return b.as_markup()


def admin_back_kb() -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    b.button(text=uz.BACK, callback_data=AdminCD(action="menu"))
    b.adjust(1)
    return b.as_markup()
