from aiogram import Router, F, Bot
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message
from db.database import get_or_create_user, get_product, create_order, update_order_status, get_order
from keyboards.inline import OrderCD, order_warning_kb, order_confirm_kb, cancel_kb, admin_order_action_kb, main_menu_kb
from keyboards.inline import AdminCD
from keyboards.reply import contact_kb, location_kb, remove_kb
from states.order_states import OrderStates
from utils.helpers import validate_phone, format_price
from texts import uz
from config import ADMIN_GROUP_ID

router = Router()


@router.callback_query(OrderCD.filter(F.action == "start"))
async def start_order(callback: CallbackQuery, callback_data: OrderCD, state: FSMContext):
    product = await get_product(callback_data.product_id)
    if not product:
        await callback.answer("Mahsulot topilmadi.", show_alert=True)
        return
    qty = callback_data.qty or 1
    await state.update_data(product_id=product["id"], product=product, quantity=qty)
    await state.set_state(OrderStates.entering_room_size)
    await callback.message.edit_text(
        uz.ORDER_START.format(name=product["name"]),
        reply_markup=cancel_kb(),
        parse_mode="HTML",
    )
    await callback.answer()


@router.message(OrderStates.entering_room_size)
async def process_room_size(message: Message, state: FSMContext):
    if message.text == uz.BTN_CANCEL_REPLY:
        await _cancel_with_reply(message, state)
        return
    if not message.text or not message.text.strip().isdigit():
        await message.answer(uz.ORDER_ROOM_SIZE_INVALID, parse_mode="HTML")
        return
    size = int(message.text.strip())
    data = await state.get_data()
    product = data["product"]
    await state.update_data(room_size=size)
    if size < product["area_min"] or size > product["area_max"]:
        await message.answer(
            uz.ORDER_ROOM_SIZE_WARNING.format(
                area_min=product["area_min"], area_max=product["area_max"], size=size
            ),
            reply_markup=order_warning_kb(product["id"]),
            parse_mode="HTML",
        )
    else:
        await state.set_state(OrderStates.entering_name)
        await message.answer(uz.ORDER_ENTER_NAME, reply_markup=cancel_kb(), parse_mode="HTML")


@router.callback_query(OrderCD.filter(F.action == "continue"))
async def continue_after_warning(callback: CallbackQuery, state: FSMContext):
    await state.set_state(OrderStates.entering_name)
    await callback.message.edit_text(uz.ORDER_ENTER_NAME, reply_markup=cancel_kb(), parse_mode="HTML")
    await callback.answer()


@router.message(OrderStates.entering_name)
async def process_name(message: Message, state: FSMContext):
    if message.text == uz.BTN_CANCEL_REPLY:
        await _cancel_with_reply(message, state)
        return
    if not message.text or len(message.text.strip()) < 2:
        await message.answer(uz.ADMIN_INPUT_INVALID, parse_mode="HTML")
        return
    await state.update_data(customer_name=message.text.strip())
    await state.set_state(OrderStates.entering_phone)
    await message.answer(uz.ORDER_ENTER_PHONE, reply_markup=contact_kb(), parse_mode="HTML")


# Kontakt tugmasi orqali telefon raqam
@router.message(OrderStates.entering_phone, F.contact)
async def process_phone_contact(message: Message, state: FSMContext):
    phone = validate_phone(message.contact.phone_number)
    if not phone:
        await message.answer(uz.ORDER_PHONE_INVALID, reply_markup=contact_kb(), parse_mode="HTML")
        return
    await state.update_data(phone=phone)
    await state.set_state(OrderStates.entering_address)
    await message.answer(uz.ORDER_ENTER_ADDRESS, reply_markup=location_kb(), parse_mode="HTML")


# Matn yozsa — tugmani bosishga yo'naltirish
@router.message(OrderStates.entering_phone)
async def process_phone_text(message: Message, state: FSMContext):
    if message.text == uz.BTN_CANCEL_REPLY:
        await _cancel_with_reply(message, state)
        return
    await message.answer(
        "📱 Iltimos, <b>«Kontaktimni ulashish»</b> tugmasini bosing.",
        reply_markup=contact_kb(),
        parse_mode="HTML",
    )


# Lokatsiya tugmasi orqali manzil
@router.message(OrderStates.entering_address, F.location)
async def process_address_location(message: Message, state: FSMContext):
    lat = message.location.latitude
    lon = message.location.longitude
    maps_link = f"https://maps.google.com/maps?q={lat},{lon}"
    address = f"📍 {lat:.5f}, {lon:.5f}\n{maps_link}"
    await state.update_data(address=address, lat=lat, lon=lon)
    await _show_confirmation(message, state)


