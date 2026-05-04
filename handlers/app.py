from aiogram import Router, F
from aiogram.types import CallbackQuery
from keyboards.inline import app_kb
from texts import uz

router = Router()


@router.callback_query(F.data == "app")
async def show_app(callback: CallbackQuery):
    await callback.message.edit_text(
        uz.APP_TEXT,
        reply_markup=app_kb(),
        parse_mode="HTML",
    )
    await callback.answer()
