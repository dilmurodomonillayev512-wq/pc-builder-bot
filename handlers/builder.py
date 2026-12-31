from aiogram import Router, F
from aiogram.types import CallbackQuery, Message, FSInputFile
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from database.db import (
    get_user,
    get_current_build,
    set_build_component,
    clear_current_build,
    save_build,
    is_favorite,
    toggle_favorite,
)
from data.components import COMPONENTS_BY_ID, get_components_by_category
from data.currencies import format_price
from keyboards.inline import builder_kb, category_items_kb, component_detail_kb
from locales.translations import t
from utils.compatibility import analyze_build
from utils.image_gen import generate_build_receipt
from utils.media import send_component_photo

router = Router()


class SaveBuildFSM(StatesGroup):
    waiting_name = State()


def _format_builder_summary(lang: str, curr: str, build: dict[str, str]) -> str:
    analysis = analyze_build(build)
    lines = [
        t(lang, "builder_title"),
        "",
        t(lang, "total_price", price=format_price(analysis["total_usd"], curr)),
        t(lang, "total_tdp", tdp=analysis["total_tdp"]),
    ]
    if not analysis["is_compatible"]:
        lines.append(t(lang, "compat_warn", issues="\n".join(analysis["issues"])))
    elif not analysis["is_complete"]:
        lines.append(t(lang, "compat_incomplete", missing=", ".join(analysis["missing"])))
    else:
        lines.append(t(lang, "compat_ok"))

    lines.append("")
    lines.append(t(lang, "select_category"))
    return "\n".join(lines)


def _format_component_caption(comp: dict, curr: str) -> str:
    lines = [
        f"📦 <b>{comp['name']}</b>",
        f"🏷️ Brand: <b>{comp['brand']}</b>  |  💰 <b>{format_price(comp['price_usd'], curr)}</b>",
        "",
    ]
    for k, v in comp.get("specs", {}).items():
        lines.append(f"• <b>{k}:</b> {v}")
    lines.append(f"\n⚡ Performance Score: <b>{comp.get('score', 50)}/100</b>")
    return "\n".join(lines)


@router.callback_query(F.data == "menu:builder")
async def cb_builder(callback: CallbackQuery):
    user = await get_user(callback.from_user.id)
    lang, curr = user["language"], user["currency"]
    build = await get_current_build(callback.from_user.id)
    text = _format_builder_summary(lang, curr, build)
    kb = builder_kb(lang, curr, build)

    if callback.message.photo:
        await callback.message.delete()
        await callback.message.answer(text, reply_markup=kb, parse_mode="HTML")
    else:
        await callback.message.edit_text(text, reply_markup=kb, parse_mode="HTML")
    await callback.answer()


@router.callback_query(F.data.startswith("cat:"))
async def cb_category(callback: CallbackQuery):
    cat = callback.data.split(":")[1]
    user = await get_user(callback.from_user.id)
    lang, curr = user["language"], user["currency"]
    items = get_components_by_category(cat)
    build = await get_current_build(callback.from_user.id)
    selected_id = build.get(cat)

    text = f"📂 <b>{t(lang, f'cat_{cat}')}</b> ({len(items)} items)\n\nSelect a component to view its photo & specs:"
    kb = category_items_kb(lang, curr, cat, items, selected_id)

    if callback.message.photo:
        await callback.message.delete()
        await callback.message.answer(text, reply_markup=kb, parse_mode="HTML")
    else:
        await callback.message.edit_text(text, reply_markup=kb, parse_mode="HTML")
    await callback.answer()


@router.callback_query(F.data.startswith("item:"))
async def cb_item_detail(callback: CallbackQuery):
    comp_id = callback.data.split(":")[1]
    comp = COMPONENTS_BY_ID.get(comp_id)
    if not comp:
        await callback.answer("Component not found")
        return

    user = await get_user(callback.from_user.id)
    lang, curr = user["language"], user["currency"]
    build = await get_current_build(callback.from_user.id)
    is_sel = build.get(comp["category"]) == comp_id
    fav = await is_favorite(callback.from_user.id, comp_id)

    cat_items = get_components_by_category(comp["category"])
    ids = [c["id"] for c in cat_items]
    idx = ids.index(comp_id)
    prev_id = ids[idx - 1] if idx > 0 else None
    next_id = ids[idx + 1] if idx < len(ids) - 1 else None

    caption = _format_component_caption(comp, curr)
    kb = component_detail_kb(lang, comp, is_sel, fav, prev_id, next_id)

    await callback.message.delete()
    await send_component_photo(callback.message, comp_id, caption, reply_markup=kb)
    await callback.answer()