# Matn yozsa — tugmani bosishga yo'naltirish
@router.message(OrderStates.entering_address)
async def process_address_text(message: Message, state: FSMContext):
    if message.text == uz.BTN_CANCEL_REPLY:
        await _cancel_with_reply(message, state)
        return
    await message.answer(
        "📍 Iltimos, <b>«Lokatsiyamni ulashish»</b> tugmasini bosing.",
        reply_markup=location_kb(),
        parse_mode="HTML",
    )


async def _show_confirmation(message: Message, state: FSMContext):
    await state.set_state(OrderStates.confirming)
    data = await state.get_data()
    product = data["product"]
    qty = data.get("quantity", 1)
    address_display = data["address"]
    if len(address_display) > 60:
        address_display = address_display[:60] + "..."
    text = uz.ORDER_CONFIRM.format(
        name=product["name"],
        quantity=qty,
        room_size=data["room_size"],
        customer_name=data["customer_name"],
        phone=data["phone"],
        address=address_display,
        price=format_price(product["price"] * qty, product.get("currency", "UZS")),
    )
    # ReplyKeyboard ni o'chirib, inline confirm ko'rsatamiz
    await message.answer(text, reply_markup=remove_kb(), parse_mode="HTML")
    await message.answer("Tasdiqlaysizmi?", reply_markup=order_confirm_kb())


@router.callback_query(OrderCD.filter(F.action == "confirm"))
async def confirm_order(callback: CallbackQuery, state: FSMContext, bot: Bot):
    data = await state.get_data()
    product = data["product"]
    user_id = await get_or_create_user(
        telegram_id=callback.from_user.id,
        name=callback.from_user.full_name,
        username=callback.from_user.username or "",
    )
    order_id = await create_order(
        user_id=user_id,
        product_id=product["id"],
        room_size=data["room_size"],
        customer_name=data["customer_name"],
        phone=data["phone"],
        address=data["address"],
    )
    await state.clear()
    await callback.message.edit_text(
        uz.ORDER_DONE.format(order_id=order_id),
        parse_mode="HTML",
    )
    if ADMIN_GROUP_ID:
        qty = data.get("quantity", 1)
        admin_text = uz.ORDER_NOTIFY_ADMIN.format(
            order_id=order_id,
            name=product["name"],
            quantity=qty,
            room_size=data["room_size"],
            customer_name=data["customer_name"],
            phone=data["phone"],
            address=data["address"],
            price=format_price(product["price"] * qty, product.get("currency", "UZS")),
        )
        await bot.send_message(
            ADMIN_GROUP_ID,
            admin_text,
            reply_markup=admin_order_action_kb(order_id),
            parse_mode="HTML",
        )
        # Lokatsiya bo'lsa, alohida lokatsiya xabar ham yuboramiz
        if data.get("lat") and data.get("lon"):
            await bot.send_location(ADMIN_GROUP_ID, latitude=data["lat"], longitude=data["lon"])
    await callback.answer()


@router.callback_query(OrderCD.filter(F.action == "cancel"))
async def cancel_order(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await callback.message.edit_text(
        uz.CANCEL_ACTION,
        reply_markup=main_menu_kb(),
        parse_mode="HTML",
    )
    await callback.answer()


async def _cancel_with_reply(message: Message, state: FSMContext):
    """ReplyKeyboard tugmasi orqali bekor qilish."""
    await state.clear()
    await message.answer(
        uz.CANCEL_ACTION,
        reply_markup=remove_kb(),
        parse_mode="HTML",
    )
    await message.answer(uz.MAIN_MENU_PROMPT, reply_markup=main_menu_kb(), parse_mode="HTML")


# Admin: buyurtma holatini o'zgartirish
@router.callback_query(AdminCD.filter(F.action == "order_status"))
async def admin_order_status(callback: CallbackQuery, callback_data: AdminCD, bot: Bot):
    order = await get_order(callback_data.order_id)
    if not order:
        await callback.answer("Buyurtma topilmadi.", show_alert=True)
        return
    await update_order_status(callback_data.order_id, callback_data.status)
    if callback_data.status == "confirmed":
        status_text = uz.ORDER_STATUS_CONFIRMED.format(order_id=callback_data.order_id)
        user_text = uz.ORDER_CONFIRMED_NOTIFY.format(order_id=callback_data.order_id)
    else:
        status_text = uz.ORDER_STATUS_CANCELLED.format(order_id=callback_data.order_id)
        user_text = uz.ORDER_REJECTED_NOTIFY.format(order_id=callback_data.order_id)
    await callback.message.edit_text(status_text, parse_mode="HTML")
    try:
        await bot.send_message(order["user_id"], user_text, parse_mode="HTML")
    except Exception:
        pass
    await callback.answer()
