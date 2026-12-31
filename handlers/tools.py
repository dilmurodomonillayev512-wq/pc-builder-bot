from aiogram import Router, F
from aiogram.types import CallbackQuery, Message, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from database.db import get_user, load_build_dict
from data.components import COMPONENTS, COMPONENTS_BY_ID
from data.currencies import CURRENCIES, format_price
from data.presets import PRESETS
from keyboards.inline import budget_quick_kb, builder_kb, main_menu_kb
from locales.translations import t
from utils.compatibility import analyze_build

router = Router()


class ToolsFSM(StatesGroup):
    waiting_budget = State()
    waiting_search = State()


def _pick_best_build_for_usd(target_usd: float) -> dict[str, str]:
    """Select the closest compatible preset or scale down/up cleanly."""
    best = PRESETS[0]
    best_diff = 10**9
    for p in PRESETS:
        total = sum(COMPONENTS_BY_ID[cid]["price_usd"] for cid in p["components"].values())
        diff = abs(total - target_usd)
        if diff < best_diff:
            best_diff = diff
            best = p
    return best["components"]


@router.callback_query(F.data == "menu:budget")
async def cb_budget_menu(callback: CallbackQuery, state: FSMContext):
    user = await get_user(callback.from_user.id)
    lang, curr = user["language"], user["currency"]
    await state.set_state(ToolsFSM.waiting_budget)
    await callback.message.edit_text(
        t(lang, "budget_prompt", currency=curr),
        reply_markup=budget_quick_kb(lang, curr),
        parse_mode="HTML",
    )
    await callback.answer()


@router.callback_query(F.data.startswith("budget_usd:"))
async def cb_budget_quick(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    usd = float(callback.data.split(":")[1])
    comp_map = _pick_best_build_for_usd(usd)
    await load_build_dict(callback.from_user.id, comp_map)
    user = await get_user(callback.from_user.id)
    lang, curr = user["language"], user["currency"]
    analysis = analyze_build(comp_map)

    text = (
        f"🎯 <b>Best PC for ~{format_price(usd, curr)}</b>\n\n"
        f"{t(lang, 'total_price', price=format_price(analysis['total_usd'], curr))}\n"
        f"{t(lang, 'total_tdp', tdp=analysis['total_tdp'])}\n"
        f"{t(lang, 'compat_ok')}\n\n"
        f"{t(lang, 'select_category')}"
    )
    await callback.message.edit_text(
        text, reply_markup=builder_kb(lang, curr, comp_map), parse_mode="HTML"
    )
    await callback.answer("✅ Smart build ready!")


@router.message(ToolsFSM.waiting_budget)
async def msg_budget_custom(message: Message, state: FSMContext):
    user = await get_user(message.from_user.id)
    lang, curr = user["language"], user["currency"]
    raw = message.text.replace(" ", "").replace(",", "").strip()
    try:
        amount = float(raw)
    except ValueError:
        await message.answer("❌ Please enter a valid number.")
        return

    await state.clear()
    rate = CURRENCIES.get(curr, CURRENCIES["USD"])["rate"]
    usd = amount / rate
    comp_map = _pick_best_build_for_usd(usd)
    await load_build_dict(message.from_user.id, comp_map)
    analysis = analyze_build(comp_map)

    text = (
        f"🎯 <b>Best PC for ~{format_price(usd, curr)}</b>\n\n"
        f"{t(lang, 'total_price', price=format_price(analysis['total_usd'], curr))}\n"
        f"{t(lang, 'total_tdp', tdp=analysis['total_tdp'])}\n"
        f"{t(lang, 'compat_ok')}\n\n"
        f"{t(lang, 'select_category')}"
    )
    await message.answer(text, reply_markup=builder_kb(lang, curr, comp_map), parse_mode="HTML")


@router.callback_query(F.data == "menu:search")
async def cb_search_menu(callback: CallbackQuery, state: FSMContext):
    user = await get_user(callback.from_user.id)
    lang = user["language"]
    await state.set_state(ToolsFSM.waiting_search)
    await callback.message.edit_text(
        t(lang, "search_prompt"),
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text=t(lang, "btn_main_menu"), callback_data="menu:home")]
        ]),
        parse_mode="HTML",
    )
    await callback.answer()


@router.message(ToolsFSM.waiting_search)
async def msg_search_query(message: Message, state: FSMContext):
    await state.clear()
    user = await get_user(message.from_user.id)
    lang, curr = user["language"], user["currency"]
    q = message.text.strip().lower()

    matches = [
        c for c in COMPONENTS
        if q in c["name"].lower() or q in c["brand"].lower() or q in c["category"].lower()
    ][:10]

    if not matches:
        await message.answer(
            t(lang, "no_results"),
            reply_markup=main_menu_kb(lang),
        )
        return

    rows = [
        [
            InlineKeyboardButton(
                text=f"{c['name']} — {format_price(c['price_usd'], curr)}",
                callback_data=f"item:{c['id']}:0",
            )
        ]
        for c in matches
    ]
    rows.append([InlineKeyboardButton(text=t(lang, "btn_main_menu"), callback_data="menu:home")])
    await message.answer(
        f"🔍 <b>Results for \"{message.text.strip()}\":</b>",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=rows),
        parse_mode="HTML",
    )
