import asyncio
import logging
import re
from aiohttp import web

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.types import MenuButtonWebApp, WebAppInfo

import config
from database.db import init_db
from utils.image_gen import ensure_all_component_images
from webapp.server import create_webapp
from handlers import start, builder, presets, profile, settings, tools


async def _drain_stream(stream: asyncio.StreamReader):
    try:
        while True:
            line = await stream.readline()
            if not line:
                break
    except Exception:
        pass


async def start_ssh_tunnel(port: int, logger: logging.Logger) -> tuple[str | None, asyncio.subprocess.Process | None]:
    """Start an automatic HTTPS tunnel via localhost.run using built-in Windows ssh.exe."""
    try:
        proc = await asyncio.create_subprocess_exec(
            "ssh",
            "-T",
            "-o", "BatchMode=yes",
            "-o", "StrictHostKeyChecking=no",
            "-o", "ServerAliveInterval=30",
            "-o", "ServerAliveCountMax=3",
            "-R", f"80:127.0.0.1:{port}",
            "nokey@localhost.run",
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.STDOUT,
        )
        url_pattern = re.compile(r"(https://[a-zA-Z0-9.-]+\.lhr\.life)")
        deadline = asyncio.get_running_loop().time() + 25.0
        while asyncio.get_running_loop().time() < deadline:
            if proc.stdout is None:
                break
            remaining = max(0.5, deadline - asyncio.get_running_loop().time())
            try:
                line = await asyncio.wait_for(proc.stdout.readline(), timeout=min(1.0, remaining))
            except asyncio.TimeoutError:
                if proc.returncode is not None:
                    break
                continue
            if not line:
                break
            decoded = line.decode("utf-8", errors="ignore")
            m = url_pattern.search(decoded)
            if m:
                asyncio.create_task(_drain_stream(proc.stdout))
                return m.group(1), proc
        proc.terminate()
    except Exception as exc:
        logger.warning("Auto-tunnel failed (%s). Set WEBAPP_URL in .env manually.", exc)
    return None, None


async def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )
    logger = logging.getLogger("pc_builder_bot")

    logger.info("Initializing database...")
    await init_db()

    logger.info("Generating studio hardware images...")
    ensure_all_component_images(force=False)

    bot = Bot(
        token=config.BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )

    webapp = create_webapp(bot)
    runner = web.AppRunner(webapp)
    await runner.setup()
    actual_port = config.WEBAPP_PORT
    for p in range(config.WEBAPP_PORT, config.WEBAPP_PORT + 15):
        try:
            site = web.TCPSite(runner, "127.0.0.1", p)
            await site.start()
            actual_port = p
            break
        except OSError:
            continue
    logger.info("Mini App server running on http://127.0.0.1:%s", actual_port)

    tunnel_proc = None
    if not config.WEBAPP_URL:
        logger.info("Starting automatic HTTPS tunnel for Telegram Mini App...")
        tunnel_url, tunnel_proc = await start_ssh_tunnel(actual_port, logger)
        if tunnel_url:
            config.WEBAPP_URL = tunnel_url
            logger.info("Mini App HTTPS URL ready: %s", tunnel_url)
        else:
            logger.warning("Could not establish auto-tunnel. Add WEBAPP_URL=https://... to .env")

    if config.WEBAPP_URL.startswith("https://"):
        try:
            await bot.set_chat_menu_button(
                menu_button=MenuButtonWebApp(
                    text="🚀 Ilovani ochish",
                    web_app=WebAppInfo(url=config.WEBAPP_URL),
                )
            )
        except Exception as exc:
            logger.warning("Menu button setup skipped: %s", exc)

    dp = Dispatcher()
    dp.include_router(start.router)
    dp.include_router(builder.router)
    dp.include_router(presets.router)
    dp.include_router(profile.router)
    dp.include_router(settings.router)
    dp.include_router(tools.router)

    logger.info("Bot started! Polling...")
    await bot.delete_webhook(drop_pending_updates=True)
    try:
        await dp.start_polling(bot)
    finally:
        if tunnel_proc:
            tunnel_proc.terminate()
        await runner.cleanup()


if __name__ == "__main__":
    asyncio.run(main())
