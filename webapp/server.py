from aiohttp import web
from aiogram import Bot
from aiogram.types import FSInputFile

from config import BASE_DIR, IMAGES_DIR
from data.components import COMPONENTS, CATEGORIES
from data.currencies import CURRENCIES, format_price
from data.presets import PRESETS
from database.db import (
    ensure_user,
    get_user,
    get_current_build,
    set_build_component,
    load_build_dict,
    clear_current_build,
    save_build,
    get_saved_builds,
    delete_saved_build,
    get_favorites,
    toggle_favorite,
    set_user_language,
    set_user_currency,
)
from locales.translations import LANGUAGES
from utils.compatibility import analyze_build
from utils.image_gen import generate_build_receipt

STATIC_DIR = BASE_DIR / "webapp" / "static"


def create_webapp(bot: Bot) -> web.Application:
    app = web.Application()

    async def index(request: web.Request):
        return web.FileResponse(STATIC_DIR / "index.html")

    async def api_init(request: web.Request):
        user_id = int(request.query.get("user_id", "0"))
        name = request.query.get("name", "Guest")
        username = request.query.get("username") or None
        if user_id:
            user = await ensure_user(user_id, username, name)
            build = await get_current_build(user_id)
            saved = await get_saved_builds(user_id)
            favs = await get_favorites(user_id)
        else:
            user = {"user_id": 0, "full_name": name, "language": "uz", "currency": "USD"}
            build = {}
            saved = []
            favs = []

        me = await bot.get_me()
        return web.json_response({
            "bot": {"name": me.first_name, "username": me.username or "PC_yasash_bot"},
            "user": user,
            "build": build,
            "saved_builds": saved,
            "favorites": favs,
            "components": COMPONENTS,
            "categories": CATEGORIES,
            "presets": PRESETS,
            "languages": LANGUAGES,
            "currencies": CURRENCIES,
        })

    async def api_build_select(request: web.Request):
        data = await request.json()
        user_id = int(data["user_id"])
        if user_id:
            await set_build_component(user_id, data["category"], data["component_id"])
        return web.json_response({"ok": True})

    async def api_build_load(request: web.Request):
        data = await request.json()
        user_id = int(data["user_id"])
        if user_id:
            await load_build_dict(user_id, data["components"])
        return web.json_response({"ok": True})

    async def api_build_clear(request: web.Request):
        data = await request.json()
        user_id = int(data["user_id"])
        if user_id:
            await clear_current_build(user_id)
        return web.json_response({"ok": True})

    async def api_build_save(request: web.Request):
        data = await request.json()
        user_id = int(data["user_id"])
        if not user_id:
            return web.json_response({"ok": False})
        build_id = await save_build(
            user_id,
            data["name"][:50],
            data["components"],
            float(data["total_usd"]),
        )
        saved = await get_saved_builds(user_id)
        return web.json_response({"ok": True, "id": build_id, "saved_builds": saved})

    async def api_build_delete(request: web.Request):
        data = await request.json()
        user_id = int(data["user_id"])
        if user_id:
            await delete_saved_build(int(data["build_id"]), user_id)
        saved = await get_saved_builds(user_id) if user_id else []
        return web.json_response({"ok": True, "saved_builds": saved})

    async def api_fav_toggle(request: web.Request):
        data = await request.json()
        user_id = int(data["user_id"])
        comp_id = data["component_id"]
        is_fav = False
        if user_id:
            is_fav = await toggle_favorite(user_id, comp_id)
        return web.json_response({"ok": True, "is_fav": is_fav})

    async def api_settings(request: web.Request):
        data = await request.json()
        user_id = int(data["user_id"])
        if user_id:
            if "language" in data and data["language"] in LANGUAGES:
                await set_user_language(user_id, data["language"])
            if "currency" in data and data["currency"] in CURRENCIES:
                await set_user_currency(user_id, data["currency"])
        return web.json_response({"ok": True})

    async def api_send_receipt(request: web.Request):
        data = await request.json()
        user_id = int(data["user_id"])
        if not user_id:
            return web.json_response({"ok": False, "error": "Open inside Telegram"})
        user = await get_user(user_id)
        curr = user["currency"]
        build = await get_current_build(user_id)
        if not build:
            return web.json_response({"ok": False, "error": "Empty build"})
        analysis = analyze_build(build)
        receipt_path = generate_build_receipt(user_id, analysis, curr)
        await bot.send_photo(
            chat_id=user_id,
            photo=FSInputFile(receipt_path),
            caption=f"🧾 <b>PC Build Spec Sheet</b>\n💰 Total: <b>{format_price(analysis['total_usd'], curr)}</b>",
            parse_mode="HTML",
        )
        return web.json_response({"ok": True})

    app.router.add_get("/", index)
    app.router.add_get("/api/init", api_init)
    app.router.add_post("/api/build/select", api_build_select)
    app.router.add_post("/api/build/load", api_build_load)
    app.router.add_post("/api/build/clear", api_build_clear)
    app.router.add_post("/api/build/save", api_build_save)
    app.router.add_post("/api/build/delete", api_build_delete)
    app.router.add_post("/api/fav/toggle", api_fav_toggle)
    app.router.add_post("/api/settings", api_settings)
    app.router.add_post("/api/build/send_receipt", api_send_receipt)
    app.router.add_static("/static", STATIC_DIR)
    app.router.add_static("/images", IMAGES_DIR)
    return app
