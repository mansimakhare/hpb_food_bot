import asyncio
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.client.default import DefaultBotProperties

# ====== IMPORTANT ======
# On hosting, we will set BOT_TOKEN as an environment variable.
BOT_TOKEN = os.getenv("BOT_TOKEN")
if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN is not set. Please configure it in environment variables.")
# =======================

dp = Dispatcher()


def main_menu_keyboard():
    """
    Main menu buttons – we will customize these later for your real bot.
    """
    kb = InlineKeyboardBuilder()
    kb.button(text="Fast Food Deals", callback_data="cat_fast_food")
    kb.button(text="Meal Kits", callback_data="cat_meal_kits")
    kb.button(text="Delivery / Pickup", callback_data="cat_delivery")
    kb.button(text="Help / Support", callback_data="cat_support")

    # layout: two buttons per row, then adjust as needed
    kb.adjust(2, 2, 1)
    return kb.as_markup()


@dp.message(CommandStart())
async def cmd_start(message: Message):
    announcements_link = "https://t.me/HPBAnnouncements"     # your announcement channel
    vouchers_link = "https://t.me/HPBVouches"        # your vouchers/proofs channel
    chat_link = "https://t.me/HPBCommunityChat"             # your community chat
    terms_link = "https://example.com/terms"                # your terms (or remove line)

    welcome_text = (
        "🟢 <b>Welcome to Half Price Bites!</b>\n"
"We help you find the best 50% OFF deals for delivery & pickup.\n\n"
        "We'd love to assist you today — what can we get started with?\n\n"
        "🔥 <b>Don’t miss our special deals:</b>\n"
        f"• 📢 Announcements: <a href=\"{announcements_link}\">@HPBAnnouncements</a>\n"
        f"• 🎟 Vouchers / Proofs: <a href=\"{vouchers_link}\">@HPBVouchersProofs</a>\n"
        f"• 💬 Community chat: <a href=\"{chat_link}\">@HPBCommunityChat</a>\n\n"
        "📄 By ordering you agree to our "
        f"<a href=\"{terms_link}\">Terms of Service</a>.\n"
        "👇 Choose an option below to get started:"
    )

    await message.answer(welcome_text, reply_markup=main_menu_keyboard())
@dp.message(Command("menu"))
async def cmd_menu(message: Message):
    await message.answer("Main menu:", reply_markup=main_menu_keyboard())


@dp.message(Command("cancel"))
async def cmd_cancel(message: Message):
    await message.answer("Conversation cancelled. Type /start to begin again.")


@dp.callback_query(F.data == "cat_fast_food")
async def cat_fast_food(callback: CallbackQuery):
    text = (
        "Fast Food Deals (example):\n"
        "- Wingstop\n"
        "- Domino's\n"
        "- Cava\n"
        "- Panda Express\n\n"
        "In the next steps we will turn this into a real flow with orders."
    )
    await callback.message.edit_text(text, reply_markup=main_menu_keyboard())
    await callback.answer()


@dp.callback_query(F.data == "cat_meal_kits")
async def cat_meal_kits(callback: CallbackQuery):
    await callback.message.edit_text(
        "Meal kits section – placeholder for now.",
        reply_markup=main_menu_keyboard(),
    )
    await callback.answer()


@dp.callback_query(F.data == "cat_groceries")
async def cat_groceries(callback: CallbackQuery):
    await callback.message.edit_text(
        "Groceries section – placeholder for now.",
        reply_markup=main_menu_keyboard(),
    )
    await callback.answer()


@dp.callback_query(F.data == "cat_delivery")
async def cat_delivery(callback: CallbackQuery):
    await callback.message.edit_text(
        "Here we will later ask: Delivery or Pickup, date, time, etc.",
        reply_markup=main_menu_keyboard(),
    )
    await callback.answer()


@dp.callback_query(F.data == "cat_support")
async def cat_support(callback: CallbackQuery):
    await callback.message.edit_text(
        "Support information – placeholder for now.\n"
        "Later we can add buttons to contact admin or open a ticket.",
        reply_markup=main_menu_keyboard(),
    )
    await callback.answer()


async def main():
    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode="HTML"),
    )
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())