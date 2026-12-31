from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from data.components import CATEGORIES, COMPONENTS_BY_ID
from data.currencies import CURRENCIES, format_price
from data.presets import PRESETS
from locales.translations import LANGUAGES, t


def main_menu_kb(lang: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=t(lang, "btn_builder"), callback_data="menu:builder")],
        [
            InlineKeyboardButton(text=t(lang, "btn_presets"), callback_data="menu:presets"),
            InlineKeyboardButton(text=t(lang, "btn_smart_budget"), callback_data="menu:budget"),
        ],
        [
            InlineKeyboardButton(text=t(lang, "btn_search"), callback_data="menu:search"),
            InlineKeyboardButton(text=t(lang, "btn_profile"), callback_data="menu:profile"),
        ],
        [InlineKeyboardButton(text=t(lang, "btn_settings"), callback_data="menu:settings")],
    ])


def builder_kb(lang: str, currency: str, build: dict[str, str]) -> InlineKeyboardMarkup:
    rows = []
    for cat in CATEGORIES:
        cid = cat["id"]
        emoji = cat["emoji"]
        cat_name = t(lang, f"cat_{cid}")
        selected_id = build.get(cid)
        if selected_id and selected_id in COMPONENTS_BY_ID:
            comp = COMPONENTS_BY_ID[selected_id]
            short_name = comp["name"][:22] + ("…" if len(comp["name"]) > 22 else "")
            price = format_price(comp["price_usd"], currency)
            label = f"{emoji} {short_name} ({price})"
        else:
            req = " *" if cat["required"] else ""
            label = f"{emoji} ➕ {cat_name}{req}"
        rows.append([InlineKeyboardButton(text=label, callback_data=f"cat:{cid}")])

    if build:
        rows.append([
            InlineKeyboardButton(text=t(lang, "btn_receipt"), callback_data="build:receipt"),
            InlineKeyboardButton(text=t(lang, "btn_fps_check"), callback_data="build:fps"),
        ])
        rows.append([
            InlineKeyboardButton(text=t(lang, "btn_save_build"), callback_data="build:save"),
            InlineKeyboardButton(text=t(lang, "btn_clear_build"), callback_data="build:clear"),
        ])
    rows.append([InlineKeyboardButton(text=t(lang, "btn_main_menu"), callback_data="menu:home")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def category_items_kb(
    lang: str, currency: str, category: str, items: list[dict], selected_id: str | None
) -> InlineKeyboardMarkup:
    rows = []
    for idx, comp in enumerate(items):
        mark = "✅ " if comp["id"] == selected_id else ""
        price = format_price(comp["price_usd"], currency)
        rows.append([
            InlineKeyboardButton(
                text=f"{mark}{comp['name']} — {price}",
                callback_data=f"item:{comp['id']}:{idx}",
            )
        ])
    rows.append([InlineKeyboardButton(text=t(lang, "btn_back"), callback_data="menu:builder")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def component_detail_kb(
    lang: str,
    comp: dict,
    is_selected: bool,
    is_fav: bool,
    prev_id: str | None = None,
    next_id: str | None = None,
) -> InlineKeyboardMarkup:
    cat = comp["category"]
    add_text = t(lang, "btn_in_build") if is_selected else t(lang, "btn_add_to_build")
    fav_text = t(lang, "btn_unfav") if is_fav else t(lang, "btn_fav")

    rows = [
        [InlineKeyboardButton(text=add_text, callback_data=f"select:{comp['id']}")],
        [InlineKeyboardButton(text=fav_text, callback_data=f"fav:{comp['id']}")],
    ]
    nav = []
    if prev_id:
        nav.append(InlineKeyboardButton(text="◀️ Prev", callback_data=f"item:{prev_id}:0"))
    if next_id:
        nav.append(InlineKeyboardButton(text="Next ▶️", callback_data=f"item:{next_id}:0"))
    if nav:
        rows.append(nav)

    rows.append([
        InlineKeyboardButton(text=t(lang, "btn_back"), callback_data=f"cat:{cat}"),
        InlineKeyboardButton(text="🛠️ Builder", callback_data="menu:builder"),
    ])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def presets_kb(lang: str, currency: str) -> InlineKeyboardMarkup:
    rows = []
    for p in PRESETS:
        total_usd = sum(COMPONENTS_BY_ID[cid]["price_usd"] for cid in p["components"].values())
        price = format_price(total_usd, currency)
        rows.append([
            InlineKeyboardButton(
                text=f"{p['emoji']} {p['name']} — {price}",
                callback_data=f"preset:{p['id']}",
            )
        ])
    rows.append([InlineKeyboardButton(text=t(lang, "btn_main_menu"), callback_data="menu:home")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def preset_detail_kb(lang: str, preset_id: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=t(lang, "btn_load_preset"), callback_data=f"load_preset:{preset_id}")],
        [InlineKeyboardButton(text=t(lang, "btn_back"), callback_data="menu:presets")],
    ])


def profile_kb(lang: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text=t(lang, "btn_my_builds"), callback_data="profile:builds"),
            InlineKeyboardButton(text=t(lang, "btn_my_favs"), callback_data="profile:favs"),
        ],
        [InlineKeyboardButton(text=t(lang, "btn_settings"), callback_data="menu:settings")],
        [InlineKeyboardButton(text=t(lang, "btn_main_menu"), callback_data="menu:home")],
    ])


