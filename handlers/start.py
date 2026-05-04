from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from db.database import get_or_create_user
from keyboards.inline import main_menu_kb
from texts import uz

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    await get_or_create_user(
        telegram_id=message.from_user.id,
        name=message.from_user.full_name,
        username=message.from_user.username or "",
    )
    await message.answer(
        uz.WELCOME,
        reply_markup=main_menu_kb(),
        parse_mode="HTML",
    )


@router.callback_query(F.data == "main_menu")
async def back_to_main(callback: CallbackQuery):
    await callback.message.edit_text(
        uz.MAIN_MENU_PROMPT,
        reply_markup=main_menu_kb(),
        parse_mode="HTML",
    )
    await callback.answer()
