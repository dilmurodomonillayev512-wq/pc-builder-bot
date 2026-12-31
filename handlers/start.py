from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    WebAppInfo,
)
from aiogram.fsm.context import FSMContext

import config
from database.db import ensure_user

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    await state.clear()
    await ensure_user(
        message.from_user.id,
        message.from_user.username,
        message.from_user.full_name,
    )

    name = message.from_user.first_name or "Do'stim"
    app_url = config.WEBAPP_URL

    text = (
        f"👋 <b>Salom, {name}!</b>\n\n"
        f"🖥️ <b>PC Builder Pro</b> ilovasiga xush kelibsiz!\n"
        f"Bu yerda barcha jihozlar rasmi, aniq narx hisobi, 15 ta til, 8 ta valyuta, "
        f"moslik tekshiruvi, FPS hisoblagich va profil — <b>hammasi ilova ichida</b>.\n\n"
        f"👇 Boshlash uchun ilovani oching:"
    )

    if app_url and app_url.startswith("https://"):
        kb = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="🚀 Ilovani ochish", web_app=WebAppInfo(url=app_url))]
        ])
    else:
        kb = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="🛠️ Bot ichida davom etish", callback_data="menu:builder")]
        ])

    await message.answer(text, reply_markup=kb, parse_mode="HTML")
