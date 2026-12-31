from aiogram.types import Message, FSInputFile
from config import IMAGES_DIR
from database.db import get_cached_file_id, set_cached_file_id
from data.components import COMPONENTS_BY_ID
from utils.image_gen import generate_component_image


async def send_component_photo(
    message: Message,
    component_id: str,
    caption: str,
    reply_markup=None,
):
    """Send a component photo with Telegram file_id caching for instant delivery."""
    comp = COMPONENTS_BY_ID[component_id]
    img_path = IMAGES_DIR / f"{component_id}.png"
    if not img_path.exists():
        generate_component_image(comp)

    cached_id = await get_cached_file_id(component_id)
    if cached_id:
        try:
            return await message.answer_photo(
                photo=cached_id,
                caption=caption,
                reply_markup=reply_markup,
                parse_mode="HTML",
            )
        except Exception:
            pass

    sent = await message.answer_photo(
        photo=FSInputFile(img_path),
        caption=caption,
        reply_markup=reply_markup,
        parse_mode="HTML",
    )
    if sent.photo:
        await set_cached_file_id(component_id, sent.photo[-1].file_id)
    return sent
