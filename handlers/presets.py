from aiogram import Router, F
from aiogram.types import CallbackQuery

from database.db import get_user, load_build_dict
from data.components import COMPONENTS_BY_ID
from data.currencies import format_price
from data.presets import PRESETS
from keyboards.inline import presets_kb, preset_detail_kb, builder_kb
from locales.translations import t
from utils.compatibility import analyze_build

router = Router()


@router.callback_query(F.data == "menu:presets")
async def cb_presets(callback: CallbackQuery):
    user = await get_user(callback.from_user.id)
    lang = user["language"]
    curr = user["currency"]
    await callback.message.edit_text(
        t(lang, "presets_title"),
        reply_markup=presets_kb(lang, curr),
        parse_mode="HTML",
    )
    await callback.answer()


@router.callback_query(F.data.startswith("preset:"))
async def cb_preset_detail(callback: CallbackQuery):
    preset_id = callback.data.split(":")[1]
    preset = next((p for p in PRESETS if p["id"] == preset_id), None)
    if not preset:
        await callback.answer("Not found")
        return

    user = await get_user(callback.from_user.id)
    lang = user["language"]
    curr = user["currency"]
    analysis = analyze_build(preset["components"])

    lines = [f"{preset['emoji']} <b>{preset['name']}</b>  <i>({preset['tag']})</i>\n"]
    for cat, comp_id in preset["components"].items():
        comp = COMPONENTS_BY_ID[comp_id]
        lines.append(f"• <b>{cat.upper()}:</b> {comp['name']} — {format_price(comp['price_usd'], curr)}")

    lines.append(f"\n{t(lang, 'total_price', price=format_price(analysis['total_usd'], curr))}")
    lines.append(t(lang, "total_tdp", tdp=analysis["total_tdp"]))
    if analysis["fps"]:
        fps = analysis["fps"]
        lines.append(
            f"🎮 <b>Est. FPS:</b> CS2 ~{fps['cs2_1080p']} | Cyberpunk 2K ~{fps['cyberpunk_1440p']}"
        )

    await callback.message.edit_text(
        "\n".join(lines),
        reply_markup=preset_detail_kb(lang, preset_id),
        parse_mode="HTML",
    )
    await callback.answer()


@router.callback_query(F.data.startswith("load_preset:"))
async def cb_load_preset(callback: CallbackQuery):
    preset_id = callback.data.split(":")[1]
    preset = next((p for p in PRESETS if p["id"] == preset_id), None)
    if not preset:
        await callback.answer("Not found")
        return

    await load_build_dict(callback.from_user.id, preset["components"])
    user = await get_user(callback.from_user.id)
    lang = user["language"]
    curr = user["currency"]
    analysis = analyze_build(preset["components"])

    await callback.answer(t(lang, "preset_loaded"), show_alert=False)
    text = (
        f"{t(lang, 'builder_title')}\n\n"
        f"{t(lang, 'total_price', price=format_price(analysis['total_usd'], curr))}\n"
        f"{t(lang, 'total_tdp', tdp=analysis['total_tdp'])}\n"
        f"{t(lang, 'compat_ok')}\n\n"
        f"{t(lang, 'select_category')}"
    )
    await callback.message.edit_text(
        text,
        reply_markup=builder_kb(lang, curr, preset["components"]),
        parse_mode="HTML",
    )
