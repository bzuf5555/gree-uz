from aiogram import Router, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message
from db.database import get_orders_by_status, get_service_requests, get_order_stats, add_product
from keyboards.inline import AdminCD, admin_menu_kb, admin_category_kb, admin_back_kb
from states.order_states import AdminAddProductStates
from utils.helpers import format_price
from texts import uz
from config import ADMIN_IDS

router = Router()


def is_admin(user_id: int) -> bool:
    return user_id in ADMIN_IDS


@router.message(Command("admin"))
async def cmd_admin(message: Message):
    if not is_admin(message.from_user.id):
        return
    await message.answer(uz.ADMIN_MENU, reply_markup=admin_menu_kb(), parse_mode="HTML")


@router.callback_query(AdminCD.filter(F.action == "menu"))
async def admin_menu(callback: CallbackQuery):
    if not is_admin(callback.from_user.id):
        await callback.answer(uz.ADMIN_ONLY, show_alert=True)
        return
    await callback.message.edit_text(uz.ADMIN_MENU, reply_markup=admin_menu_kb(), parse_mode="HTML")
    await callback.answer()


@router.callback_query(AdminCD.filter(F.action == "orders"))
async def admin_orders(callback: CallbackQuery):
    if not is_admin(callback.from_user.id):
        await callback.answer(uz.ADMIN_ONLY, show_alert=True)
        return
    orders = await get_orders_by_status()
    if not orders:
        await callback.message.edit_text(
            uz.ADMIN_ORDERS_EMPTY, reply_markup=admin_back_kb(), parse_mode="HTML"
        )
    else:
        text = uz.ADMIN_ORDERS_TITLE.format(status="barchasi")
        for o in orders[:20]:
            status_icon = {"new": "🆕", "confirmed": "✅", "delivered": "🚚", "cancelled": "❌"}.get(o["status"], "•")
            text += f"{status_icon} #{o['id']} | {o['product_name']} | {o['phone']} | {o['address'][:20]}\n"
        await callback.message.edit_text(text, reply_markup=admin_back_kb(), parse_mode="HTML")
    await callback.answer()


@router.callback_query(AdminCD.filter(F.action == "services"))
async def admin_services(callback: CallbackQuery):
    if not is_admin(callback.from_user.id):
        await callback.answer(uz.ADMIN_ONLY, show_alert=True)
        return
    requests = await get_service_requests()
    if not requests:
        await callback.message.edit_text(
            "🔧 Hozircha xizmat so'rovlari yo'q.", reply_markup=admin_back_kb(), parse_mode="HTML"
        )
    else:
        text = "🔧 <b>Xizmat so'rovlari:</b>\n\n"
        for r in requests[:20]:
            text += f"#{r['id']} | {r['problem'][:30]} | {r['address'][:20]} | {r['preferred_time']}\n"
        await callback.message.edit_text(text, reply_markup=admin_back_kb(), parse_mode="HTML")
    await callback.answer()


@router.callback_query(AdminCD.filter(F.action == "stats"))
async def admin_stats(callback: CallbackQuery):
    if not is_admin(callback.from_user.id):
        await callback.answer(uz.ADMIN_ONLY, show_alert=True)
        return
    stats = await get_order_stats()
    text = uz.ADMIN_STATS.format(**stats)
    await callback.message.edit_text(text, reply_markup=admin_back_kb(), parse_mode="HTML")
    await callback.answer()


# ─── Mahsulot qo'shish (FSM) ──────────────────────────────

@router.callback_query(AdminCD.filter(F.action == "add_product"))
async def admin_add_product_start(callback: CallbackQuery, state: FSMContext):
    if not is_admin(callback.from_user.id):
        await callback.answer(uz.ADMIN_ONLY, show_alert=True)
        return
    await state.set_state(AdminAddProductStates.choosing_category)
    await callback.message.edit_text(
        uz.ADMIN_ADD_CATEGORY, reply_markup=admin_category_kb(), parse_mode="HTML"
    )
    await callback.answer()


@router.callback_query(AdminCD.filter(F.action == "set_category"))
async def admin_set_category(callback: CallbackQuery, callback_data: AdminCD, state: FSMContext):
    await state.update_data(category=callback_data.category)
    await state.set_state(AdminAddProductStates.entering_series)
    await callback.message.edit_text(uz.ADMIN_ADD_SERIES, parse_mode="HTML")
    await callback.answer()


