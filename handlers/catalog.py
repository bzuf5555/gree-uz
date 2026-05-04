from aiogram import Router, F
from aiogram.types import CallbackQuery
from db.database import get_categories, get_series_by_category, get_powers_by_series, get_product
from keyboards.inline import CatalogCD, categories_kb, series_kb, power_kb, quantity_kb, product_detail_kb
from utils.helpers import format_price
from texts import uz

router = Router()


@router.callback_query(CatalogCD.filter())
async def catalog_handler(callback: CallbackQuery, callback_data: CatalogCD):
    action = callback_data.action

    if action == "categories":
        categories = await get_categories()
        await callback.message.edit_text(
            uz.CATALOG_CHOOSE_CATEGORY,
            reply_markup=categories_kb(categories),
            parse_mode="HTML",
        )

    elif action == "series":
        series_list = await get_series_by_category(callback_data.category)
        await callback.message.edit_text(
            uz.CATALOG_CHOOSE_SERIES,
            reply_markup=series_kb(series_list, callback_data.category),
            parse_mode="HTML",
        )

    elif action == "products":
        # Quvvat tugmalarini ko'rsatish (9 / 12 / 18 / 24)
        products = await get_powers_by_series(callback_data.series)
        if not products:
            await callback.answer(uz.CATALOG_NO_PRODUCTS, show_alert=True)
            return
        await callback.message.edit_text(
            f"<b>{callback_data.series}</b> seriyasi — o'lchamni tanlang:",
            reply_markup=power_kb(products, callback_data.category, callback_data.series),
            parse_mode="HTML",
        )

    elif action == "quantity":
        product = await get_product(callback_data.product_id)
        if not product:
            await callback.answer("Mahsulot topilmadi.", show_alert=True)
            return
        qty = callback_data.qty or 1
        total_price = format_price(product["price"] * qty, product.get("currency", "UZS"))
        text = (
            f"{uz.PRODUCT_CARD.format(
                name=product['name'],
                area_min=product['area_min'],
                area_max=product['area_max'],
                price=format_price(product['price'], product.get('currency', 'UZS')),
                warranty=product['warranty_years'],
                features=product['features'] or '—',
            )}\n\n"
            f"<b>Miqdorni tanlang:</b>\n"
            f"Jami: <b>{total_price}</b>"
        )
        await callback.message.edit_text(
            text,
            reply_markup=quantity_kb(product["id"], qty, callback_data.category, callback_data.series),
            parse_mode="HTML",
        )

    elif action == "qty_noop":
        await callback.answer(f"{callback_data.qty} dona tanlangan", show_alert=False)

    elif action == "product":
        # Eski to'g'ridan-to'g'ri mahsulot ko'rish (admin panel uchun qoldirildi)
        product = await get_product(callback_data.product_id)
        if not product:
            await callback.answer("Mahsulot topilmadi.", show_alert=True)
            return
        text = uz.PRODUCT_CARD.format(
            name=product["name"],
            area_min=product["area_min"],
            area_max=product["area_max"],
            price=format_price(product["price"], product.get("currency", "UZS")),
            warranty=product["warranty_years"],
            features=product["features"] or "—",
        )
        kb = product_detail_kb(product["id"], product["category"], product["series"])
        if product.get("image_file_id"):
            await callback.message.delete()
            await callback.message.answer_photo(
                photo=product["image_file_id"],
                caption=text,
                reply_markup=kb,
                parse_mode="HTML",
            )
        else:
            await callback.message.edit_text(text, reply_markup=kb, parse_mode="HTML")

    await callback.answer()