def settings_kb(lang: str, curr: str) -> InlineKeyboardMarkup:
    lang_label = f"{LANGUAGES[lang]['flag']} {LANGUAGES[lang]['name']}"
    curr_label = f"{CURRENCIES[curr]['flag']} {curr}"
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=t(lang, "btn_change_lang", lang=lang_label), callback_data="settings:lang")],
        [InlineKeyboardButton(text=t(lang, "btn_change_curr", curr=curr_label), callback_data="settings:curr")],
        [InlineKeyboardButton(text=t(lang, "btn_main_menu"), callback_data="menu:home")],
    ])


def languages_kb(current_lang: str) -> InlineKeyboardMarkup:
    rows = []
    row = []
    for code, info in LANGUAGES.items():
        mark = "✅ " if code == current_lang else ""
        row.append(
            InlineKeyboardButton(
                text=f"{mark}{info['flag']} {info['name']}",
                callback_data=f"set_lang:{code}",
            )
        )
        if len(row) == 3:
            rows.append(row)
            row = []
    if row:
        rows.append(row)
    rows.append([InlineKeyboardButton(text=t(current_lang, "btn_back"), callback_data="menu:settings")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def currencies_kb(lang: str, current_curr: str) -> InlineKeyboardMarkup:
    rows = []
    row = []
    for code, info in CURRENCIES.items():
        mark = "✅ " if code == current_curr else ""
        row.append(
            InlineKeyboardButton(
                text=f"{mark}{info['flag']} {code} ({info['symbol']})",
                callback_data=f"set_curr:{code}",
            )
        )
        if len(row) == 2:
            rows.append(row)
            row = []
    if row:
        rows.append(row)
    rows.append([InlineKeyboardButton(text=t(lang, "btn_back"), callback_data="menu:settings")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def budget_quick_kb(lang: str, currency: str) -> InlineKeyboardMarkup:
    usd_tiers = [500, 800, 1200, 2000, 3500]
    rows = []
    row = []
    for usd in usd_tiers:
        row.append(
            InlineKeyboardButton(
                text=f"💵 {format_price(usd, currency)}",
                callback_data=f"budget_usd:{usd}",
            )
        )
        if len(row) == 2:
            rows.append(row)
            row = []
    if row:
        rows.append(row)
    rows.append([InlineKeyboardButton(text=t(lang, "btn_main_menu"), callback_data="menu:home")])
    return InlineKeyboardMarkup(inline_keyboard=rows)
