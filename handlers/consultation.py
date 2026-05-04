from aiogram import Router, F, Bot
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message
from keyboards.inline import ConsultCD, consult_menu_kb, consult_back_kb, main_menu_kb
from states.order_states import ConsultationStates
from texts import uz
from config import ADMIN_GROUP_ID

router = Router()


@router.callback_query(ConsultCD.filter(F.action == "menu"))
async def consult_menu(callback: CallbackQuery):
    await callback.message.edit_text(
        uz.CONSULT_MENU,
        reply_markup=consult_menu_kb(),
        parse_mode="HTML",
    )
    await callback.answer()


@router.callback_query(ConsultCD.filter(F.action == "faq"))
async def show_faq(callback: CallbackQuery):
    await callback.message.edit_text(
        uz.FAQ_TEXT,
        reply_markup=consult_back_kb(),
        parse_mode="HTML",
    )
    await callback.answer()


@router.callback_query(ConsultCD.filter(F.action == "ask"))
async def start_question(callback: CallbackQuery, state: FSMContext):
    await state.set_state(ConsultationStates.entering_question)
    await callback.message.edit_text(
        uz.CONSULT_ENTER_QUESTION,
        reply_markup=consult_back_kb(),
        parse_mode="HTML",
    )
    await callback.answer()


@router.message(ConsultationStates.entering_question)
async def process_question(message: Message, state: FSMContext, bot: Bot):
    if not message.text or len(message.text.strip()) < 3:
        await message.answer(uz.ADMIN_INPUT_INVALID, parse_mode="HTML")
        return
    await state.clear()
    await message.answer(uz.CONSULT_QUESTION_SENT, parse_mode="HTML")
    if ADMIN_GROUP_ID:
        admin_text = uz.CONSULT_NOTIFY_ADMIN.format(
            user_name=message.from_user.full_name,
            username=message.from_user.username or "yo'q",
            user_id=message.from_user.id,
            question=message.text.strip(),
        )
        hint = uz.CONSULT_REPLY_HINT.format(username=message.from_user.username or str(message.from_user.id))
        await bot.send_message(ADMIN_GROUP_ID, f"{admin_text}\n\n💡 {hint}", parse_mode="HTML")