@router.message(AdminAddProductStates.entering_series)
async def admin_enter_series(message: Message, state: FSMContext):
    await state.update_data(series=message.text.strip())
    await state.set_state(AdminAddProductStates.entering_name)
    await message.answer(uz.ADMIN_ADD_NAME, parse_mode="HTML")


@router.message(AdminAddProductStates.entering_name)
async def admin_enter_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text.strip())
    await state.set_state(AdminAddProductStates.entering_btu)
    await message.answer(uz.ADMIN_ADD_BTU, parse_mode="HTML")


@router.message(AdminAddProductStates.entering_btu)
async def admin_enter_btu(message: Message, state: FSMContext):
    if not message.text or not message.text.strip().isdigit():
        await message.answer(uz.ADMIN_INPUT_INVALID, parse_mode="HTML")
        return
    await state.update_data(btu=int(message.text.strip()))
    await state.set_state(AdminAddProductStates.entering_area_min)
    await message.answer(uz.ADMIN_ADD_AREA_MIN, parse_mode="HTML")


@router.message(AdminAddProductStates.entering_area_min)
async def admin_enter_area_min(message: Message, state: FSMContext):
    if not message.text or not message.text.strip().isdigit():
        await message.answer(uz.ADMIN_INPUT_INVALID, parse_mode="HTML")
        return
    await state.update_data(area_min=int(message.text.strip()))
    await state.set_state(AdminAddProductStates.entering_area_max)
    await message.answer(uz.ADMIN_ADD_AREA_MAX, parse_mode="HTML")


@router.message(AdminAddProductStates.entering_area_max)
async def admin_enter_area_max(message: Message, state: FSMContext):
    if not message.text or not message.text.strip().isdigit():
        await message.answer(uz.ADMIN_INPUT_INVALID, parse_mode="HTML")
        return
    await state.update_data(area_max=int(message.text.strip()))
    await state.set_state(AdminAddProductStates.entering_price)
    await message.answer(uz.ADMIN_ADD_PRICE, parse_mode="HTML")


@router.message(AdminAddProductStates.entering_price)
async def admin_enter_price(message: Message, state: FSMContext):
    if not message.text or not message.text.strip().isdigit():
        await message.answer(uz.ADMIN_INPUT_INVALID, parse_mode="HTML")
        return
    await state.update_data(price=int(message.text.strip()))
    await state.set_state(AdminAddProductStates.entering_features)
    await message.answer(uz.ADMIN_ADD_FEATURES, parse_mode="HTML")


@router.message(AdminAddProductStates.entering_features)
async def admin_enter_features(message: Message, state: FSMContext):
    features = "" if message.text == "/skip" else (message.text or "").strip()
    await state.update_data(features=features)
    await state.set_state(AdminAddProductStates.entering_warranty)
    await message.answer(uz.ADMIN_ADD_WARRANTY, parse_mode="HTML")


@router.message(AdminAddProductStates.entering_warranty)
async def admin_enter_warranty(message: Message, state: FSMContext):
    if not message.text or not message.text.strip().isdigit():
        await message.answer(uz.ADMIN_INPUT_INVALID, parse_mode="HTML")
        return
    await state.update_data(warranty_years=int(message.text.strip()))
    await state.set_state(AdminAddProductStates.uploading_photo)
    await message.answer(uz.ADMIN_ADD_PHOTO, parse_mode="HTML")


@router.message(AdminAddProductStates.uploading_photo)
async def admin_upload_photo(message: Message, state: FSMContext):
    image_file_id = ""
    if message.photo:
        image_file_id = message.photo[-1].file_id
    data = await state.get_data()
    product_id = await add_product(
        name=data["name"],
        series=data["series"],
        category=data["category"],
        btu=data["btu"],
        area_min=data["area_min"],
        area_max=data["area_max"],
        price=data["price"],
        features=data.get("features", ""),
        warranty_years=data.get("warranty_years", 5),
        image_file_id=image_file_id,
    )
    await state.clear()
    await message.answer(
        uz.ADMIN_PRODUCT_ADDED.format(product_id=product_id),
        reply_markup=admin_menu_kb(),
        parse_mode="HTML",
    )