@router.callback_query(F.data.startswith("select:"))
async def cb_select_component(callback: CallbackQuery):
    comp_id = callback.data.split(":")[1]
    comp = COMPONENTS_BY_ID.get(comp_id)
    if not comp:
        await callback.answer("Not found")
        return

    await set_build_component(callback.from_user.id, comp["category"], comp_id)
    user = await get_user(callback.from_user.id)
    lang = user["language"]
    fav = await is_favorite(callback.from_user.id, comp_id)

    cat_items = get_components_by_category(comp["category"])
    ids = [c["id"] for c in cat_items]
    idx = ids.index(comp_id)
    prev_id = ids[idx - 1] if idx > 0 else None
    next_id = ids[idx + 1] if idx < len(ids) - 1 else None

    kb = component_detail_kb(lang, comp, True, fav, prev_id, next_id)
    await callback.message.edit_reply_markup(reply_markup=kb)
    await callback.answer(t(lang, "added_toast", name=comp["name"]), show_alert=False)


@router.callback_query(F.data.startswith("fav:"))
async def cb_toggle_fav(callback: CallbackQuery):
    comp_id = callback.data.split(":")[1]
    comp = COMPONENTS_BY_ID.get(comp_id)
    if not comp:
        await callback.answer("Not found")
        return

    new_fav = await toggle_favorite(callback.from_user.id, comp_id)
    user = await get_user(callback.from_user.id)
    lang = user["language"]
    build = await get_current_build(callback.from_user.id)
    is_sel = build.get(comp["category"]) == comp_id

    cat_items = get_components_by_category(comp["category"])
    ids = [c["id"] for c in cat_items]
    idx = ids.index(comp_id)
    prev_id = ids[idx - 1] if idx > 0 else None
    next_id = ids[idx + 1] if idx < len(ids) - 1 else None

    kb = component_detail_kb(lang, comp, is_sel, new_fav, prev_id, next_id)
    await callback.message.edit_reply_markup(reply_markup=kb)
    await callback.answer("❤️ Added to favorites" if new_fav else "💔 Removed from favorites")


@router.callback_query(F.data == "build:clear")
async def cb_clear_build(callback: CallbackQuery):
    await clear_current_build(callback.from_user.id)
    user = await get_user(callback.from_user.id)
    lang, curr = user["language"], user["currency"]
    text = _format_builder_summary(lang, curr, {})
    await callback.message.edit_text(text, reply_markup=builder_kb(lang, curr, {}), parse_mode="HTML")
    await callback.answer(t(lang, "cleared_toast"))


@router.callback_query(F.data == "build:receipt")
async def cb_receipt(callback: CallbackQuery):
    user = await get_user(callback.from_user.id)
    curr = user["currency"]
    build = await get_current_build(callback.from_user.id)
    if not build:
        await callback.answer("Build is empty!", show_alert=True)
        return

    analysis = analyze_build(build)
    receipt_path = generate_build_receipt(callback.from_user.id, analysis, curr)
    await callback.message.answer_photo(
        photo=FSInputFile(receipt_path),
        caption=f"🧾 <b>PC Build Receipt</b>\n💰 Total: <b>{format_price(analysis['total_usd'], curr)}</b>",
        parse_mode="HTML",
    )
    await callback.answer()


@router.callback_query(F.data == "build:fps")
async def cb_fps(callback: CallbackQuery):
    build = await get_current_build(callback.from_user.id)
    analysis = analyze_build(build)
    fps = analysis.get("fps")
    if not fps:
        await callback.answer("Select both a CPU and GPU first!", show_alert=True)
        return

    msg = (
        f"🎮 FPS & Bottleneck Estimate:\n"
        f"⚖️ Bottleneck: {fps['bottleneck_pct']}% ({fps['bottleneck_side']})\n\n"
        f"• CS2 (1080p High): ~{fps['cs2_1080p']} FPS\n"
        f"• Valorant (1080p): ~{fps['valorant_1080p']} FPS\n"
        f"• GTA V (1080p Ultra): ~{fps['gtav_1080p']} FPS\n"
        f"• Cyberpunk 2077 (1440p): ~{fps['cyberpunk_1440p']} FPS"
    )
    await callback.answer(msg, show_alert=True)


@router.callback_query(F.data == "build:save")
async def cb_save_start(callback: CallbackQuery, state: FSMContext):
    user = await get_user(callback.from_user.id)
    lang = user["language"]
    await state.set_state(SaveBuildFSM.waiting_name)
    await callback.message.answer(t(lang, "saved_prompt"), parse_mode="HTML")
    await callback.answer()


@router.message(SaveBuildFSM.waiting_name)
async def msg_save_name(message: Message, state: FSMContext):
    name = message.text.strip()[:50]
    user = await get_user(message.from_user.id)
    lang, curr = user["language"], user["currency"]
    build = await get_current_build(message.from_user.id)
    analysis = analyze_build(build)
    await save_build(message.from_user.id, name, build, analysis["total_usd"])
    await state.clear()
    await message.answer(
        t(lang, "saved_success", name=name),
        reply_markup=builder_kb(lang, curr, build),
        parse_mode="HTML",
    )
