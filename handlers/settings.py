from aiogram import Router, F
from aiogram.types import CallbackQuery

from database.db import get_user, set_user_language, set_user_currency
from data.currencies import CURRENCIES
from keyboards.inline import settings_kb, languages_kb, currencies_kb
from locales.translations import LANGUAGES, t

router = Router()


@router.callback_query(F.data == "menu:settings")
async def cb_settings(callback: CallbackQuery):
    user = await get_user(callback.from_user.id)
    lang = user["language"]
    curr = user["currency"]
    await callback.message.edit_text(
        t(lang, "settings_title"),
        reply_markup=settings_kb(lang, curr),
        parse_mode="HTML",
    )
    await callback.answer()


@router.callback_query(F.data == "settings:lang")
async def cb_choose_lang(callback: CallbackQuery):
    user = await get_user(callback.from_user.id)
    lang = user["language"]
    await callback.message.edit_text(
        t(lang, "choose_lang"),
        reply_markup=languages_kb(lang),
        parse_mode="HTML",
    )
    await callback.answer()


@router.callback_query(F.data.startswith("set_lang:"))
async def cb_set_lang(callback: CallbackQuery):
    new_lang = callback.data.split(":")[1]
    if new_lang not in LANGUAGES:
        await callback.answer("Invalid language")
        return
    await set_user_language(callback.from_user.id, new_lang)
    user = await get_user(callback.from_user.id)
    curr = user["currency"]
    lang_label = f"{LANGUAGES[new_lang]['flag']} {LANGUAGES[new_lang]['name']}"
    await callback.answer(t(new_lang, "lang_updated", lang=lang_label), show_alert=False)
    await callback.message.edit_text(
        t(new_lang, "settings_title"),
        reply_markup=settings_kb(new_lang, curr),
        parse_mode="HTML",
    )


@router.callback_query(F.data == "settings:curr")
async def cb_choose_curr(callback: CallbackQuery):
    user = await get_user(callback.from_user.id)
    lang = user["language"]
    curr = user["currency"]
    await callback.message.edit_text(
        t(lang, "choose_curr"),
        reply_markup=currencies_kb(lang, curr),
        parse_mode="HTML",
    )
    await callback.answer()


@router.callback_query(F.data.startswith("set_curr:"))
async def cb_set_curr(callback: CallbackQuery):
    new_curr = callback.data.split(":")[1]
    if new_curr not in CURRENCIES:
        await callback.answer("Invalid currency")
        return
    await set_user_currency(callback.from_user.id, new_curr)
    user = await get_user(callback.from_user.id)
    lang = user["language"]
    await callback.answer(t(lang, "curr_updated", curr=new_curr), show_alert=False)
    await callback.message.edit_text(
        t(lang, "settings_title"),
        reply_markup=settings_kb(lang, new_curr),
        parse_mode="HTML",
    )
