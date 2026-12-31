import json
from datetime import datetime
import aiosqlite
from config import DB_PATH


async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                username TEXT,
                full_name TEXT,
                language TEXT DEFAULT 'uz',
                currency TEXT DEFAULT 'USD',
                created_at TEXT
            )
        """)
        await db.execute("""
            CREATE TABLE IF NOT EXISTS current_builds (
                user_id INTEGER,
                category TEXT,
                component_id TEXT,
                PRIMARY KEY (user_id, category)
            )
        """)
        await db.execute("""
            CREATE TABLE IF NOT EXISTS saved_builds (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                name TEXT,
                components_json TEXT,
                total_usd REAL,
                created_at TEXT
            )
        """)
        await db.execute("""
            CREATE TABLE IF NOT EXISTS favorites (
                user_id INTEGER,
                component_id TEXT,
                PRIMARY KEY (user_id, component_id)
            )
        """)
        await db.execute("""
            CREATE TABLE IF NOT EXISTS image_cache (
                file_key TEXT PRIMARY KEY,
                telegram_file_id TEXT
            )
        """)
        await db.commit()


async def ensure_user(user_id: int, username: str | None, full_name: str) -> dict:
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        cur = await db.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))
        row = await cur.fetchone()
        if row:
            await db.execute(
                "UPDATE users SET username = ?, full_name = ? WHERE user_id = ?",
                (username, full_name, user_id),
            )
            await db.commit()
            return dict(row)
        now = datetime.now().strftime("%Y-%m-%d %H:%M")
        await db.execute(
            "INSERT INTO users (user_id, username, full_name, language, currency, created_at) VALUES (?, ?, ?, 'uz', 'USD', ?)",
            (user_id, username, full_name, now),
        )
        await db.commit()
        return {
            "user_id": user_id,
            "username": username,
            "full_name": full_name,
            "language": "uz",
            "currency": "USD",
            "created_at": now,
        }


async def get_user(user_id: int) -> dict:
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        cur = await db.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))
        row = await cur.fetchone()
        if row:
            return dict(row)
        return {"user_id": user_id, "language": "uz", "currency": "USD", "full_name": "User"}


async def set_user_language(user_id: int, lang: str):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("UPDATE users SET language = ? WHERE user_id = ?", (lang, user_id))
        await db.commit()


async def set_user_currency(user_id: int, currency: str):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("UPDATE users SET currency = ? WHERE user_id = ?", (currency, user_id))
        await db.commit()


async def get_current_build(user_id: int) -> dict[str, str]:
    async with aiosqlite.connect(DB_PATH) as db:
        cur = await db.execute(
            "SELECT category, component_id FROM current_builds WHERE user_id = ?", (user_id,)
        )
        rows = await cur.fetchall()
        return {r[0]: r[1] for r in rows}


async def set_build_component(user_id: int, category: str, component_id: str):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "INSERT OR REPLACE INTO current_builds (user_id, category, component_id) VALUES (?, ?, ?)",
            (user_id, category, component_id),
        )
        await db.commit()


async def load_build_dict(user_id: int, components: dict[str, str]):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("DELETE FROM current_builds WHERE user_id = ?", (user_id,))
        for cat, comp_id in components.items():
            await db.execute(
                "INSERT INTO current_builds (user_id, category, component_id) VALUES (?, ?, ?)",
                (user_id, cat, comp_id),
            )
        await db.commit()


async def clear_current_build(user_id: int):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("DELETE FROM current_builds WHERE user_id = ?", (user_id,))
        await db.commit()


async def save_build(user_id: int, name: str, components: dict[str, str], total_usd: float) -> int:
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    async with aiosqlite.connect(DB_PATH) as db:
        cur = await db.execute(
            "INSERT INTO saved_builds (user_id, name, components_json, total_usd, created_at) VALUES (?, ?, ?, ?, ?)",
            (user_id, name, json.dumps(components), total_usd, now),
        )
        await db.commit()
        return cur.lastrowid


async def get_saved_builds(user_id: int) -> list[dict]:
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        cur = await db.execute(
            "SELECT * FROM saved_builds WHERE user_id = ? ORDER BY id DESC", (user_id,)
        )
        rows = await cur.fetchall()
        result = []
        for r in rows:
            d = dict(r)
            d["components"] = json.loads(d["components_json"])
            result.append(d)
        return result


async def get_saved_build_by_id(build_id: int, user_id: int) -> dict | None:
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        cur = await db.execute(
            "SELECT * FROM saved_builds WHERE id = ? AND user_id = ?", (build_id, user_id)
        )
        row = await cur.fetchone()
        if not row:
            return None
        d = dict(row)
        d["components"] = json.loads(d["components_json"])
        return d


async def delete_saved_build(build_id: int, user_id: int):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "DELETE FROM saved_builds WHERE id = ? AND user_id = ?", (build_id, user_id)
        )
        await db.commit()


async def toggle_favorite(user_id: int, component_id: str) -> bool:
    async with aiosqlite.connect(DB_PATH) as db:
        cur = await db.execute(
            "SELECT 1 FROM favorites WHERE user_id = ? AND component_id = ?",
            (user_id, component_id),
        )
        exists = await cur.fetchone()
        if exists:
            await db.execute(
                "DELETE FROM favorites WHERE user_id = ? AND component_id = ?",
                (user_id, component_id),
            )
            await db.commit()
            return False
        await db.execute(
            "INSERT INTO favorites (user_id, component_id) VALUES (?, ?)",
            (user_id, component_id),
        )
        await db.commit()
        return True


async def is_favorite(user_id: int, component_id: str) -> bool:
    async with aiosqlite.connect(DB_PATH) as db:
        cur = await db.execute(
            "SELECT 1 FROM favorites WHERE user_id = ? AND component_id = ?",
            (user_id, component_id),
        )
        return (await cur.fetchone()) is not None


async def get_favorites(user_id: int) -> list[str]:
    async with aiosqlite.connect(DB_PATH) as db:
        cur = await db.execute(
            "SELECT component_id FROM favorites WHERE user_id = ?", (user_id,)
        )
        rows = await cur.fetchall()
        return [r[0] for r in rows]


async def get_cached_file_id(file_key: str) -> str | None:
    async with aiosqlite.connect(DB_PATH) as db:
        cur = await db.execute(
            "SELECT telegram_file_id FROM image_cache WHERE file_key = ?", (file_key,)
        )
        row = await cur.fetchone()
        return row[0] if row else None


async def set_cached_file_id(file_key: str, file_id: str):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "INSERT OR REPLACE INTO image_cache (file_key, telegram_file_id) VALUES (?, ?)",
            (file_key, file_id),
        )
        await db.commit()
