from aiogram import Router, F, Bot
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message
from db.database import get_or_create_user, create_service_request
from keyboards.inline import ServiceCD, service_menu_kb, service_back_kb, service_confirm_kb, cancel_kb
from keyboards.inline import main_menu_kb
from states.order_states import ServiceStates
from texts import uz
from config import ADMIN_GROUP_ID

router = Router()


@router.callback_query(ServiceCD.filter(F.action == "menu"))
async def service_menu(callback: CallbackQuery):
    await callback.message.edit_text(
        uz.SERVICE_MENU,
        reply_markup=service_menu_kb(),
        parse_mode="HTML",
    )
    await callback.answer()


@router.callback_query(ServiceCD.filter(F.action == "centers"))
async def service_centers(callback: CallbackQuery):
    await callback.message.edit_text(
        uz.SERVICE_CENTERS,
        reply_markup=service_back_kb(),
        parse_mode="HTML",
    )
    await callback.answer()


@router.callback_query(ServiceCD.filter(F.action == "warranty"))
async def warranty_info(callback: CallbackQuery):
    await callback.message.edit_text(
        uz.WARRANTY_INFO,
        reply_markup=service_back_kb(),
        parse_mode="HTML",
    )
    await callback.answer()


@router.callback_query(ServiceCD.filter(F.action == "master"))
async def start_master_request(callback: CallbackQuery, state: FSMContext):
    await state.set_state(ServiceStates.entering_problem)
    await callback.message.edit_text(
        uz.MASTER_ENTER_PROBLEM,
        reply_markup=cancel_kb(),
        parse_mode="HTML",
    )
    await callback.answer()


@router.message(ServiceStates.entering_problem)
async def process_problem(message: Message, state: FSMContext):
    if not message.text or len(message.text.strip()) < 3:
        await message.answer(uz.ADMIN_INPUT_INVALID, parse_mode="HTML")
        return
    await state.update_data(problem=message.text.strip())
    await state.set_state(ServiceStates.entering_address)
    await message.answer(uz.MASTER_ENTER_ADDRESS, reply_markup=cancel_kb(), parse_mode="HTML")


@router.message(ServiceStates.entering_address)
async def process_service_address(message: Message, state: FSMContext):
    if not message.text or len(message.text.strip()) < 5:
        await message.answer(uz.ADMIN_INPUT_INVALID, parse_mode="HTML")
        return
    await state.update_data(address=message.text.strip())
    await state.set_state(ServiceStates.entering_preferred_time)
    await message.answer(uz.MASTER_ENTER_TIME, reply_markup=cancel_kb(), parse_mode="HTML")


@router.message(ServiceStates.entering_preferred_time)
async def process_preferred_time(message: Message, state: FSMContext):
    if not message.text or len(message.text.strip()) < 3:
        await message.answer(uz.ADMIN_INPUT_INVALID, parse_mode="HTML")
        return
    await state.update_data(preferred_time=message.text.strip())
    await state.set_state(ServiceStates.confirming)
    data = await state.get_data()
    text = uz.MASTER_CONFIRM.format(
        problem=data["problem"],
        address=data["address"],
        preferred_time=data["preferred_time"],
    )
    await message.answer(text, reply_markup=service_confirm_kb(), parse_mode="HTML")


@router.callback_query(ServiceCD.filter(F.action == "confirm"))
async def confirm_service_request(callback: CallbackQuery, state: FSMContext, bot: Bot):
    data = await state.get_data()
    if "problem" not in data:
        await callback.answer("Ma'lumotlar topilmadi.", show_alert=True)
        return
    user_id = await get_or_create_user(
        telegram_id=callback.from_user.id,
        name=callback.from_user.full_name,
        username=callback.from_user.username or "",
    )
    request_id = await create_service_request(
        user_id=user_id,
        problem=data["problem"],
        address=data["address"],
        preferred_time=data["preferred_time"],
    )
    await state.clear()
    await callback.message.edit_text(
        uz.MASTER_DONE.format(request_id=request_id),
        parse_mode="HTML",
    )
    if ADMIN_GROUP_ID:
        admin_text = uz.MASTER_NOTIFY_ADMIN.format(
            request_id=request_id,
            user_name=callback.from_user.full_name,
            username=callback.from_user.username or "yo'q",
            problem=data["problem"],
            address=data["address"],
            preferred_time=data["preferred_time"],
        )
        await bot.send_message(ADMIN_GROUP_ID, admin_text, parse_mode="HTML")
    await callback.answer()


@router.callback_query(ServiceCD.filter(F.action == "cancel"))
async def cancel_service(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await callback.message.edit_text(
        uz.CANCEL_ACTION,
        reply_markup=main_menu_kb(),
        parse_mode="HTML",
    )
    await callback.answer()
