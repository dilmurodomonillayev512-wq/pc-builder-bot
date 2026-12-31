from aiogram import Router, F
from aiogram.types import CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton

from database.db import (
    get_user,
    get_saved_builds,
    get_saved_build_by_id,
    delete_saved_build,
    load_build_dict,
    get_favorites,
)
from data.components import COMPONENTS_BY_ID
from data.currencies import format_price
from keyboards.inline import profile_kb, builder_kb
from locales.translations import LANGUAGES, t
from utils.compatibility import analyze_build

router = Router()


@router.callback_query(F.data == "menu:profile")
async def cb_profile(callback: CallbackQuery):
    user = await get_user(callback.from_user.id)
    lang, curr = user["language"], user["currency"]
    saved = await get_saved_builds(callback.from_user.id)
    favs = await get_favorites(callback.from_user.id)
    lang_name = f"{LANGUAGES[lang]['flag']} {LANGUAGES[lang]['name']}"

    text = t(
        lang,
        "profile_title",
        user_id=callback.from_user.id,
        name=callback.from_user.full_name,
        lang=lang_name,
        currency=curr,
        saved_count=len(saved),
        fav_count=len(favs),
    )
    await callback.message.edit_text(text, reply_markup=profile_kb(lang), parse_mode="HTML")
    await callback.answer()


@router.callback_query(F.data == "profile:builds")
async def cb_my_builds(callback: CallbackQuery):
    user = await get_user(callback.from_user.id)
    lang, curr = user["language"], user["currency"]
    saved = await get_saved_builds(callback.from_user.id)

    if not saved:
        await callback.answer("No saved builds yet!", show_alert=True)
        return

    rows = []
    for b in saved:
        price = format_price(b["total_usd"], curr)
        rows.append([
            InlineKeyboardButton(text=f"🖥️ {b['name']} ({price})", callback_data=f"load_saved:{b['id']}"),
            InlineKeyboardButton(text="🗑️", callback_data=f"del_saved:{b['id']}"),
        ])
    rows.append([InlineKeyboardButton(text=t(lang, "btn_back"), callback_data="menu:profile")])

    await callback.message.edit_text(
        f"💾 <b>{t(lang, 'btn_my_builds')}</b> ({len(saved)})",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=rows),
        parse_mode="HTML",
    )
    await callback.answer()


@router.callback_query(F.data.startswith("load_saved:"))
async def cb_load_saved(callback: CallbackQuery):
    build_id = int(callback.data.split(":")[1])
    saved = await get_saved_build_by_id(build_id, callback.from_user.id)
    if not saved:
        await callback.answer("Not found")
        return

    await load_build_dict(callback.from_user.id, saved["components"])
    user = await get_user(callback.from_user.id)
    lang, curr = user["language"], user["currency"]
    analysis = analyze_build(saved["components"])
    text = (
        f"{t(lang, 'builder_title')}\n\n"
        f"{t(lang, 'total_price', price=format_price(analysis['total_usd'], curr))}\n"
        f"{t(lang, 'total_tdp', tdp=analysis['total_tdp'])}\n\n"
        f"{t(lang, 'select_category')}"
    )
    await callback.message.edit_text(
        text, reply_markup=builder_kb(lang, curr, saved["components"]), parse_mode="HTML"
    )
    await callback.answer(f"✅ Loaded: {saved['name']}")


@router.callback_query(F.data.startswith("del_saved:"))
async def cb_del_saved(callback: CallbackQuery):
    build_id = int(callback.data.split(":")[1])
    await delete_saved_build(build_id, callback.from_user.id)
    await callback.answer("🗑️ Deleted")
    await cb_my_builds(callback)


@router.callback_query(F.data == "profile:favs")
async def cb_my_favs(callback: CallbackQuery):
    user = await get_user(callback.from_user.id)
    lang, curr = user["language"], user["currency"]
    fav_ids = await get_favorites(callback.from_user.id)

    if not fav_ids:
        await callback.answer("No favorites yet!", show_alert=True)
        return

    rows = []
    for cid in fav_ids:
        comp = COMPONENTS_BY_ID.get(cid)
        if comp:
            price = format_price(comp["price_usd"], curr)
            rows.append([
                InlineKeyboardButton(
                    text=f"❤️ {comp['name']} — {price}",
                    callback_data=f"item:{cid}:0",
                )
            ])
    rows.append([InlineKeyboardButton(text=t(lang, "btn_back"), callback_data="menu:profile")])

    await callback.message.edit_text(
        f"❤️ <b>{t(lang, 'btn_my_favs')}</b> ({len(rows) - 1})",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=rows),
        parse_mode="HTML",
    )
    await callback.answer()
