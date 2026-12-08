# -*- coding: utf-8 -*-
# =====================================================================
#  ⛏️ АНИМЕ-ШАХТЫ — ПОЛНЫЙ СПИСОК ФИЧ (бот + веб-панель)
# =====================================================================
#  ИГРОВОЕ ЯДРО:
#   • Копка руды — 8 видов руды (камень…мифрил), шанс редкой растёт от
#     кирки, уровня и зелья удачи. Копать можно без ограничений.
#     Энергия (⚡) — только для походов и башни: +1 каждые 30 мин, макс 10.
#   • Локации шахт — 6 шт., открываются по уровню, множитель добычи ×1…×4.
#   • Кирки — 8 шт. от деревянной до ЛЕГЕНДАРНОЙ (сила 0…15000).
#   • Персонажи — 24 аниме-персонажа + старая коллекция, 6 редкостей,
#     шанс встретить при копке ~3%, бонус к добыче до +100%.
#   • Бонус каждые 12 ч (5000 монет), ежедневный кейс (13 призов,
#     включая джекпот-скидку 50%, персонажа и скип времени).
#   • Рулетка с 20 уровня: ставки, x3 и джекпот, кулдаун 30 сек.
#   • Ежедневные задания — 5 целей в день, награда за выполнение всех.
#   • Топ игроков: богатейшие и по уровню (с аватарками).
#  ЭКОНОМИКА И СОЦИАЛ:
#   • Магазин: скидка +1% за каждую покупку (до 15%), возврат покупки
#     в течение 15 минут, история покупок (/история).
#   • Перевод монет игроку по ID.
#   • Промокоды: монеты / опыт / руда (админ генерит в админ-панели).
#   • Скидки, растущие с покупками, и джекпот-скидка 50% на 24 часа.
#  ПРОГРЕСС И АВТОМАТИЗАЦИЯ:
#   • Автосборщик: шахта копает сама раз в 3 ч, уровни 1…1000
#     (ур. N фармит как 5×N минут ручной копки).
#   • Экспедиции: отправляй отряд персонажей (2+) на лёгкий/средний/
#     сложный поход — добыча копится в реальном времени, но отряд
#     устаёт (🥵) и ест (🍲); провал = только 25% добычи.
#   • Скип времени: мгновенно завершает экспедицию или заряжает
#     автосборщик. Покупается в магазине, падает из кейса и бонуса.
#  НОВОЕ (банковское дело и подземные сюрпризы):
#   • 🏦 Банк: вклад под 2% в час, проценты капают даже офлайн
#     (потолок 24 ч = +48%). Взнос 10/25/50% или весь баланс.
#   • 💥 Обвал шахты: малый шанс за копку (базово 0,5%, растёт в
#     глубоких шахтах, потолок 3%) — теряется рюкзак и монеты из
#     кармана. ВКЛАД В БАНКЕ ОСТАЁТСЯ ЦЕЛЫМ!
#   • ✨ Сокровищницы: шанс 1,2% за копку — малая (~800 монет),
#     большая (~5000) и ЛЕГЕНДАРНАЯ (~25000), внутри руда и с шансом
#     35% бесплатное зелье. Награды растут с уровнем и локацией.
#   • 🧪 Зелья (12 видов): монеты / опыт / руда / удача, множители
#     ×2, ×5 и ×10, действуют 15–20 минут, покупаются в один тап.
#  ЭНДГЕЙМ v3 (эндгейм-контент для прокачки):
#   • 🐉 Мировой босс: один на всю игру, 6 этапов с растущим HP (×1,6
#     за этап). Атака раз в 2 мин, урон = кирка × уровень × артефакты ×
#     питомцы. Победа: топ-3 по урону делят 65% фонда (50/30/20%),
#     остальные участники — долю. Потом 30 мин тишины и новый босс.
#     Топ урона виден всем: /босс.
#   • 🔨 Кузница: 12 артефактов (💍…🌟) из мифрила, алмазов и рубинов
#     + монеты. Постоянные пассивы: до +30% к монетам, добыче, опыту,
#     удаче и урону по боссу. Бонусы складываются с зельями и
#     персонажами.
#   • 🐾 Питомцы: 8 зверей из яйца за 50 000 монет (хомяк и черепаха
#     частые, дракончик и небесный змей — редкие). Кормление качает
#     до ур. 20, бонус растёт с уровнем. Работают все одновременно.
#   • 🗼 Башня глубин: бесконечные этажи (сила ×1,35 за этаж). Шанс
#     победы зависит от твоей силы. Победа: монеты, опыт, шанс 35%
#     на редкую руду. Провал = минус 2 этажа. Цена: 1 энергия + кулдаун
#     10 мин.
#   • 🏆 Достижения: 17 штук от «Первой тысячи» до «Грозы владык»
#     (1 000 000 урона боссам). Проверяются автоматически.
#   • 🔥 Ежедневный стрик: награда растёт с серией (до 8000 монет),
#     пропуск дня сжигает серию.
#   • Пассивы эндгейма влияют на копку, продажу и урон; блок эндгейма
#     есть в профиле. Веб-вкладки: Босс, Кузня, Питомцы, Башня.
#  ИНТЕРФЕЙС:
#   • Бот: reply-клавиатуры, слэш-команды на русском, справка /команды,
#     картинки из папки images/ (персонажи, шахты, джекпот и т.д.).
#   • Веб-панель (15 вкладок): Добыча, Рюкзак, Шахты, Магазин, Банк,
#     Зелья, Поход, Авто, Задания, Топ, Профиль — всё то же, что в боте:
#     копка с обвалами и сокровищницами, банк, зелья, экспедиции,
#     скип времени, рулетка, кейс, промокод, перевод монет.
#   • Вход по коду из бота или автоматом через Telegram Mini App.
#   • Админ-панель /admin и админ-команды: статистика, выдача монет,
#     генерация промокодов, рассылка, настройка шансов (/set_config).
# =====================================================================

import asyncio
import os
import random
import secrets
import sqlite3
import threading
from datetime import datetime, timedelta

from aiohttp import web as aio_web
from aiogram import Bot, Dispatcher, F
from aiogram.dispatcher.event.bases import SkipHandler
from aiogram.filters import Command
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo, CallbackQuery, FSInputFile
import hashlib
import hmac
import json
from urllib.parse import parse_qsl

# --- АВТОСБОРЩИК ---
HARVESTER_COOLDOWN_HOURS = 3     # сбор доступен раз в 3 часа
HARVESTER_MAX_LEVEL = 1000         # максимальный уровень сборщика
HARVESTER_MINUTES_PER_LEVEL = 5  # ур. N = фарм как за 5*N минут ручной копки
HARVESTER_BASE_PRICE = 25000000

def auto_next_price(lvl):
    """Цена апгрейда на уровень lvl (линейно): base * lvl."""
    return HARVESTER_BASE_PRICE * lvl

def harvester_price(lvl):
    """Цена покупки/апгрейда сборщика до уровня lvl (бот и веб считают одинаково)."""
    return HARVESTER_BASE_PRICE * lvl

def harvester_minutes(lvl):
    return HARVESTER_MINUTES_PER_LEVEL * lvl

# --- СКИП ВРЕМЕНИ ---
TIME_SKIP_PRICE = 1500000000

# --- ЭКСПЕДИЦИИ ---
RARITY_ORDER = ["обычный", "редкий", "эпический", "легендарный", "мифический", "уникальный"]
RARITY_POWER = {"обычный": 1, "редкий": 2, "эпический": 3.5, "легендарный": 6,
                "мифический": 10, "уникальный": 14}
RARITY_CONVERT = {"обычный": 300, "редкий": 1000, "эпический": 3000,
                  "легендарный": 8000, "мифический": 20000, "уникальный": 40000}
EXP_TIERS = {
    "easy":   {"name": "🌿 Лёгкая",  "rar": 0, "level": 1,  "mult": 1.0, "energy": 1,
               "fatigue_per_hour": 10, "food_per_hour": 8},
    "medium": {"name": "⚔️ Средняя", "rar": 1, "level": 15, "mult": 2.2, "energy": 2,
               "fatigue_per_hour": 14, "food_per_hour": 10},
    "hard":   {"name": "🌋 Сложная", "rar": 3, "level": 30, "mult": 4.0, "energy": 3,
               "fatigue_per_hour": 18, "food_per_hour": 12},
}
EXP_FAIL_SHARE = 0.25  # при провале отряд привозит 25% накопленного
EXP_MIN_MINUTES = 30   # раньше этого времени забрать добычу нельзя


# ================= НАСТРОЙКИ =================
TOKEN = os.getenv("BOT_TOKEN", "ВСТАВЬ_ТОКЕН_БОТА_ЗДЕСЬ")
if TOKEN == "ВСТАВЬ_ТОКЕН_БОТА_ЗДЕСЬ":
    raise RuntimeError("Не задан BOT_TOKEN! Установи переменную окружения или впиши токен в кавычки.")

# Ссылка на приложение (App). Если задать PANEL_URL, кнопка "Панель" будет
# открывать панель сразу БЕЗ ввода кода — по личной ссылке.
# Пример: https://твой-апп-адрес
PANEL_URL = os.getenv("PANEL_URL") or os.getenv("APP_URL", "")

ADMIN_IDS = {5636309834}
ADMIN_TOKEN = os.getenv("ADMIN_TOKEN", "minesuper")
BROADCAST_QUEUE = []

bot = Bot(token=TOKEN)
dp = Dispatcher()

# --- Бот отвечает только в личке: в группах молчит ---
from aiogram import BaseMiddleware

class PrivateOnly(BaseMiddleware):
    async def __call__(self, handler, event, data):
        chat = getattr(event, "chat", None)
        if chat is not None and chat.type != "private":
            return
        return await handler(event, data)

dp.message.middleware(PrivateOnly())

MINE_COOLDOWN_SEC = 3
BONUS_AMOUNT = 5000
BONUS_COOLDOWN_HOURS = 12
ROULETTE_COOLDOWN_SEC = 30
ROULETTE_MIN_LEVEL = 20

# --- ЗАРЯДЫ КОПКИ (усталость) ---
MINE_CHARGE_INTERVAL_SEC = 30 * 60   # +1 заряд каждые 30 минут
MINE_MAX_CHARGES = 10                # максимум накопленных зарядов
MINE_START_CHARGES = 5               # стартовое количество у новичка

DISCOUNT_PER_PURCHASE = 1
DISCOUNT_MAX = 15
REFUND_WINDOW_MIN = 15

CASE_COOLDOWN_HOURS = 24
CASE_REWARDS = [
    {"name": "50 монет",    "chance": 2,   "type": "money", "value": 50},
    {"name": "150 монет",   "chance": 16,  "type": "money", "value": 150},
    {"name": "600 монет",   "chance": 19,  "type": "money", "value": 600},
    {"name": "1200 монет",  "chance": 17,  "type": "money", "value": 1200},
    {"name": "5000 монет",  "chance": 10,  "type": "money", "value": 5000},
    {"name": "12000 монет", "chance": 5,   "type": "money", "value": 12000},
    {"name": "40000 монет", "chance": 2,   "type": "money", "value": 40000},
    {"name": "200 опыта",   "chance": 6.5, "type": "xp",    "value": 200},
    {"name": "500 опыта",   "chance": 4,   "type": "xp",    "value": 500},
    {"name": "💥 ДЖЕКПОТ: скидка 50% на следующую покупку!", "chance": 1.5, "type": "jackpot", "value": 50},
    {"name": "🎁 Пачка редкой руды", "chance": 6.5, "type": "ore", "value": 1},
    {"name": "🌟 ПЕРСОНАЖ!",          "chance": 0.5, "type": "char", "value": 1},
    {"name": "⏩ Скип времени",        "chance": 4,   "type": "skip", "value": 1},
    {"name": "🧱 3 обычных материала", "chance": 5,   "type": "mat_common", "value": 3},
    {"name": "🌀 2 редких материала",  "chance": 2,   "type": "mat_rare",   "value": 2},
]
JACKPOT_DISCOUNT = 50
JACKPOT_VALID_HOURS = 24

ORES = {
    "stone":   {"name": "🪨 Камень",        "price": 200,     "xp": 200},
    "iron":    {"name": "⚪ Железная руда", "price": 800,     "xp": 500},
    "copper":  {"name": "🟤 Медная руда",   "price": 2000,    "xp": 1000},
    "silver":  {"name": "⚪ Серебро",       "price": 5000,    "xp": 2000},
    "gold":    {"name": "🟡 Золотая руда",  "price": 10000, "xp": 5000},
    "ruby":    {"name": "🔴 Рубин",         "price": 20000,   "xp": 7500},
    "diamond": {"name": "💎 Алмаз",         "price": 40000,   "xp": 9800},
    "mithril": {"name": "🔮 Мифрил",        "price": 75000,  "xp": 12000},
}
ORE_KEYS = ["stone", "iron", "copper", "silver", "gold", "ruby", "diamond", "mithril"]

PICKAXES = [
    {"key": "wood",      "name": "🪵 Деревянная",    "power": 0,   "price": 0,         "level": 1},
    {"key": "stone",     "name": "⛏️ Каменная",      "power": 3,   "price": 5000,      "level": 10},
    {"key": "iron",      "name": "⛏️ Железная",      "power": 10,  "price": 250000,    "level": 20},
    {"key": "gold",      "name": "⛏️ Золотая",       "power": 25,  "price": 1000000,   "level": 35},
    {"key": "diamond",   "name": "⛏️ Алмазная",      "power": 50,  "price": 5000000,   "level": 50},
    {"key": "mithril",   "name": "⛏️ Мифриловая",    "power": 80,  "price": 25000000,  "level": 70},
    {"key": "ruby",      "name": "⛏️ Рубиновая",     "power": 110, "price": 100000000, "level": 90},
    {"key": "legendary", "name": "⛏️ ЛЕГЕНДАРНАЯ",   "power": 15000, "price": 5000000000000, "level": 1000},
]
PICKAXE_BY_KEY = {p["key"]: p for p in PICKAXES}

# ================= ПЕРСОНАЖИ =================
CHARACTERS = [
    {"key": "podrugi", "name": "👧 Подруги",          "bonus": 5,   "chance": 40,   "rar": "обычный"},
    {"key": "kazuya",  "name": "👦 Казуя",            "bonus": 15,  "chance": 30,   "rar": "обычный"},
    {"key": "minu",    "name": "🍇 Мину Минета",      "bonus": 10,  "chance": 25,   "rar": "обычный"},
    {"key": "usopp",   "name": "🎯 Усопп",            "bonus": 8,   "chance": 20,   "rar": "обычный"},
    {"key": "shinji",  "name": "🎧 Синдзи",           "bonus": 7,   "chance": 15,   "rar": "обычный"},
    {"key": "mumen",   "name": "🚴 Мумен Райдер",     "bonus": 20,  "chance": 10,   "rar": "редкий"},
    {"key": "tenten",  "name": "⚔️ Тен Тен",          "bonus": 25,  "chance": 8,    "rar": "редкий"},
    {"key": "buggy",   "name": "🤡 Багги",            "bonus": 28,  "chance": 6,    "rar": "редкий"},
    {"key": "yukiteru","name": "📱 Юкитэру Амано",    "bonus": 30,  "chance": 5,    "rar": "редкий"},
    {"key": "kazuma",  "name": "💧 Кадзума Сато",     "bonus": 35,  "chance": 4,    "rar": "редкий"},
    {"key": "luffy",   "name": "👒 Луффи",            "bonus": 55,  "chance": 2,    "rar": "эпический"},
    {"key": "jinwoo",  "name": "🗡️ Сон Джин Ву",     "bonus": 40,  "chance": 3,    "rar": "эпический"},
    {"key": "king",    "name": "👑 Кинг",             "bonus": 45,  "chance": 2.5,  "rar": "эпический"},
    {"key": "lelouch", "name": "♟️ Лелуш ви Британия","bonus": 75,  "chance": 1,    "rar": "легендарный"},
    {"key": "monoma",  "name": "📝 Нейто Монома",     "bonus": 60,  "chance": 1.5,  "rar": "легендарный"},
    {"key": "reigen",  "name": "🌀 Рейген",           "bonus": 65,  "chance": 1.2,  "rar": "легендарный"},
    {"key": "ichigo",  "name": "🗡️ Ичиго",           "bonus": 85,  "chance": 0.5,  "rar": "мифический"},
    {"key": "kurapika","name": "⛓️ Курапика",         "bonus": 80,  "chance": 0.8,  "rar": "мифический"},
    {"key": "killua",  "name": "⚡ Киллуа",           "bonus": 82,  "chance": 0.6,  "rar": "мифический"},
    {"key": "gojo",    "name": "🕶️ Годжо",           "bonus": 100, "chance": 0.3,  "rar": "мифический"},
    {"key": "adam",    "name": "👊 Адам",             "bonus": 450,  "chance": 0.4,  "rar": "мифический"},
    {"key": "simon",   "name": "⛏️ Симон",            "bonus": 1100, "chance": 0.20,  "rar": "уникальный"},
    {"key": "alucard", "name": "🧛 Алукард",          "bonus": 7500, "chance": 0.015, "rar": "уникальный"},
    {"key": "mob",     "name": "🌫️ Моб",              "bonus": 15000, "chance": 0.0001,  "rar": "уникальный"},
]
CHAR_BY_KEY = {c["key"]: c for c in CHARACTERS}
# Персонажи из старой коллекции: бонус сохраняется, имена показываются как есть
LEGACY_CHARS = {
    "novice":  {"name": "🧒 Новичок",               "bonus": 5,   "rar": "обычный"},
    "miner":   {"name": "👷 Опытный шахтёр",        "bonus": 10,  "rar": "обычный"},
    "digger":  {"name": "🧔 Старательный копатель", "bonus": 15,  "rar": "обычный"},
    "geomant": {"name": "🔮 Геомант",               "bonus": 20,  "rar": "редкий"},
    "golem":   {"name": "🗿 Каменный голем",        "bonus": 30,  "rar": "редкий"},
    "ice":     {"name": "❄️ Ледяная дева",          "bonus": 35,  "rar": "редкий"},
    "dragon":  {"name": "🐉 Огненный дракон",       "bonus": 40,  "rar": "эпический"},
    "phantom": {"name": "👻 Призрак шахты",         "bonus": 45,  "rar": "эпический"},
    "elf":     {"name": "🏹 Эльфийская разведчица", "bonus": 50,  "rar": "эпический"},
    "phoenix": {"name": "🔥 Феникс",                "bonus": 60,  "rar": "легендарный"},
    "titan":   {"name": "🌋 Титан бездны",          "bonus": 80,  "rar": "легендарный"},
    "king":    {"name": "👑 Король горы",           "bonus": 100, "rar": "мифический"},
}
def get_char(key):
    return CHAR_BY_KEY.get(key) or LEGACY_CHARS.get(key)

RARITY_COLORS = {
    "обычный": "#9aa3ad", "редкий": "#4aa3ff", "эпический": "#b46bff",
    "легендарный": "#ffc400", "мифический": "#ff5c5c", "уникальный": "#00e5c0",
}
CHAR_DROP_CHANCE = 0.03  # ~3% шанс встретить персонажа за копку


# ================= ЛОКАЦИИ ШАХТ =================
LOCATIONS = [
    {"key": "mine_1", "name": "🪨 Обычная шахта",      "level": 1,  "mult": 1.0, "desc": "базовая добыча"},
    {"key": "mine_2", "name": "🕳 Глубокая шахта",     "level": 150, "mult": 1.5, "desc": "все руды ×1,5"},
    {"key": "mine_3", "name": "🔥 Огненная пропасть",  "level": 300, "mult": 2.0, "desc": "все руды ×5,0"},
    {"key": "mine_4", "name": "❄️ Ледяные гроты",      "level": 200, "mult": 2.5, "desc": "все руды ×15,5"},
    {"key": "mine_5", "name": "✨ Зачарованные копи",  "level": 5000, "mult": 3.0, "desc": "все руды ×300,0"},
    {"key": "mine_6", "name": "💎 Мифриловые глубины", "level": 8000, "mult": 4.0, "desc": "все руды ×400,0"},
]
LOCATION_BY_KEY = {l["key"]: l for l in LOCATIONS}

# ================= КАРТИНКИ (папка images, раздаются по /img/) =================
IMG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images")
IMG_HOST = (os.getenv("IMG_HOST") or PANEL_URL).rstrip("/")
CHAR_IMG = {c["key"]: f"char_{c['key']}.jpg" for c in CHARACTERS}
# Все картинки, которые бот умеет подхватывать из папки images/:
#   char_<ключ>.jpg / .gif  — портреты персонажей (char_mob.gif и т.д.)
#   mine_1.jpg ... mine_6.jpg — локации шахт (показ при копке и в «Шахты»)
#   jackpot.jpg — крупный выигрыш в рулетке (x3 и джекпот) и джекпот в кейсе
#   banner.jpg — обложка магазина и «Шахт»
#   welcome.jpg — приветствие нового игрока (/start)
#   profile.jpg — профиль
#   bonus.jpg — бонус каждые 12 часов
#   top.jpg — таблица лидеров
#   pick_<ключ>.jpg — покупка кирки (pick_iron.jpg, pick_legendary.jpg ...)
#   transfer.jpg — перевод монет
#   promo.jpg — активация промокода
#   quests.jpg — забрал награду за задания
#   auto_mine.jpg — уведомление автосбора (раз в 3 часа)

def images_on(user_id):
    u = get_user(user_id)
    return bool(u) and u.get("images_on", 1) != 0

IMG_EXTENSIONS = (".gif", ".png", ".jpg", ".jpeg", ".webp")
def find_img_file(name):
    base = name
    if base.lower().endswith(IMG_EXTENSIONS):
        base = base[: base.rfind(".")]
    for ext in IMG_EXTENSIONS:
        p = os.path.join(IMG_DIR, base + ext)
        if os.path.exists(p):
            return base + ext
    return name

def img_url(name):
    real = find_img_file(name)
    return (IMG_HOST + "/img/" + real) if IMG_HOST else None

async def try_send_img(message, name, caption="", reply_markup=None):
    """Шлёт фото/GIF с подписью. Нет картинки/выключено — False, бот шлёт обычный текст."""
    if not images_on(message.from_user.id):
        return False
    url = img_url(name)
    if not url:
        return False
    send_caption = caption if (caption and len(caption) <= 1000) else ""
    try:
        if url.lower().endswith(".gif"):
            if send_caption:
                await message.answer_animation(animation=url, caption=send_caption, reply_markup=reply_markup)
            else:
                await message.answer_animation(animation=url, reply_markup=reply_markup)
                if caption:
                    await message.answer(caption, reply_markup=reply_markup)
            return True
        if send_caption:
            await message.answer_photo(photo=url, caption=send_caption, reply_markup=reply_markup)
        else:
            await message.answer_photo(photo=url, reply_markup=reply_markup)
            if caption:
                await message.answer(caption, reply_markup=reply_markup)
        return True
    except Exception:
        return False

ROULETTE_SECTORS = [
    {"name": "💥 Джекпот x5000!",        "chance": 0.02, "mult": 5000.0},
    {"name": "🔥 Крупный выигрыш x3", "chance": 0.08, "mult": 3.0},
    {"name": "✅ Выигрыш x2",          "chance": 0.28, "mult": 2.0},
    {"name": "❌ Проигрыш",            "chance": 0.62, "mult": 0.0},
]
ROULETTE_MIN_BET = 10
ROULETTE_MAX_BET = 100000000000000000000


def xp_needed_for_next_level(level):
    return level * 150000

# ================= БАЗА ДАННЫХ =================
# ВАЖНО: база хранится в папке data рядом со скриптом — на App эта папка
# не затирается при обновлении/Rebuild, поэтому прогресс игроков НЕ сбрасывается.
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.getenv("DATA_DIR") or os.path.join(SCRIPT_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)
DB_NAME = os.path.join(DATA_DIR, "bot_db.sqlite")
db_lock = threading.Lock()

def get_conn():
    conn = sqlite3.connect(DB_NAME, check_same_thread=False)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA journal_mode=WAL")
    return conn

def init_db():
    with db_lock:
        conn = get_conn()
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                username TEXT,
                balance INTEGER DEFAULT 0,
                xp INTEGER DEFAULT 0,
                level INTEGER DEFAULT 1,
                pickaxe_key TEXT DEFAULT 'wood',
                last_mine_at TEXT,
                last_bonus_at TEXT,
                ore_stone INTEGER DEFAULT 0,
                ore_iron INTEGER DEFAULT 0,
                ore_copper INTEGER DEFAULT 0,
                ore_gold INTEGER DEFAULT 0,
                last_case_at TEXT,
                jackpot_discount INTEGER DEFAULT 0,
                jackpot_until TEXT,
                location_key TEXT DEFAULT 'mine_1'
            )
        """)
        for col, dflt in [
            ("last_bonus_at", None), ("ore_stone", 0), ("ore_iron", 0),
            ("ore_copper", 0), ("ore_gold", 0),
            ("last_case_at", None), ("jackpot_discount", 0), ("jackpot_until", None),
            ("location_key", None),
        ]:
            try:
                if dflt is None:
                    cur.execute(f"ALTER TABLE users ADD COLUMN {col} TEXT")
                else:
                    cur.execute(f"ALTER TABLE users ADD COLUMN {col} INTEGER DEFAULT {dflt}")
            except sqlite3.OperationalError:
                pass
        # Персонажи — заготовка на будущее (выпадение подключим позже)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS characters (
                user_id INTEGER,
                char_key TEXT,
                PRIMARY KEY (user_id, char_key)
            )
        """)
        cur.execute("CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT)")
        cur.execute("CREATE TABLE IF NOT EXISTS prices (ore_key TEXT PRIMARY KEY, price INTEGER)")
        cur.execute("""
            CREATE TABLE IF NOT EXISTS purchase_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                pickaxe_key TEXT,
                price INTEGER,
                refunded INTEGER DEFAULT 0,
                timestamp TEXT
            )
        """)
        try:
            cur.execute("ALTER TABLE purchase_history ADD COLUMN refunded INTEGER DEFAULT 0")
        except sqlite3.OperationalError:
            pass
        cur.execute("CREATE TABLE IF NOT EXISTS promos (code TEXT PRIMARY KEY, amount INTEGER, uses INTEGER)")
        cur.execute("CREATE TABLE IF NOT EXISTS promo_users (user_id INTEGER, code TEXT, PRIMARY KEY (user_id, code))")
        cur.execute("CREATE TABLE IF NOT EXISTS admins (user_id INTEGER PRIMARY KEY)")
        # Промокоды: тип награды (money/xp/руда) + автосбор
        try:
            cur.execute("ALTER TABLE promos ADD COLUMN type TEXT DEFAULT 'money'")
        except sqlite3.OperationalError:
            pass
        try:
            cur.execute("ALTER TABLE users ADD COLUMN auto_level INTEGER DEFAULT 0")
        except sqlite3.OperationalError:
            pass
        try:
            cur.execute("ALTER TABLE users ADD COLUMN auto_last_at TEXT")
        except sqlite3.OperationalError:
            pass
        # Новые поля: скипы времени и активная экспедиция
        for col, typ in [("time_skips", "INTEGER DEFAULT 0"),
                         ("exp_tier", "TEXT"), ("exp_start", "TEXT"),
                         ("mine_block_until", "TEXT"), ("reg_at", "TEXT")]:
            try:
                cur.execute(f"ALTER TABLE users ADD COLUMN {col} {typ}")
            except sqlite3.OperationalError:
                pass
        for col, typ in [("ore_silver", "INTEGER DEFAULT 0"), ("ore_ruby", "INTEGER DEFAULT 0"),
                         ("ore_diamond", "INTEGER DEFAULT 0"), ("ore_mithril", "INTEGER DEFAULT 0"),
                         ("q_date", "TEXT"), ("q_mine", "INTEGER DEFAULT 0"), ("q_sell", "INTEGER DEFAULT 0"),
                         ("q_spin", "INTEGER DEFAULT 0"), ("q_claimed", "INTEGER DEFAULT 0"),
                         ("images_on", "INTEGER DEFAULT 1"),
                         ("mine_charges", "INTEGER"), ("mine_charge_ts", "TEXT"),
                         ("avatar_file_id", "TEXT")]:
            try:
                cur.execute(f"ALTER TABLE users ADD COLUMN {col} {typ}")
            except sqlite3.OperationalError:
                pass

        defaults = {
            "mine_cooldown": str(MINE_COOLDOWN_SEC),
            "bonus_amount": str(BONUS_AMOUNT),
            "bonus_hours": str(BONUS_COOLDOWN_HOURS),
            "case_hours": str(CASE_COOLDOWN_HOURS),
        }
        for k, v in defaults.items():
            cur.execute("INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)", (k, v))
        for k, v in ORES.items():
            cur.execute("INSERT OR IGNORE INTO prices (ore_key, price) VALUES (?, ?)", (k, v["price"]))
        cur.execute("UPDATE prices SET price = 100 WHERE ore_key = 'gold' AND price = 60000")
        conn.commit()
        conn.close()

init_db()

def get_setting(key, default):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT value FROM settings WHERE key = ?", (key,))
    row = cur.fetchone()
    conn.close()
    try:
        return int(row[0])
    except (TypeError, ValueError):
        return default

def get_prices():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT ore_key, price FROM prices")
    result = dict(cur.fetchall())
    conn.close()
    return result

def set_setting(key, value):
    with db_lock:
        conn = get_conn()
        conn.execute("INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)", (key, str(value)))
        conn.commit()
        conn.close()

def set_ore_price(ore_key, price):
    with db_lock:
        conn = get_conn()
        conn.execute("INSERT OR REPLACE INTO prices (ore_key, price) VALUES (?, ?)", (ore_key, price))
        conn.commit()
        conn.close()

def add_purchase(user_id, pickaxe_key, price):
    with db_lock:
        conn = get_conn()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO purchase_history (user_id, pickaxe_key, price, refunded, timestamp) VALUES (?, ?, ?, 0, ?)",
            (user_id, pickaxe_key, price, datetime.now().isoformat())
        )
        purchase_id = cur.lastrowid
        conn.commit()
        conn.close()
        return purchase_id

def get_purchase_history(user_id, limit=10):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "SELECT pickaxe_key, price, refunded, timestamp FROM purchase_history WHERE user_id = ? ORDER BY id DESC LIMIT ?",
        (user_id, limit)
    )
    rows = cur.fetchall()
    conn.close()
    return rows

def get_last_purchase(user_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, pickaxe_key, price, timestamp FROM purchase_history WHERE user_id = ? AND refunded = 0 ORDER BY id DESC LIMIT 1",
        (user_id,)
    )
    row = cur.fetchone()
    conn.close()
    return row

def mark_refunded(purchase_id):
    with db_lock:
        conn = get_conn()
        conn.execute("UPDATE purchase_history SET refunded = 1 WHERE id = ?", (purchase_id,))
        conn.commit()
        conn.close()

def get_user(user_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))
    row = cur.fetchone()
    colnames = [d[0] for d in cur.description] if row else None
    conn.close()
    if row is None:
        return None
    d = dict(zip(colnames, row))
    d.setdefault("last_case_at", None)
    d.setdefault("jackpot_discount", 0)
    d.setdefault("jackpot_until", None)
    d.setdefault("location_key", "mine_1")
    d.setdefault("auto_level", 0)
    d.setdefault("mine_charges", None)
    d.setdefault("mine_charge_ts", None)
    d.setdefault("avatar_file_id", None)
    d.setdefault("time_skips", 0)
    d.setdefault("exp_tier", None)
    d.setdefault("exp_start", None)
    d.setdefault("mine_block_until", None)
    d.setdefault("reg_at", None)

    return d

def create_user(user_id, username):
    with db_lock:
        conn = get_conn()
        conn.execute("INSERT OR IGNORE INTO users (user_id, username) VALUES (?, ?)", (user_id, username))
        conn.commit()
        conn.close()

def update_user(user_id, **kwargs):
    with db_lock:
        fields = ", ".join(f"{k} = ?" for k in kwargs.keys())
        values = list(kwargs.values()) + [user_id]
        conn = get_conn()
        conn.execute(f"UPDATE users SET {fields} WHERE user_id = ?", values)
        conn.commit()
        conn.close()

def eco_mult(user):
    """Множитель наград: (1 + уровень*0.15) * множитель локации."""
    try:
        lvl = int(user.get("level", 1) or 1)
    except Exception:
        lvl = 1
    try:
        loc = LOCATION_BY_KEY.get(user.get("current_location") or "mine_1")
        m = float(loc.get("mult", 1.0)) if loc else 1.0
    except Exception:
        m = 1.0
    return (1 + lvl * 0.15) * m


def get_discount(user_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM purchase_history WHERE user_id = ? AND refunded = 0", (user_id,))
    count = cur.fetchone()[0]
    conn.close()
    base = min(DISCOUNT_MAX, count * DISCOUNT_PER_PURCHASE)
    jackpot = 0
    user = get_user(user_id)
    if user and user.get("jackpot_until"):
        try:
            until = datetime.fromisoformat(user["jackpot_until"])
            if datetime.now() <= until:
                jackpot = user.get("jackpot_discount", 0)
        except ValueError:
            pass
    return base + jackpot, base, jackpot

def consume_jackpot(user_id):
    update_user(user_id, jackpot_discount=0, jackpot_until=None)

# ================= ПРОМОКОДЫ (логика: монеты, опыт, руда) =================
PROMO_TYPES = {
    "money": "монет", "xp": "опыта", "skip": "скипов времени",
    "stone": "🪨 камня", "iron": "⚪ железной руды",
    "copper": "🟤 медной руды", "gold": "🟡 золотой руды",
    "silver": "⚪ серебра", "ruby": "🔴 рубинов",
    "diamond": "💎 алмазов", "mithril": "🔮 мифрила",
}

def create_promo(code, ptype, amount, uses):
    with db_lock:
        conn = get_conn()
        conn.execute("INSERT OR REPLACE INTO promos (code, amount, uses, type) VALUES (?, ?, ?, ?)",
                     (code, amount, uses, ptype))
        conn.commit()
        conn.close()

def apply_promo_reward(user_id, ptype, amount):
    if ptype == "money":
        with db_lock:
            conn = get_conn()
            conn.execute("UPDATE users SET balance = balance + ? WHERE user_id = ?", (amount, user_id))
            conn.commit()
            conn.close()
    elif ptype == "xp":
        user = get_user(user_id)
        if user:
            add_xp_and_level_up(user_id, user, amount)
    elif ptype in ORE_KEYS:
        with db_lock:
            conn = get_conn()
            conn.execute(f"UPDATE users SET ore_{ptype} = ore_{ptype} + ? WHERE user_id = ?", (amount, user_id))
            conn.commit()
            conn.close()
    elif ptype == "skip":
        with db_lock:
            conn = get_conn()
            conn.execute("UPDATE users SET time_skips = COALESCE(time_skips, 0) + ? WHERE user_id = ?",
                         (amount, user_id))
            conn.commit()
            conn.close()

def redeem_promo(user_id, code):
    code = code.upper()
    with db_lock:
        conn = get_conn()
        cur = conn.cursor()
        cur.execute("SELECT amount, uses, type FROM promos WHERE code = ?", (code,))
        row = cur.fetchone()
        if not row:
            conn.close()
            return None, f"Промокод «{code}» не найден."
        amount, uses, ptype = row
        ptype = ptype or "money"
        if uses <= 0:
            conn.close()
            return None, f"Промокод «{code}» уже исчерпан."
        cur.execute("SELECT 1 FROM promo_users WHERE user_id = ? AND code = ?", (user_id, code))
        if cur.fetchone():
            conn.close()
            return None, f"Ты уже активировал промокод «{code}»."
        cur.execute("UPDATE promos SET uses = uses - 1 WHERE code = ?", (code,))
        cur.execute("INSERT INTO promo_users (user_id, code) VALUES (?, ?)", (user_id, code))
        conn.commit()
        conn.close()
    apply_promo_reward(user_id, ptype, amount)
    return (ptype, amount), None

# ================= ПЕРСОНАЖИ (логика) =================
def get_user_characters(user_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT char_key FROM characters WHERE user_id = ?", (user_id,))
    rows = [r[0] for r in cur.fetchall()]
    conn.close()
    return rows

def add_user_character(user_id, char_key):
    """Добавляет персонажа. Возвращает True, если он добавлен, False — если это повторка."""
    with db_lock:
        conn = get_conn()
        cur = conn.cursor()
        cur.execute("INSERT OR IGNORE INTO characters (user_id, char_key) VALUES (?, ?)", (user_id, char_key))
        added = cur.rowcount > 0
        conn.commit()
        conn.close()
    return added

def grant_character(user_id, char_key):
    """Выдаёт персонажа. Повторка сразу конвертируется в монеты по редкости.
    Возвращает (char, dup_coins_or_None)."""
    char = get_char(char_key)
    if not char:
        return None, None
    added = add_user_character(user_id, char_key)
    if added:
        return char, None
    coins = RARITY_CONVERT.get(char.get("rar", "обычный"), 30000)
    user = get_user(user_id)
    if user:
        update_user(user_id, balance=user["balance"] + coins)
    return char, coins

def char_bonus_percent(char_keys):
    return sum((get_char(c) or {}).get("bonus", 0) for c in char_keys)


def char_bonus_percent_with_stars(uid):
    """Суммарный бонус коллекции с учётом звёзд (без капа)."""
    return sum((get_char(c) or {}).get("bonus", 0) * char_star_mult(uid, c)
               for c in get_user_characters(uid))

def try_char_drop(user_id):
    if random.random() >= CHAR_DROP_CHANCE:
        return ""
    owned = set(get_user_characters(user_id))
    available = [c for c in CHARACTERS if c["key"] not in owned]
    if not available:
        return ""
    total_w = sum(c["chance"] for c in available)
    r, acc, chosen = random.uniform(0, total_w), 0.0, available[-1]
    for c in available:
        acc += c["chance"]
        if r < acc:
            chosen = c
            break
    char, dup_coins = grant_character(user_id, chosen["key"])
    if dup_coins:
        return (f"\n🔁 Повторка! {chosen['name']} уже был в коллекции —\n"
                f"конвертирован в {dup_coins} монет.")
    return f"\n🎉 В шахте тебе встретился персонаж: {chosen['name']} (+{chosen['bonus']}% к добыче)! Он присоединился к тебе."

# ================= АВТОСБОРЩИК (логика) =================
def _mine_roll(level, pick, mult):
    """Одна «ходка» копания: возвращает словарь добычи (та же математика, что в perform_mine)."""
    gained = {"stone": int(round((2 + pick["power"] // 5 + level - 1) * mult))}
    base_chances = {"iron": 0.24, "copper": 0.16, "silver": 0.10,
                    "gold": 0.06, "ruby": 0.045, "diamond": 0.028, "mithril": 0.018}
    luck = pick["power"] / 100 + (level - 1) / 50
    for key, base in base_chances.items():
        cnt = 1 if random.random() < min(0.95, base * (1 + luck)) else 0
        if key in ("iron", "copper") and cnt:
            cnt = random.randint(1, 2)
        gained[key] = int(round(cnt * mult)) if cnt else 0
    return gained

def harvester_collect(user_id):
    """Сбор добычи одним кликом: уровень N = фарм как за 5*N минут ручной копки (2 ходки в минуту)."""
    user = get_user(user_id)
    if not user:
        return None
    lvl = user.get("auto_level") or 0
    if lvl <= 0:
        return None
    if harvester_mins_left(user) > 0:
        return None
    pick = PICKAXE_BY_KEY[user["pickaxe_key"]]
    loc = current_location(user)
    bonus_pct = char_bonus_percent_with_stars(user_id)
    mult = loc["mult"] * (1 + bonus_pct / 100)
    n_mines = harvester_minutes(lvl) * 2
    gained = {}
    for _ in range(min(n_mines, 400)):
        g = _mine_roll(user["level"], pick, mult)
        for k, v in g.items():
            gained[k] = gained.get(k, 0) + v
    total_xp = sum(gained[k] * ORES[k]["xp"] for k in gained)
    upd = {f"ore_{k}": user.get(f"ore_{k}", 0) + v for k, v in gained.items() if v}
    upd["auto_last_at"] = datetime.now().isoformat()
    update_user(user_id, **upd)
    add_xp_and_level_up(user_id, user, total_xp)
    text = (f"🤖 Автосборщик (ур. {lvl}, {loc['name']}) отработал фарм "
            f"за {harvester_minutes(lvl)} минут:\n")
    for k in ORE_KEYS:
        if gained.get(k):
            text += f"{ORES[k]['name']} × {gained[k]}\n"
    text += f"\n📈 Опыт: +{total_xp} | Продай через «💰 Продать руду»"
    return text

# ================= ЭКСПЕДИЦИИ (логика) =================
def expedition_team(user_id):
    chars = get_user_characters(user_id)
    return [(c, get_char(c)) for c in chars if get_char(c)]

def expedition_progress(user_id):
    """Живой лут экспедиции прямо сейчас. Возвращает словарь или None, если экспедиции нет."""
    user = get_user(user_id)
    tier_key = user.get("exp_tier")
    if not tier_key or not user.get("exp_start"):
        return None
    tier = EXP_TIERS.get(tier_key)
    if not tier:
        return None
    team = expedition_team(user_id)
    power = sum(RARITY_POWER.get((c or {}).get("rar", "обычный"), 1) for _, c in team)
    start = datetime.fromisoformat(user["exp_start"])
    raw_hours = max(0.0, (datetime.now() - start).total_seconds() / 3600)
    fatigue = min(100.0, raw_hours * tier["fatigue_per_hour"])
    food = max(0.0, 100.0 - raw_hours * tier["food_per_hour"])
    failed = fatigue >= 100 or food <= 0
    hours = raw_hours
    if failed:
        # добыча копилась только до момента провала
        hours = min(raw_hours, 100 / tier["fatigue_per_hour"], 100 / tier["food_per_hour"])
    bonus_pct = char_bonus_percent_with_stars(user_id)
    mult = tier["mult"] * (1 + bonus_pct / 100)
    coins = int(150 * mult * power * hours)
    base_chances = {"iron": 0.9, "copper": 0.6, "silver": 0.35,
                    "gold": 0.22, "ruby": 0.14, "diamond": 0.080, "mithril": 0.005}
    gained = {"stone": int(round(20 * mult * power * hours))}
    for key, base in base_chances.items():
        cnt = int(round(base * hours * power * mult))
        gained[key] = max(0, cnt)
    return {"gained": gained, "coins": coins, "hours": raw_hours, "mine_hours": hours,
            "fatigue": fatigue, "food": food, "failed": failed, "tier": tier,
            "power": power, "team": len(team)}

def expedition_finish(user_id, full=True):
    """Начисляет накопленный лут и закрывает экспедицию. full=False — только 25% (провал)."""
    prog = expedition_progress(user_id)
    user = get_user(user_id)
    if not prog or not user:
        return None
    k = 1.0 if full else EXP_FAIL_SHARE
    gained = {key: int(v * k) for key, v in prog["gained"].items() if v}
    coins = int(prog["coins"] * k)
    upd = {f"ore_{key}": user.get(f"ore_{key}", 0) + v for key, v in gained.items() if v}
    upd["balance"] = user["balance"] + coins
    upd["exp_tier"] = None
    upd["exp_start"] = None
    total_xp = sum(gained[key] * ORES[key]["xp"] for key in gained)
    update_user(user_id, **upd)
    add_xp_and_level_up(user_id, user, total_xp)
    return prog, gained, coins, total_xp

def _bar(pct):
    filled = max(0, min(10, int(pct // 10)))
    return "▰" * filled + "▱" * (10 - filled)

def expedition_text(user_id):
    user = get_user(user_id)
    if not user:
        return "Сначала запусти бота через /start"
    prog = expedition_progress(user_id)
    if not prog:
        return None
    tier = prog["tier"]
    h = prog["hours"]
    text = (f"🧭 Экспедиция «{tier['name']}»\n"
            f"⏱ В пути: {int(h)} ч. {int((h % 1) * 60)} мин.\n"
            f"⚔️ Сила отряда: {prog['power']} (персонажей: {prog['team']})\n\n")
    text += "📦 Накопано прямо сейчас:\n"
    shown = False
    for k in ORE_KEYS:
        if prog["gained"].get(k):
            text += f"   {ORES[k]['name']} × {prog['gained'][k]}\n"
            shown = True
    if not shown:
        text += "   пока пусто\n"
    text += f"💰 Монет накоплено: {prog['coins']}\n\n"
    text += f"🥵 Усталость: {_bar(prog['fatigue'])} {prog['fatigue']:.0f}%\n"
    text += f"🍲 Запас еды: {_bar(prog['food'])} {prog['food']:.0f}%\n"
    if prog["failed"]:
        text += ("\n❌ ОТРЯД НА ПРЕДЕЛЕ! Усталость или еда на нуле —\n"
                 f"экспедиция провалилась. Если забрать сейчас, привезут только {int(EXP_FAIL_SHARE * 100)}% добычи.")
    else:
        text += "\n⚠️ Если усталость дойдёт до 100% или еда кончится — экспедиция провалится (останется 25% добычи)."
    return text

# ================= ПЕРЕВОД МОНЕТ (логика) =================
def transfer_coins(from_id, to_id, amount):
    sender = get_user(from_id)
    receiver = get_user(to_id)
    if not receiver:
        return None, "Игрок с таким ID не найден в базе."
    if amount <= 0:
        return None, "Сумма должна быть больше нуля."
    if sender["balance"] < amount:
        return None, f"Не хватает монет: у тебя {sender['balance']}, а нужно {amount}."
    with db_lock:
        conn = get_conn()
        conn.execute("UPDATE users SET balance = balance - ? WHERE user_id = ?", (amount, from_id))
        conn.execute("UPDATE users SET balance = balance + ? WHERE user_id = ?", (amount, to_id))
        conn.commit()
        conn.close()
    return amount, None

# ================= СОСТОЯНИЕ =================
pending_roulette = {}
pending_purchase = {}
roulette_cooldowns = {}
admin_pending = {}

LOGIN_CODES = {}          # code -> {user_id, expires_at, used}
CODE_LIFETIME_MINUTES = 15
SESSIONS = {}             # token -> {user_id, expires_at}
SESSION_LIFETIME_HOURS = 12

def generate_login_code(user_id: int) -> str:
    code = str(secrets.randbelow(1_000_000)).zfill(6)
    LOGIN_CODES[code] = {
        "user_id": user_id,
        "expires_at": datetime.now() + timedelta(minutes=CODE_LIFETIME_MINUTES),
        "used": False,
    }
    return code

# ================= КЛАВИАТУРЫ =================
def shop_keyboard():
    kb = [[KeyboardButton(text=f"⚒️ Купить {p['name']}")] for p in PICKAXES if p["price"] > 0]
    kb.append([KeyboardButton(text="🤖 Купить автосборщик"), KeyboardButton(text="⏩ Купить скип времени")])
    kb.append([KeyboardButton(text="⏩ Купить скип ×10")])
    kb.append([KeyboardButton(text="📜 История покупок"), KeyboardButton(text="ℹ️ Моя скидка")])
    kb.append([KeyboardButton(text="↩️ Вернуть покупку"), KeyboardButton(text="🔙 Назад")])
    return ReplyKeyboardMarkup(keyboard=kb, resize_keyboard=True)

def confirm_keyboard():
    return ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text="✅ Подтвердить покупку")],
        [KeyboardButton(text="❌ Отменить покупку")],
    ], resize_keyboard=True)

def admin_keyboard():
    return ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text="📊 Статистика"), KeyboardButton(text="👥 Выдать")],
        [KeyboardButton(text="🗑 Сброс игрока"), KeyboardButton(text="⚙️ Настройка")],
        [KeyboardButton(text="💎 Цена руды"), KeyboardButton(text="⛏️ Выдать кирку")],
        [KeyboardButton(text="🎭 Выдать персонажа"), KeyboardButton(text="👑 Админка")],
        [KeyboardButton(text="🔙 Назад")],
    ], resize_keyboard=True)

# ================= ИГРОВАЯ ЛОГИКА (ЯДРО) =================

def mine_charges_sync(user_id):
    """Заряды копки: +1 каждые MINE_CHARGE_INTERVAL_SEC, максимум MINE_MAX_CHARGES. Копятся даже офлайн."""
    user = get_user(user_id)
    if not user:
        return 0, 0
    charges = user.get("mine_charges")
    ts = user.get("mine_charge_ts")
    now = datetime.now()
    if charges is None:
        charges = MINE_START_CHARGES
        update_user(user_id, mine_charges=charges)
    if charges >= MINE_MAX_CHARGES:
        return charges, 0
    if ts is None:
        update_user(user_id, mine_charge_ts=now.isoformat())
        return charges, MINE_CHARGE_INTERVAL_SEC
    elapsed = (now - datetime.fromisoformat(ts)).total_seconds()
    gained = int(elapsed // MINE_CHARGE_INTERVAL_SEC)
    if gained > 0:
        charges = min(MINE_MAX_CHARGES, charges + gained)
        if charges >= MINE_MAX_CHARGES:
            update_user(user_id, mine_charges=charges, mine_charge_ts=None)
            return charges, 0
        remainder = elapsed % MINE_CHARGE_INTERVAL_SEC
        new_ts = (now - timedelta(seconds=remainder)).isoformat()
        update_user(user_id, mine_charges=charges, mine_charge_ts=new_ts)
        return charges, int(MINE_CHARGE_INTERVAL_SEC - remainder)
    return charges, max(1, int(MINE_CHARGE_INTERVAL_SEC - elapsed))


def can_mine(user):
    return True  # копание без ограничений

def can_bonus(user):
    if not user["last_bonus_at"]:
        return True
    return datetime.now() >= datetime.fromisoformat(user["last_bonus_at"]) + timedelta(hours=get_setting("bonus_hours", BONUS_COOLDOWN_HOURS))

def can_case(user):
    if not user.get("last_case_at"):
        return True
    return datetime.now() >= datetime.fromisoformat(user["last_case_at"]) + timedelta(hours=get_setting("case_hours", CASE_COOLDOWN_HOURS))

def seconds_until_mine(user):
    return 0  # копание без ограничений

def hours_until_bonus(user):
    end = datetime.fromisoformat(user["last_bonus_at"]) + timedelta(hours=get_setting("bonus_hours", BONUS_COOLDOWN_HOURS))
    total_min = max(0, int((end - datetime.now()).total_seconds() // 60))
    return total_min // 60, total_min % 60

def hours_until_case(user):
    end = datetime.fromisoformat(user["last_case_at"]) + timedelta(hours=get_setting("case_hours", CASE_COOLDOWN_HOURS))
    total_min = max(0, int((end - datetime.now()).total_seconds() // 60))
    return total_min // 60, total_min % 60

def add_xp_and_level_up(user_id, user, gained_xp):
    new_xp = user["xp"] + gained_xp
    new_level = user["level"]
    levelups = 0
    while new_xp >= xp_needed_for_next_level(new_level):
        new_xp -= xp_needed_for_next_level(new_level)
        new_level += 1
        levelups += 1
    update_user(user_id, xp=new_xp, level=new_level)
    if levelups:
        try:
            crystals_add(user_id, 2 * levelups)
        except Exception:
            pass
    return new_level, levelups

def grant_admin(user_id: int):
    with db_lock:
        conn = get_conn()
        conn.execute("INSERT OR IGNORE INTO admins (user_id) VALUES (?)", (user_id,))
        conn.commit()
        conn.close()

def revoke_admin(user_id: int):
    with db_lock:
        conn = get_conn()
        conn.execute("DELETE FROM admins WHERE user_id = ?", (user_id,))
        conn.commit()
        conn.close()

def list_admins():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT user_id FROM admins")
    rows = [r[0] for r in cur.fetchall()]
    conn.close()
    return rows

def is_admin(user_id: int) -> bool:
    return user_id in ADMIN_IDS or user_id in list_admins()

def ensure_user(message_or_id, username=None):
    """Возвращает пользователя или создаёт его."""
    if hasattr(message_or_id, "from_user"):
        uid = message_or_id.from_user.id
        username = message_or_id.from_user.username or str(uid)
    else:
        uid = message_or_id
    user = get_user(uid)
    if not user:
        create_user(uid, username)
        user = get_user(uid)
    return user

# --- Ядро: локация ---
def current_location(user):
    loc = LOCATION_BY_KEY.get(user.get("location_key") or "mine_1", LOCATIONS[0])
    if user["level"] < loc["level"]:
        loc = LOCATIONS[0]
    return loc

# ================= HTML ДЛЯ ПАНЕЛИ =================

def inventory_html(user):
    prices = get_prices()
    rows, total = [], 0
    for key in ORE_KEYS:
        count = user[f"ore_{key}"]
        price = prices.get(key, ORES[key]["price"])
        cost = count * price
        total += cost
        rows.append(f"<tr><td>{ORES[key]['name']}</td><td>{count}</td><td>{price}</td><td>{cost}</td></tr>")
    if not rows:
        return '<div class="card"><p>🎒 Рюкзак пуст — сходи копать ⛏️</p></div>'
    return (
        '<div class="card"><table>'
        "<tr><th>Руда</th><th>Кол-во</th><th>Цена</th><th>Итого</th></tr>"
        + "".join(rows)
        + f'</table><p class="sum">💰 Всё это стоит {total} монет</p></div>'
    )

def index_html():
    ores = "".join(
        f"<tr><td>{o['name']}</td><td>{o['price']}</td><td>{o['xp']} опыта</td></tr>"
        for o in ORES.values()
    )
    picks = "".join(
        f"<tr><td>{p['name']}</td><td>{p['power']}</td><td>{p['price'] if p['price'] else '—'}</td><td>ур. {p['level']}</td></tr>"
        for p in PICKAXES
    )
    return (
        '<div class="card"><h3>💎 Руды</h3><table>'
        "<tr><th>Руда</th><th>Цена</th><th>Опыт</th></tr>"
        + ores + "</table></div>"
        '<div class="card"><h3>⛏️ Кирки</h3><table>'
        "<tr><th>Кирка</th><th>Мощность</th><th>Цена</th><th>Уровень</th></tr>"
        + picks + "</table></div>"
        '<div class="card"><h3>🧙 Персонажи</h3><table><tr><th>Персонаж</th><th>Бонус</th><th>Шанс</th></tr>'
        + "".join(f"<tr><td>{c['name']}</td><td>+{c['bonus']}%</td><td>{c['chance']}%</td></tr>" for c in CHARACTERS)
        + "</table></div>"
    )

# ================= ХЕНДЛЕРЫ ИГРОКА =================

@dp.message(Command("start"))
async def cmd_start(message: Message):
    user_id = message.from_user.id
    username = message.from_user.username or str(user_id)
    user = get_user(user_id)
    if not user:
        create_user(user_id, username)
        welcome = (
            f"Привет, {username}! Ты стал шахтёром.\n"
            "Копай руду, продавай её, качай уровни и покупай кирки получше!\n"
            "🎁 Бонус — раз в 12 часов.\n"
            "📦 Ежедневный кейс — раз в 24 часа, шанс поймать ДЖЕКПОТ: скидка 50%!\n"
            "🎲 Рулетка откроется с 20 уровня.\n"
            "💰 За каждую покупку кирки — скидка 1% (до 15%).\n"
            "📱 Кнопка «📱 Приложение» — открывает игру без всяких кодов."
        )
        if not await try_send_img(message, "welcome.jpg", welcome):
            await message.answer(welcome)
    else:
        if user["username"] != username:
            update_user(user_id, username=username)
        pick = PICKAXE_BY_KEY[user["pickaxe_key"]]
        await message.answer(f"Снова привет, {username}! Твоя кирка: {pick['name']}, уровень {user['level']}.")
    await message.answer("Выбери действие:", reply_markup=main_keyboard())

@dp.message(Command("mine"))
async def cmd_mine(message: Message): await mine_action(message)
@dp.message(Command("profile"))
async def cmd_profile(message: Message): await profile(message)
@dp.message(Command("sell"))
async def cmd_sell(message: Message): await sell_ore(message)
@dp.message(Command("bonus"))
async def cmd_bonus(message: Message): await bonus_action(message)
@dp.message(Command("top"))
async def cmd_top(message: Message): await top_players(message)
@dp.message(Command("shop"))
async def cmd_shop(message: Message): await shop(message)
@dp.message(Command("roulette"))
async def cmd_roulette(message: Message): await roulette_start(message)
@dp.message(Command("history"))
async def cmd_history(message: Message): await purchase_history_cmd(message)
@dp.message(Command("refund"))
async def cmd_refund(message: Message): await refund_last_purchase(message)
@dp.message(Command("discount"))
async def cmd_discount(message: Message): await show_discount(message)
@dp.message(Command("case"))
async def cmd_case(message: Message): await open_case(message)

@dp.message(Command("б"))
async def cmd_short_balance(message: Message):
    await message.answer(profile_text(message.from_user.id), reply_markup=main_keyboard())

@dp.message(Command("бо"))
async def cmd_short_bonus(message: Message):
    await bonus_action(message)

@dp.message(Command("промокод"))
async def cmd_promo(message: Message):
    args = message.text.split()
    if len(args) == 1:
        await message.answer(
            "🎟 Активировать промокод:\n/промокод <код>\n\n"
            "Админам — создать:\n/промокод создать <КОД> <тип> <количество> <активаций>\n"
            "Типы: money, xp, stone, iron, copper, gold\n"
            "Например: /промокод создать SHAHTA2026 iron 15 10")
        return
    if args[1].lower() in ("создать", "create"):
        if not is_admin(message.from_user.id):
            return
        if len(args) == 5 and args[3].isdigit() and args[4].isdigit():
            code, ptype, amount, uses = args[2].upper(), "money", int(args[3]), int(args[4])
        elif len(args) == 6 and args[4].isdigit() and args[5].isdigit():
            code, ptype, amount, uses = args[2].upper(), args[3].lower(), int(args[4]), int(args[5])
        else:
            await message.answer("❌ Формат: /промокод создать <КОД> <тип> <количество> <активаций>")
            return
        if ptype not in PROMO_TYPES:
            await message.answer("❌ Тип: money, xp, stone, iron, copper, gold")
            return
        create_promo(code, ptype, amount, uses)
        await message.answer(f"✅ Промокод «{code}» создан: {amount} {PROMO_TYPES[ptype]}, {uses} активаций.")
        return
    user_id = message.from_user.id
    ensure_user(message)
    reward, err = redeem_promo(user_id, args[1])
    if err:
        await message.answer(f"❌ {err}")
    else:
        ptype, amount = reward
        text = f"🎉 Промокод активирован! +{amount} {PROMO_TYPES[ptype]}"
        if not await try_send_img(message, "promo.jpg", text, reply_markup=main_keyboard()):
            await message.answer(text, reply_markup=main_keyboard())

# ================= ПЕРЕВОД МОНЕТ (хендлер) =================
@dp.message(Command("передать"))
async def cmd_transfer(message: Message):
    args = message.text.split()
    if len(args) != 3:
        await message.answer("💸 Перевод монет игроку:\n/передать <ID_игрока> <сумма>\nНапример: /передать 123456789 500")
        return
    if not args[1].isdigit() or not args[2].isdigit():
        await message.answer("❌ ID и сумма должны быть числами.")
        return
    target_id, amount = int(args[1]), int(args[2])
    if target_id == message.from_user.id:
        await message.answer("🪞 Сам себе перевёл — сам себе потратил. Нужен чужой ID!")
        return
    ensure_user(message)
    transferred, err = transfer_coins(message.from_user.id, target_id, amount)
    if err:
        await message.answer(f"❌ {err}")
    else:
        me = get_user(message.from_user.id)
        text = (
            f"💸 Перевод выполнен!\n"
            f"{transferred} монет ушли игроку {target_id}.\n"
            f"💰 Твой баланс: {me['balance']} монет"
        )
        if not await try_send_img(message, "transfer.jpg", text, reply_markup=main_keyboard()):
            await message.answer(text, reply_markup=main_keyboard())

@dp.message(F.text == "⛏️ Накопать")
async def mine_action(message: Message):
    user = ensure_user(message)
    text = perform_mine(user["user_id"])
    if images_on(user["user_id"]) and text and not text.startswith(("Подожди", "😴", "🧱")):
        loc = current_location(user)
        if await try_send_img(message, f"{loc['key']}.jpg", text):
            return
    await message.answer(text)


@dp.message(F.text == "💰 Продать руду")
async def sell_ore(message: Message):
    await message.answer(perform_sell(message.from_user.id), reply_markup=main_keyboard())

@dp.message(F.text == "🏆 Топ")
async def top_players(message: Message):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT user_id, username, balance, level FROM users ORDER BY balance DESC, level DESC LIMIT 10")
    rich = cur.fetchall()
    cur.execute("SELECT username, level FROM users ORDER BY level DESC, balance DESC LIMIT 10")
    leveled = cur.fetchall()
    conn.close()
    medals = ["🥇", "🥈", "🥉"] + ["▫️"] * 7
    lines = ["🏆 ТОП 10 БОГАЧЕЙ:"]
    for i, (uid, username, balance, level) in enumerate(rich):
        lines.append(f"{medals[i]} {username} — {balance} монет (ур. {level})")
    lines.append("\n🏆 ТОП 10 ПО УРОВНЮ:")
    for i, (username, level) in enumerate(leveled):
        lines.append(f"{medals[i]} {username} — уровень {level}")
    top_text = "\n".join(lines)
    if not await try_send_img(message, "top.jpg", top_text, reply_markup=main_keyboard()):
        await message.answer(top_text, reply_markup=main_keyboard())
    for i, (uid, username, balance, level) in enumerate(rich[:3]):
        u = get_user(uid)
        fid = u.get("avatar_file_id") if u else None
        if fid:
            cap = ["🥇 1 место в топе", "🥈 2 место в топе", "🥉 3 место в топе"][i]
            try:
                if avatar_is_gif(uid):
                    await message.answer_animation(fid, caption=f"{cap}: {username} — {balance} монет")
                else:
                    await message.answer_photo(fid, caption=f"{cap}: {username} — {balance} монет")
            except Exception:
                pass

async def bonus_action(message: Message):
    user_id = message.from_user.id
    user = ensure_user(message)
    if not can_bonus(user):
        hours, minutes = hours_until_bonus(user)
        await message.answer(f"Бонус будет доступен через {hours} ч. {minutes} мин.")
        return
    bonus = int(get_setting("bonus_amount", BONUS_AMOUNT) * eco_mult(user))
    crystals_add(user_id, 1)
    update_user(user_id, balance=user["balance"] + bonus, last_bonus_at=datetime.now().isoformat())
    text = (
        f"🎁 Ты получил бонус: {bonus} монет!\n💎 +1 кристалл за бонус!\n"
        f"Следующий — через {get_setting('bonus_hours', BONUS_COOLDOWN_HOURS)} часов."
    )
    if not await try_send_img(message, "bonus.jpg", text, reply_markup=main_keyboard()):
        await message.answer(text, reply_markup=main_keyboard())

# ================= ЕЖЕДНЕВНЫЙ КЕЙС =================

@dp.message(F.text == "📦 Кейс")
async def open_case(message: Message):
    user_id = message.from_user.id
    ensure_user(message)
    # маленькая анимация открытия кейса
    opening_msg = await message.answer("📦 Кейс трясётся...")
    for step in range(4):
        try:
            await opening_msg.edit_text("📦 Открываем кейс... " + "💥" * (step + 1))
        except Exception:
            pass
        await asyncio.sleep(0.6)
    reward, result = perform_case(user_id)
    if reward is None:
        try:
            await opening_msg.delete()
        except Exception:
            pass
        await message.answer(result, reply_markup=main_keyboard())
        return
    big = reward["type"] in ("jackpot", "char") or (reward["type"] == "money" and reward["value"] >= 12000)
    if images_on(user_id) and big:
        ok = await try_send_img(message, "jackpot.jpg", result, reply_markup=main_keyboard())
        if ok:
            try:
                await opening_msg.delete()
            except Exception:
                pass
            return
    await message.answer(result, reply_markup=main_keyboard())
    try:
        await opening_msg.delete()
    except Exception:
        pass


# ================= РУЛЕТКА =================

@dp.message(F.text == "🎲 Рулетка")
async def roulette_start(message: Message):
    user_id = message.from_user.id
    user = get_user(user_id)
    if not user:
        await message.answer("Сначала запусти бота через /start")
        return
    if user["level"] < ROULETTE_MIN_LEVEL:
        await message.answer(
            f"🔒 Рулетка откроется с {ROULETTE_MIN_LEVEL} уровня.\nТвой уровень: {user['level']}. Копай руду!"
        )
        return
    pending_roulette[user_id] = True
    await message.answer(
        f"🎰 Р У Л Е Т К А\n\n"
        f"Шансы колеса:\n"
        f"• 💥 Джекпот x5 — 2%\n"
        f"• 🔥 Выигрыш x3 — 8%\n"
        f"• ✅ Выигрыш x2 — 28%\n"
        f"• ❌ Проигрыш — 62%\n\n"
        f"💸 Ставка: от {ROULETTE_MIN_BET} до {ROULETTE_MAX_BET} монет.\n"
        f"💰 Твой баланс: {user['balance']} монет.\n\n"
        f"Крути сколько хочешь, пока есть монеты — кулдауна больше нет!\n\n"
        f"Напиши сумму ставки числом, например: 100\n"
        f"Или отправь «отмена», чтобы передумать."
    )

@dp.message(F.text == "отмена")
async def roulette_cancel(message: Message):
    if pending_roulette.pop(message.from_user.id, None):
        await message.answer("Ставка отменена. Возвращаемся к шахтам!")
    else:
        raise SkipHandler  # не наш случай — пусть обрабатывают другие хендлеры

SECTOR_ICONS = ["💥", "🔥", "✅", "❌"]

def wheel_text(active_idx):
    icons = SECTOR_ICONS
    lines = ["🎰 Р У Л Е Т К А", ""]
    for i, s in enumerate(ROULETTE_SECTORS):
        if i == active_idx:
            lines.append(f"▶️ {icons[i]} {s['name']} ◀️")
        else:
            lines.append(f"▫️ {icons[i]} {s['name']}")
    lines.append("")
    lines.append("⏳ Момент истины...")
    return "\n".join(lines)


async def spin_animation(msg, final_idx):
    clock = ["🕐", "🕑", "🕒", "🕓", "🕔", "🕕", "🕖", "🕗", "🕘", "🕙", "🕚", "🕛"]
    frames = len(ROULETTE_SECTORS)
    seq = []
    pos = random.randrange(frames)
    for _ in range(2 * frames + random.randint(0, frames - 1)):
        seq.append(pos % frames)
        pos += 1
    for back in range(3, 0, -1):
        seq.append((final_idx - back) % frames)
    seq.append(final_idx)
    seq.append(final_idx)
    for n, idx in enumerate(seq):
        head = clock[n % len(clock)]
        try:
            await msg.edit_text(f"{head} " + wheel_text(idx))
        except Exception:
            pass
        t = n / max(1, len(seq) - 1)
        await asyncio.sleep(0.35 + t * t * 0.6)


@dp.message(F.text.regexp(r"^\d+$"))
async def roulette_bet(message: Message):
    user_id = message.from_user.id
    if not pending_roulette.pop(user_id, None):
        raise SkipHandler  # это не ставка — пусть идёт дальше (в т.ч. в админ-диалог)

    user = get_user(user_id)
    if not user:
        await message.answer("Сначала запусти бота через /start")
        return

    try:
        bet = int(message.text)
    except ValueError:
        pending_roulette[user_id] = True
        await message.answer("Отправь сумму ставки числом, например: 100")
        return
    if bet < ROULETTE_MIN_BET or bet > ROULETTE_MAX_BET:
        pending_roulette[user_id] = True
        await message.answer(f"Ставка должна быть от {ROULETTE_MIN_BET} до {ROULETTE_MAX_BET} монет. Отправь сумму заново.")
        return

    sector, result, delta = perform_spin(user_id, bet)
    if sector is None:
        pending_roulette[user_id] = True
        await message.answer(result)
        return

    final_idx = ROULETTE_SECTORS.index(sector)
    spin_msg = await message.answer(wheel_text(0))
    await spin_animation(spin_msg, final_idx)
    try:
        await spin_msg.delete()
    except Exception:
        pass

    if images_on(user_id) and sector["mult"] >= 3:
        ok = await try_send_img(message, "jackpot.jpg", result)
        if ok:
            return
    await message.answer(result, reply_markup=main_keyboard())


# ================= МАГАЗИН =================

@dp.message(F.text == "🛒 Магазин")
async def shop(message: Message):
    user_id = message.from_user.id
    user = get_user(user_id)
    discount, base, jackpot = get_discount(user_id) if user else (0, 0, 0)
    lines = [f"🛒 Магазин кирок (уровень + цена со скидкой {discount}%):"]
    if user and jackpot > 0:
        until = datetime.fromisoformat(user["jackpot_until"])
        lines.append(f"💥 Активен ДЖЕКПОТ: +{jackpot}% (до {until.strftime('%d.%m.%Y %H:%M')})")
    for p in PICKAXES:
        if p["price"] > 0:
            final_price = p["price"] * (100 - discount) // 100
            lines.append(f"• {p['name']} — нужен {p['level']} ур.\n  Цена: {p['price']} → со скидкой: {final_price} монет")
    if user:
        h_lvl = user.get("auto_level") or 0
        if h_lvl < HARVESTER_MAX_LEVEL:
            price = harvester_price(h_lvl + 1)
            title = f"🤖 Автосборщик ур. {h_lvl + 1}" if h_lvl else "🤖 Автосборщик (ур. 1)"
            lines.append(f"• {title} — одним кликом добывает руду как за {harvester_minutes(h_lvl + 1)} минут ручного фарма. Сбор раз в {HARVESTER_COOLDOWN_HOURS} часа.\n  Цена: {price} монет")
        lines.append(f"• ⏩ Скип времени — расходник: мгновенно завершает экспедицию (с полной наградой) или заряжает сборщик.\n  Цена: {TIME_SKIP_PRICE} монет")
    await message.answer("\n".join(lines), reply_markup=shop_keyboard())

@dp.message(F.text.startswith("⚒️ Купить"))
async def buy_pickaxe(message: Message):
    user_id = message.from_user.id
    user = get_user(user_id)
    if not user:
        await message.answer("Сначала запусти бота через /start")
        return
    wanted_name = message.text.replace("⚒️ Купить ", "")
    wanted = next((p for p in PICKAXES if p["name"] == wanted_name), None)
    if not wanted:
        await message.answer("Такой кирки нет в продаже.")
        return
    current_pick = PICKAXE_BY_KEY[user["pickaxe_key"]]
    if current_pick["key"] == wanted["key"]:
        await message.answer("У тебя уже есть эта кирка!")
        return
    keys = [p["key"] for p in PICKAXES]
    current_idx, wanted_idx = keys.index(current_pick["key"]), keys.index(wanted["key"])
    if wanted_idx != current_idx + 1:
        await message.answer("Покупай по порядку: сначала каменную, потом железную и т.д.")
        return
    if user["level"] < wanted["level"]:
        await message.answer(f"Не хватает уровня. Нужен уровень {wanted['level']}, у тебя {user['level']}.")
        return
    discount, base, jackpot = get_discount(user_id)
    final_price = wanted["price"] * (100 - discount) // 100
    if user["balance"] < final_price:
        await message.answer(f"Недостаточно средств! У тебя {user['balance']} монет, а нужно {final_price} (без скидки {wanted['price']}).")
        return
    pending_purchase[user_id] = wanted["key"]
    await message.answer(
        f"🧾 Заказ №{wanted_idx} оформлен!\n\n"
        f"Товар: {wanted['name']}\n"
        f"⚡ Мощность: {wanted['power']}\n"
        f"💰 Цена: {wanted['price']} монет\n"
        f"🏷 Скидка: {discount}%"
        + (f" (в т.ч. ДЖЕКПОТ +{jackpot}%)" if jackpot else "") + "\n"
        f"💵 К оплате: {final_price} монет\n"
        f"💼 Твой баланс: {user['balance']} монет\n\n"
        f"Статус: ожидает подтверждения.\n"
        f"Нажми «✅ Подтвердить покупку» или «❌ Отменить покупку».",
        reply_markup=confirm_keyboard()
    )

@dp.message(F.text == "🤖 Купить автосборщик")
async def buy_harvester(message: Message):
    user = ensure_user(message)
    lvl = user.get("auto_level") or 0
    if lvl >= HARVESTER_MAX_LEVEL:
        await message.answer("🤖 У тебя уже максимальный уровень сборщика!")
        return
    discount, base, jackpot = get_discount(user["user_id"])
    price = harvester_price(lvl + 1)
    final_price = price * (100 - discount) // 100
    if user["balance"] < final_price:
        await message.answer(f"Недостаточно средств! У тебя {user['balance']} монет, а нужно {final_price} (без скидки {price}).")
        return
    pending_purchase[user["user_id"]] = "harvester"
    await message.answer(
        f"🧾 Заказ оформлен!\n\n"
        f"Товар: 🤖 Автосборщик ур. {lvl + 1}\n"
        f"⚡ Один клик = фарм за {harvester_minutes(lvl + 1)} минут ручной копки\n"
        f"⏳ Перезарядка: {HARVESTER_COOLDOWN_HOURS} часа\n"
        f"💰 Цена: {price} монет\n"
        f"🏷 Скидка: {discount}%" + (f" (в т.ч. ДЖЕКПОТ +{jackpot}%)" if jackpot else "") + "\n"
        f"💵 К оплате: {final_price} монет\n"
        f"💼 Твой баланс: {user['balance']} монет\n\n"
        f"Нажми «✅ Подтвердить покупку» или «❌ Отменить покупку».",
        reply_markup=confirm_keyboard()
    )

@dp.message(F.text == "⏩ Купить скип времени")
async def buy_skip(message: Message):
    user = ensure_user(message)
    discount, base, jackpot = get_discount(user["user_id"])
    final_price = TIME_SKIP_PRICE * (100 - discount) // 100
    if user["balance"] < final_price:
        await message.answer(f"Недостаточно средств! У тебя {user['balance']} монет, а нужно {final_price} (без скидки {TIME_SKIP_PRICE}).")
        return
    pending_purchase[user["user_id"]] = "time_skip"
    await message.answer(
        f"🧾 Заказ оформлен!\n\n"
        f"Товар: ⏩ Скип времени\n"
        f"⚡ Мгновенно завершает экспедицию (с полной наградой) или заряжает сборщик\n"
        f"💰 Цена: {TIME_SKIP_PRICE} монет\n"
        f"🏷 Скидка: {discount}%" + (f" (в т.ч. ДЖЕКПОТ +{jackpot}%)" if jackpot else "") + "\n"
        f"💵 К оплате: {final_price} монет\n"
        f"💼 Твой баланс: {user['balance']} монет\n\n"
        f"Нажми «✅ Подтвердить покупку» или «❌ Отменить покупку».",
        reply_markup=confirm_keyboard()
    )

@dp.message(F.text == "⏩ Купить скип ×10")
async def buy_skip10(message: Message):
    user = ensure_user(message)
    discount, base, jackpot = get_discount(user["user_id"])
    price = TIME_SKIP_PRICE * 9  # пачка из 10 по цене 9
    final_price = price * (100 - discount) // 100
    if user["balance"] < final_price:
        await message.answer(f"Недостаточно средств! У тебя {user['balance']}, а нужно {final_price} (без скидки {price}).")
        return
    pending_purchase[user["user_id"]] = "time_skip10"
    await message.answer(
        f"🧾 Заказ оформлен!\n\n"
        f"Товар: ⏩ Скип времени ×10 (по цене 9)\n"
        f"💰 Цена: {price} монет\n"
        f"🏷 Скидка: {discount}%" + (f" (в т.ч. ДЖЕКПОТ +{jackpot}%)" if jackpot else "") + "\n"
        f"💵 К оплате: {final_price} монет\n"
        f"💼 Твой баланс: {user['balance']} монет\n\n"
        f"Нажми «✅ Подтвердить покупку» или «❌ Отменить покупку».",
        reply_markup=confirm_keyboard()
    )

@dp.message(F.text == "✅ Подтвердить покупку")
async def confirm_purchase(message: Message):
    user_id = message.from_user.id
    pickaxe_key = pending_purchase.pop(user_id, None)
    if not pickaxe_key:
        await message.answer("Нет активного заказа. Загляни в «🛒 Магазин».")
        return
    # Специальные товары: сборщик и скип времени
    if pickaxe_key in ("harvester", "time_skip", "time_skip10"):
        user = get_user(user_id)
        discount, base, jackpot = get_discount(user_id)
        if pickaxe_key == "harvester":
            lvl = user.get("auto_level") or 0
            if lvl >= HARVESTER_MAX_LEVEL:
                await message.answer("У тебя уже максимальный уровень сборщика. Заказ отменён.", reply_markup=main_keyboard())
                return
            price = harvester_price(lvl + 1)
        elif pickaxe_key == "time_skip10":
            price = TIME_SKIP_PRICE * 9
        else:
            price = TIME_SKIP_PRICE
        final_price = price * (100 - discount) // 100
        if user["balance"] < final_price:
            await message.answer(f"Недостаточно средств! У тебя {user['balance']}, а нужно {final_price}. Заказ отменён.")
            return
        new_balance = user["balance"] - final_price
        if pickaxe_key == "harvester":
            update_user(user_id, balance=new_balance, auto_level=(user.get("auto_level") or 0) + 1,
                        auto_last_at=user.get("auto_last_at") or datetime.now().isoformat())
            new_lvl = (user.get("auto_level") or 0) + 1
            buy_text = (f"✅ Покупка завершена!\n\n"
                        f"🤖 Автосборщик: уровень {new_lvl}\n"
                        f"⚡ Один клик = фарм за {harvester_minutes(new_lvl)} минут ручной копки\n"
                        f"💰 Оплачено: {final_price} монет (скидка {discount}%)\n"
                        f"📈 Новый баланс: {new_balance} монет")
        else:
            n = 10 if pickaxe_key == "time_skip10" else 1
            update_user(user_id, balance=new_balance, time_skips=(user.get("time_skips", 0) or 0) + n)
            buy_text = (f"✅ Покупка завершена!\n\n"
                        f"⏩ Скипов куплено: {n}! Всего: {(user.get('time_skips', 0) or 0) + n} шт.\n"
                        f"💰 Оплачено: {final_price} монет (скидка {discount}%)\n"
                        f"📈 Новый баланс: {new_balance} монет")
        add_purchase(user_id, pickaxe_key, final_price)
        if jackpot > 0:
            consume_jackpot(user_id)
        await message.answer(buy_text, reply_markup=main_keyboard())
        return
    user = get_user(user_id)
    wanted = PICKAXE_BY_KEY[pickaxe_key]
    discount, base, jackpot = get_discount(user_id)
    final_price = wanted["price"] * (100 - discount) // 100
    if user["balance"] < final_price:
        await message.answer(f"Недостаточно средств! У тебя {user['balance']}, а нужно {final_price}. Заказ отменён.")
        return
    new_balance = user["balance"] - final_price
    update_user(user_id, balance=new_balance, pickaxe_key=wanted["key"])
    add_purchase(user_id, wanted["key"], final_price)
    had_jackpot = jackpot > 0
    if had_jackpot:
        consume_jackpot(user_id)
    new_discount, _, _ = get_discount(user_id)
    buy_text = (
        f"✅ Покупка завершена!\n\n"
        f"⛏️ Кирка: {wanted['name']}\n"
        f"💰 Оплачено: {final_price} монет (скидка {discount}%)\n"
        f"📈 Новый баланс: {new_balance} монет\n"
        f"📅 Дата: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}\n\n"
        f"🏷 Твоя скидка теперь: {new_discount}%"
        + ("\n💥 Джекпот-скидка использована и сгорела." if had_jackpot else "") + "\n"
        f"↩️ Вернуть покупку можно командой /возврат в течение {REFUND_WINDOW_MIN} минут."
    )
    if not await try_send_img(message, f"pick_{wanted['key']}.jpg", buy_text, reply_markup=main_keyboard()):
        await message.answer(buy_text, reply_markup=main_keyboard())

@dp.message(F.text == "❌ Отменить покупку")
async def cancel_purchase(message: Message):
    if pending_purchase.pop(message.from_user.id, None):
        await message.answer("❌ Заказ отменён. Деньги не списаны.", reply_markup=main_keyboard())
    else:
        await message.answer("Нет активного заказа для отмены 🙂", reply_markup=main_keyboard())

@dp.message(F.text == "↩️ Вернуть покупку")
async def refund_last_purchase(message: Message):
    user_id = message.from_user.id
    user = get_user(user_id)
    if not user:
        await message.answer("Сначала запусти бота через /start")
        return
    last = get_last_purchase(user_id)
    if not last:
        await message.answer("У тебя нет покупок для возврата.")
        return
    purchase_id, pickaxe_key, price_paid, timestamp = last
    if pickaxe_key not in PICKAXE_BY_KEY:
        # предмет (сборщик/скип) — просто возвращаем деньги
        new_balance = user["balance"] + price_paid
        update_user(user_id, balance=new_balance)
        mark_refunded(purchase_id)
        await message.answer(f"↩️ Покупка возвращена! Возвращено: {price_paid} монет.", reply_markup=main_keyboard())
        return
    bought_at = datetime.fromisoformat(timestamp)
    if (datetime.now() - bought_at).total_seconds() / 60 > REFUND_WINDOW_MIN:
        await message.answer(f"⏰ Время возврата истекло. Вернуть покупку можно только в течение {REFUND_WINDOW_MIN} минут после покупки.")
        return
    if user["pickaxe_key"] != pickaxe_key:
        await message.answer("Эту покупку уже нельзя вернуть (кирка больше не текущая).")
        return
    keys = [p["key"] for p in PICKAXES]
    current_idx = keys.index(pickaxe_key)
    if current_idx == 0:
        await message.answer("Это первая кирка — возвращать нечего.")
        return
    prev_key = keys[current_idx - 1]
    new_balance = user["balance"] + price_paid
    update_user(user_id, balance=new_balance, pickaxe_key=prev_key)
    mark_refunded(purchase_id)
    await message.answer(
        f"↩️ Покупка возвращена!\n\n"
        f"⛏️ {PICKAXE_BY_KEY[pickaxe_key]['name']} изъята, вернулась {PICKAXE_BY_KEY[prev_key]['name']}\n"
        f"💰 Возвращено: {price_paid} монет\n"
        f"📈 Новый баланс: {new_balance} монет",
        reply_markup=main_keyboard()
    )

@dp.message(F.text == "📜 История покупок")
async def purchase_history_cmd(message: Message):
    user_id = message.from_user.id
    user = get_user(user_id)
    if not user:
        await message.answer("Сначала запусти бота через /start")
        return
    history = get_purchase_history(user_id)
    if not history:
        await message.answer("История покупок пуста. Загляни в «🛒 Магазин»!")
        return
    lines = ["📜 Твои последние покупки:"]
    for pickaxe_key, price, refunded, timestamp in history:
        pick_name = PICKAXE_BY_KEY[pickaxe_key]["name"] if pickaxe_key in PICKAXE_BY_KEY else pickaxe_key
        try:
            ts = datetime.fromisoformat(timestamp).strftime("%d.%m.%Y %H:%M")
        except ValueError:
            ts = timestamp
        status = " (возвращено)" if refunded else ""
        lines.append(f"• {pick_name} — {price} монет ({ts}){status}")
    await message.answer("\n".join(lines), reply_markup=main_keyboard())

@dp.message(F.text == "ℹ️ Моя скидка")
async def show_discount(message: Message):
    user_id = message.from_user.id
    user = get_user(user_id)
    if not user:
        await message.answer("Сначала запусти бота через /start")
        return
    discount, base, jackpot = get_discount(user_id)
    text = f"🏷 Твоя скидка: {discount}%\n• Базовая (за покупки): {base}%\n"
    if jackpot > 0:
        until = datetime.fromisoformat(user["jackpot_until"])
        text += f"• 💥 ДЖЕКПОТ: +{jackpot}% (до {until.strftime('%d.%m.%Y %H:%M')} или до покупки)\n"
    text += (
        f"📈 Каждая покупка даёт +{DISCOUNT_PER_PURCHASE}% (максимум {DISCOUNT_MAX}%).\n"
        f"📦 Джекпот-скидку можно выбить из ежедневного кейса «📦 Кейс».\n"
        f"Скидка применяется в «🛒 Магазине» автоматически."
    )
    await message.answer(text, reply_markup=main_keyboard())

@dp.message(F.text == "💼 Профиль")
async def profile(message: Message):
    uid = message.from_user.id
    u = get_user(uid)
    fid = u.get("avatar_file_id") if u else None
    text = profile_text(uid)
    if fid:
        try:
            if avatar_is_gif(uid):
                await message.answer_animation(fid, caption=text, reply_markup=main_keyboard())
            else:
                await message.answer_photo(fid, caption=text, reply_markup=main_keyboard())
            return
        except Exception:
            pass
    if await try_send_img(message, "profile.jpg", text, reply_markup=main_keyboard()):
        return
    await message.answer(text, reply_markup=main_keyboard())

# ================= ЛОКАЦИИ (хендлеры) =================
@dp.message(Command("шахты"))
@dp.message(F.text == "🗺 Шахты")
async def mines_handler(message: Message):
    user = ensure_user(message)
    cur_key = user.get("location_key") or "mine_1"
    lines = ["🗺 Локации шахт:\n"]
    for loc in LOCATIONS:
        if user["level"] >= loc["level"]:
            mark = "📍 " if loc["key"] == cur_key else "• "
            lines.append(f"{mark}{loc['name']} — {loc['desc']}")
        else:
            lines.append(f"🔒 {loc['name']} — откроется с {loc['level']} уровня")
    kb_rows = [[KeyboardButton(text=f"➡️ Сменить: {loc['name']}")]
               for loc in LOCATIONS if user["level"] >= loc["level"] and loc["key"] != cur_key]
    kb_rows.append([KeyboardButton(text="🔙 Назад")])
    kb = ReplyKeyboardMarkup(keyboard=kb_rows, resize_keyboard=True)
    sent = await try_send_img(message, "banner.jpg", "\n".join(lines))
    if sent:
        await message.answer("👆 Выбери локацию кнопкой ниже:", reply_markup=kb)
    else:
        await message.answer("\n".join(lines), reply_markup=kb)


# ================= ПЕРСОНАЖИ (хендлер) =================
CHAR_PAGES = {}
CHAR_PAGE_SIZE = 8

def char_page_view(uid):
    owned = get_user_characters(uid)
    mats = mats_get(uid)
    entries = []
    for key in owned:
        c = get_char(key)
        if c is None:
            entries.append({"key": None, "name": None, "st": 1,
                            "line": "• Персонаж из старой коллекции — бонус сохранён"})
            continue
        st = char_stars(uid, key)
        entries.append({"key": key, "name": c["name"], "st": st,
                        "line": char_list_line(c["name"], c["rar"], c["bonus"], st)})
    entries.sort(key=lambda e: -(get_char(e["key"]).get("bonus", 0) if e.get("key") else 0))
    pages = max(1, (len(entries) + CHAR_PAGE_SIZE - 1) // CHAR_PAGE_SIZE)
    page = max(0, min(CHAR_PAGES.get(uid, 0), pages - 1))
    CHAR_PAGES[uid] = page
    chunk = entries[page * CHAR_PAGE_SIZE:(page + 1) * CHAR_PAGE_SIZE]
    out = [f"🧙 ПЕРСОНАЖИ — стр. {page + 1}/{pages}",
           f"🧱 Обычные: {mats.get('mat_common', 0)}   🌀 Редкие: {mats.get('mat_rare', 0)}",
           f"💪 Суммарный бонус: +{char_bonus_percent_with_stars(uid)}% к добыче", ""]
    out.extend(e["line"] for e in chunk)
    if pages > 1:
        out += ["", "Кнопка ⭐ — прокачка персонажа за материалы."]
    rows = []
    for e in chunk:
        if e.get("key") and e["st"] < 5:
            rows.append([InlineKeyboardButton(text=f"⭐ {e['name']} ({e['st']}★)",
                                              callback_data=f"char:up:{e['key']}")])
    if pages > 1:
        nav = []
        if page > 0:
            nav.append(InlineKeyboardButton(text="◀️", callback_data=f"char:page:{page - 1}"))
        nav.append(InlineKeyboardButton(text=f"{page + 1}/{pages}", callback_data="noop"))
        if page < pages - 1:
            nav.append(InlineKeyboardButton(text="▶️", callback_data=f"char:page:{page + 1}"))
        rows.append(nav)
    return "\n".join(out), (InlineKeyboardMarkup(inline_keyboard=rows) if rows else None)


@dp.message(Command("персонажи"))
@dp.message(F.text == "🧙 Персонажи")
async def characters_handler(message: Message):
    uid = ensure_user(message)["user_id"]
    if not get_user_characters(uid):
        await message.answer("🧙 У тебя пока нет персонажей.\nКопай руду — с шансом ~3% за копку можно встретить персонажа, он даст постоянный бонус к добыче!", reply_markup=main_keyboard())
        return
    CHAR_PAGES[uid] = 0
    text, kb = char_page_view(uid)
    await message.answer(text, reply_markup=kb)


@dp.callback_query(F.data.startswith("char:page:"))
async def char_page_cb(cq: CallbackQuery):
    CHAR_PAGES[cq.from_user.id] = int(cq.data.split(":")[2])
    text, kb = char_page_view(cq.from_user.id)
    await cq.answer()
    await _edit(cq, text, kb)


@dp.callback_query(F.data.startswith("char:up:"))
async def char_up_cb(cq: CallbackQuery):
    uid = cq.from_user.id
    key = cq.data.split(":", 2)[2]
    c = get_char(key)
    if not c or key not in get_user_characters(uid):
        await cq.answer("Персонаж не найден", show_alert=True)
        return
    ok, msg = char_star_upgrade(uid, key, c["bonus"])
    await cq.answer(msg, show_alert=True)
    text, kb = char_page_view(uid)
    await _edit(cq, text, kb)


# ================= АВТОСБОРЩИК (хендлеры) =================# ================= АВТОСБОРЩИК (хендлеры) =================
def harvester_keyboard(user):
    lvl = user.get("auto_level") or 0
    rows = []
    if lvl > 0 and harvester_mins_left(user) == 0:
        rows.append([KeyboardButton(text="🤖 Собрать добычу")])
    if 0 < lvl < HARVESTER_MAX_LEVEL:
        rows.append([KeyboardButton(text="⬆️ Улучшить сборщик")])
    if lvl > 0 and harvester_mins_left(user) > 0:
        rows.append([KeyboardButton(text="⏩ Скипнуть ожидание")])
        if (user.get("time_skips", 0) or 0) >= 10:
            rows.append([KeyboardButton(text="⏩ Скипнуть ×10")])
    rows.append([KeyboardButton(text="🔙 Назад")])
    return ReplyKeyboardMarkup(keyboard=rows, resize_keyboard=True)

@dp.message(F.text == "🤖 Автосборщик")
async def harvester_handler(message: Message):
    user = ensure_user(message)
    lvl = user.get("auto_level") or 0
    if lvl <= 0:
        text = (f"🤖 Автосборщик — бот-шахтёр, который добывает руду одним кликом.\n"
                f"Он не копает сам по себе: раз в {HARVESTER_COOLDOWN_HOURS} часа ты жмёшь "
                f"«🤖 Собрать добычу» — и сразу получаешь руду как за "
                f"{harvester_minutes(1)} минут ручного фарма.\n"
                f"Каждый уровень добавляет ещё {HARVESTER_MINUTES_PER_LEVEL} минут фарма за клик "
                f"(ур. {HARVESTER_MAX_LEVEL} = {harvester_minutes(HARVESTER_MAX_LEVEL)} минут).\n\n"
                f"💳 Купить: в «🛒 Магазине» за {harvester_price(1)} монет.\n"
                f"💰 Твой баланс: {user['balance']} монет.")
    else:
        mins_left = harvester_mins_left(user)
        ready = "готов прямо сейчас!" if mins_left == 0 else f"через {mins_left // 60} ч. {mins_left % 60} мин."
        text = (f"🤖 Автосборщик: уровень {lvl}\n"
                f"⚡ Один клик = фарм за {harvester_minutes(lvl)} минут ручной копки\n"
                f"⏳ Сбор: {ready}\n")
        if lvl < HARVESTER_MAX_LEVEL:
            text += f"⬆️ Улучшение до ур. {lvl + 1}: {harvester_price(lvl + 1)} монет (баланс: {user['balance']})"
        else:
            text += "🏆 Это максимальный уровень!"
    await message.answer(text, reply_markup=harvester_keyboard(user))

@dp.message(F.text == "🤖 Собрать добычу")
async def harvester_collect_btn(message: Message):
    user = ensure_user(message)
    if not (user.get("auto_level") or 0):
        await message.answer("Сначала купи автосборщик в «🛒 Магазине».", reply_markup=main_keyboard())
        return
    mins_left = harvester_mins_left(user)
    if mins_left > 0:
        await message.answer(f"🤖 Сборщик ещё не готов. Следующий сбор через {mins_left // 60} ч. {mins_left % 60} мин.",
                             reply_markup=harvester_keyboard(user))
        return
    text = harvester_collect(user["user_id"])
    if not text:
        await message.answer("Не получилось собрать — попробуй ещё раз.", reply_markup=main_keyboard())
        return
    if not await try_send_img(message, "auto_mine.jpg", text, reply_markup=harvester_keyboard(user)):
        await message.answer(text, reply_markup=harvester_keyboard(user))

@dp.message(F.text == "⬆️ Улучшить сборщик")
async def harvester_upgrade(message: Message):
    user = ensure_user(message)
    lvl = user.get("auto_level") or 0
    if lvl >= HARVESTER_MAX_LEVEL:
        await message.answer("🤖 У тебя максимальный уровень сборщика!", reply_markup=main_keyboard())
        return
    price = harvester_price(lvl + 1)
    if user["balance"] < price:
        await message.answer(f"❌ Не хватает монет: нужно {price}, у тебя {user['balance']}.")
        return
    update_user(user["user_id"], balance=user["balance"] - price, auto_level=lvl + 1)
    await message.answer(
        f"✅ Автосборщик прокачан до уровня {lvl + 1}!\n"
        f"Теперь один клик приносит добычу как за {harvester_minutes(lvl + 1)} минут ручного фарма.\n"
        f"Следующее улучшение: {harvester_price(lvl + 2)} монет.",
        reply_markup=main_keyboard())

# ================= ЭКСПЕДИЦИИ (хендлеры) =================
EXP_TIER_BUTTONS = {
    "🌿 Лёгкая экспедиция": "easy",
    "⚔️ Средняя экспедиция": "medium",
    "🌋 Сложная экспедиция": "hard",
}

def expedition_keyboard_active():
    return ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text="🧳 Завершить экспедицию"), KeyboardButton(text="📊 Обновить статус")],
        [KeyboardButton(text="⏩ Скипнуть экспедицию")],
        [KeyboardButton(text="🔙 Назад")],
    ], resize_keyboard=True)

@dp.message(F.text == "🧭 Экспедиция")
async def expedition_handler(message: Message):
    user = ensure_user(message)
    uid = user["user_id"]
    if user.get("exp_tier"):
        text = expedition_text(uid) or ""
        await message.answer(text, reply_markup=expedition_keyboard_active())
        return
    team = expedition_team(uid)
    lines = ["🧭 ЭКСПЕДИЦИИ\n",
             "Отправь отряд персонажей за добычей — они копают сами, пока ты занят другим делом.\n"
             "Чем легендарнее персонажи — тем больше добычи, чем дольше идут — тем больше накопится.\n"
             "В пути отряд устаёт (🥵) и тратит еду (🍲): если хоть одна шкала дойдёт до пика — "
             "экспедиция провалится и привезёт только 25% добычи. Следи за статусом!\n"]
    if len(team) < 2:
        lines.append(f"⚠️ Нужно минимум 2 персонажа. У тебя {len(team)} — ловите новых в шахте и кейсе!")
        lines.append(f"⚔️ Текущая сила отряда: {sum(RARITY_POWER.get((c or {}).get('rar', 'обычный'), 1) for _, c in team)}")
    else:
        lines.append(f"⚔️ Сила отряда: {sum(RARITY_POWER.get((c or {}).get('rar', 'обычный'), 1) for _, c in team)}\n")
        lines.append("Выбери уровень похода:")
    rows = []
    for btn, key in EXP_TIER_BUTTONS.items():
        tier = EXP_TIERS[key]
        ok = len(team) >= 2 and user["level"] >= tier["level"]
        mark = "✅" if ok else "🔒"
        lines.append(f"{mark} {tier['name']} ⚡{tier['energy']} — добыча ×{tier['mult']:g}, нужно {tier['level']} ур. и 2+ персонажей"
                     + (f" от редких и выше" if tier["rar"] > 0 else " (все персонажи)"))
        if ok:
            rows.append([KeyboardButton(text=btn)])
    rows.append([KeyboardButton(text="🔙 Назад")])
    await message.answer("\n".join(lines),
                         reply_markup=ReplyKeyboardMarkup(keyboard=rows, resize_keyboard=True))

@dp.message(F.text.in_(EXP_TIER_BUTTONS.keys()))
async def expedition_start(message: Message):
    user = ensure_user(message)
    uid = user["user_id"]
    tier_key = EXP_TIER_BUTTONS[message.text]
    tier = EXP_TIERS[tier_key]
    if user.get("exp_tier"):
        await message.answer(expedition_text(uid), reply_markup=expedition_keyboard_active())
        return
    if user["level"] < tier["level"]:
        await message.answer(f"🔒 Нужен {tier['level']} уровень. У тебя {user['level']}.")
        return
    need_e = tier.get("energy", 1)
    charges, _ = mine_charges_sync(uid)
    if charges < need_e:
        await message.answer(f"⚡ Не хватает энергии (нужно {need_e}, есть {charges}).\n"
                             "Энергия копится сама: +1 каждые 30 мин — тратится только на походы и башню, копать можно без неё.")
        return
    team = [c for c, ch in expedition_team(uid)
            if RARITY_ORDER.index((ch or {}).get("rar", "обычный")) >= tier["rar"]]
    if len(team) < 2:
        await message.answer(f"❌ Для похода «{tier['name']}» нужно минимум 2 подходящих персонажа "
                             f"(подходят: {'все' if tier['rar'] == 0 else 'от ' + RARITY_ORDER[tier['rar']] + ' и выше'}).")
        return
    update_user(uid, exp_tier=tier_key, exp_start=datetime.now().isoformat(),
                mine_charges=charges - need_e)
    await message.answer(
        f"🧭 Отряд из {len(team)} персонажей отправился в поход «{tier['name']}» (⚡ −{need_e}, осталось {charges - need_e}/{MINE_MAX_CHARGES})!\n"
        f"⚔️ Сила отряда: {sum(RARITY_POWER.get((get_char(c) or {}).get('rar', 'обычный'), 1) for c in team)}\n"
        f"Добыча копится в реальном времени — смотри «📊 Обновить статус».\n"
        f"🥵 Усталость и 🍲 еда растут со временем: не забудь забрать отряд, "
        f"пока шкалы не дошли до пика!",
        reply_markup=expedition_keyboard_active())

@dp.message(F.text == "📊 Обновить статус")
async def expedition_status_btn(message: Message):
    user = ensure_user(message)
    text = expedition_text(user["user_id"])
    if not text:
        await message.answer("Экспедиция не идёт. Выбери поход в меню «🧭 Экспедиция».", reply_markup=main_keyboard())
        return
    await message.answer(text, reply_markup=expedition_keyboard_active())

@dp.message(F.text == "🧳 Завершить экспедицию")
async def expedition_collect(message: Message):
    user = ensure_user(message)
    uid = user["user_id"]
    prog = expedition_progress(uid)
    if not prog:
        await message.answer("Экспедиция не идёт. Выбери поход в меню «🧭 Экспедиция».", reply_markup=main_keyboard())
        return
    if prog["hours"] * 60 < EXP_MIN_MINUTES:
        left = int(EXP_MIN_MINUTES - prog["hours"] * 60)
        await message.answer(f"⏳ Отряд только вышел из лагеря! Забрать добычу можно через {left} мин.")
        return
    full = not prog["failed"]
    res = expedition_finish(uid, full=full)
    if not res:
        await message.answer("Не получилось завершить — попробуй ещё раз.")
        return
    prog, gained, coins, total_xp = res
    tier = prog["tier"]
    if full:
        head = f"🧳 Отряд вернулся из похода «{tier['name']}»!"
    else:
        head = (f"❌ Экспедиция «{tier['name']}» провалилась (усталость/еда на пике).\n"
                f"Отряд еле добрался домой и привёз только {int(EXP_FAIL_SHARE * 100)}% накопленного.")
    text = head + "\n\n📦 Добыча:"
    for k in ORE_KEYS:
        if gained.get(k):
            text += f"\n   {ORES[k]['name']} × {gained[k]}"
    text += f"\n💰 Монет: +{coins}\n📈 Опыт: +{total_xp}"
    text += _EXP_MATS_NOTE
    await message.answer(text, reply_markup=main_keyboard())

@dp.message(F.text == "⏩ Скипнуть экспедицию")
async def expedition_skip(message: Message):
    user = ensure_user(message)
    uid = user["user_id"]
    prog = expedition_progress(uid)
    if not prog:
        await message.answer("Экспедиция не идёт — скиповать нечего.", reply_markup=main_keyboard())
        return
    if (user.get("time_skips", 0) or 0) <= 0:
        await message.answer(f"❌ Нет скипов времени! Купи в «🛒 Магазине» за {TIME_SKIP_PRICE} монет.")
        return
    update_user(uid, time_skips=(user.get("time_skips", 0) or 0) - 1)
    res = expedition_finish(uid, full=True)
    prog, gained, coins, total_xp = res
    tier = prog["tier"]
    text = (f"⏩ Скип времени! Часы промотаны — отряд мгновенно вернулся из похода «{tier['name']}» "
            f"с полной добычей:\n\n📦 Добыча:")
    for k in ORE_KEYS:
        if gained.get(k):
            text += f"\n   {ORES[k]['name']} × {gained[k]}"
    text += f"\n💰 Монет: +{coins}\n📈 Опыт: +{total_xp}"
    text += _EXP_MATS_NOTE
    await message.answer(text, reply_markup=main_keyboard())

# ================= СКИП ВРЕМЕНИ (хендлер) =================
@dp.message(F.text == "⏩ Скип времени")
async def skip_menu(message: Message):
    user = ensure_user(message)
    uid = user["user_id"]
    n = user.get("time_skips", 0) or 0
    text = (f"⏩ Скип времени: {n} шт.\n\n"
            f"Скип мгновенно:\n• завершает идущую экспедицию с ПОЛНОЙ наградой;\n"
            f"• заряжает автосборщик (сбор доступен сразу).\n"
            f"Покупается в «🛒 Магазине» за {TIME_SKIP_PRICE} монет, "
            f"падает из кейса и с бонуса (но не из копания).")
    rows = [[KeyboardButton(text="⏩ Купить скип времени")]]
    if user.get("exp_tier"):
        rows.append([KeyboardButton(text="⏩ Скипнуть экспедицию")])
    if (user.get("auto_level") or 0) > 0 and harvester_mins_left(user) > 0:
        rows.append([KeyboardButton(text="⏩ Скипнуть ожидание")])
        if (user.get("time_skips", 0) or 0) >= 10:
            rows.append([KeyboardButton(text="⏩ Скипнуть ×10")])
    rows.append([KeyboardButton(text="🔙 Назад")])
    await message.answer(text, reply_markup=ReplyKeyboardMarkup(keyboard=rows, resize_keyboard=True))

@dp.message(F.text == "⏩ Скипнуть ожидание")
async def skip_wait(message: Message):
    user = ensure_user(message)
    uid = user["user_id"]
    if not (user.get("auto_level") or 0):
        await message.answer("Сначала купи автосборщик в «🛒 Магазине».", reply_markup=main_keyboard())
        return
    if harvester_mins_left(user) == 0:
        await message.answer("Сборщик и так готов — жми «🤖 Собрать добычу»!", reply_markup=harvester_keyboard(user))
        return
    if (user.get("time_skips", 0) or 0) <= 0:
        await message.answer(f"❌ Нет скипов времени! Купи в «🛒 Магазине» за {TIME_SKIP_PRICE} монет.")
        return
    update_user(uid, time_skips=(user.get("time_skips", 0) or 0) - 1, auto_last_at=None)
    await message.answer("⏩ Скип использован! Сборщик заряжен — жми «🤖 Собрать добычу».",
                         reply_markup=harvester_keyboard(user))

@dp.message(F.text == "⏩ Скипнуть ×10")
async def skip10_btn(message: Message):
    user = ensure_user(message)
    uid = user["user_id"]
    if not (user.get("auto_level") or 0):
        await message.answer("Сначала купи автосборщик.", reply_markup=main_keyboard())
        return
    skips = user.get("time_skips", 0) or 0
    if skips < 1:
        await message.answer("❌ Нет скипов времени! Купи в «🛒 Магазине».", reply_markup=main_keyboard())
        return
    n, done, last = min(10, skips), 0, None
    for _ in range(n):
        update_user(uid, auto_last_at=None)
        res = harvester_collect(uid)
        if res is None:
            break
        done += 1
        last = res
    if done:
        update_user(uid, time_skips=skips - done)
    await message.answer(f"⏩ Скипов потрачено: {done} — мгновенно выполнено сборов: {done}, вся добыча в рюкзаке!\n\n" + (last or ""),
                         reply_markup=harvester_keyboard(get_user(uid)))

@dp.message(F.text == "🎟 Промокод")
async def promo_button(message: Message):
    await message.answer("🎟 Напиши промокод так:\n/промокод ТВОЙКОД")

# ================= ПАНЕЛЬ: ВХОД БЕЗ КОДА (И ПО КОДУ — ЗАПАСНОЙ) =================

@dp.message(Command("panel"))
@dp.message(F.text == "📱 Приложение")
@dp.message(F.text == "🖥 Панель")
async def panel_cmd(message: Message):
    ensure_user(message)
    if PANEL_URL:
        # Вход без кода: сразу выдаём личную ссылку с токеном сессии
        token = secrets.token_hex(16)
        SESSIONS[token] = {
            "user_id": message.from_user.id,
            "expires_at": datetime.now() + timedelta(hours=SESSION_LIFETIME_HOURS),
        }
        url = PANEL_URL.rstrip("/") + "/panel?token=" + token
        kb = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="🌐 Открыть в браузере", url=url)],
            [InlineKeyboardButton(text="📱 Открыть игру (Mini App)", web_app=WebAppInfo(url=PANEL_URL))],
        ])
        await message.answer(
            "📱 Приложение готово! Жми кнопку — откроется игра без всяких кодов.\n"
            "Ссылка действует 12 часов, никому её не пересылай.",
            reply_markup=kb
        )
    else:
        # Запасной вариант: если PANEL_URL не задан — вход по коду
        code = generate_login_code(message.from_user.id)
        await message.answer(
            f"🔐 Код для входа в приложение: <b>{code}</b>\n\n"
            f"⏳ Действует {CODE_LIFETIME_MINUTES} минут, одноразовый.\n"
            f"🌐 Введи его на странице панели.\n\n"
            f"💡 Совет: задай переменную PANEL_URL на App — тогда приложение будет открываться сразу по кнопке, без кода.",
            parse_mode="HTML"
        )

@dp.message(F.text == "🔙 Назад")
async def back_to_main(message: Message):
    admin_pending.pop(message.from_user.id, None)
    await message.answer("Главное меню:", reply_markup=main_keyboard())

# ================= АДМИН-ПАНЕЛЬ =================

@dp.message(Command("admin"))
@dp.message(F.text == "⚙️ Админ")
async def admin_panel(message: Message):
    if not is_admin(message.from_user.id):
        await message.answer("❌ У тебя нет прав администратора!")
        return
    await message.answer("🛠 Админ-панель. Выбирай действие кнопкой — бот всё спросит сам:", reply_markup=admin_keyboard())

@dp.message(Command("give"))
async def cmd_give(message: Message):
    if not is_admin(message.from_user.id):
        return
    args = message.text.split()
    if len(args) != 4:
        await message.answer("❌ Формат: /give <ID_игрока> <тип> <количество>\nТипы: money, xp, ore_stone, ore_iron, ore_copper, ore_gold, harvester, time_skips")
        return
    try:
        target_id, amount = int(args[1]), int(args[3])
        item_type = args[2]
    except ValueError:
        await message.answer("❌ ID и количество должны быть числами.")
        return
    user = get_user(target_id)
    if not user:
        await message.answer("❌ Игрок не найден в базе.")
        return
    if item_type == "money":
        update_user(target_id, balance=user["balance"] + amount)
        await message.answer(f"✅ Выдано {amount} монет игроку {target_id}")
    elif item_type == "xp":
        update_user(target_id, xp=user["xp"] + amount)
        await message.answer(f"✅ Выдано {amount} опыта игроку {target_id}")
    elif item_type in ("ore_stone", "ore_iron", "ore_copper", "ore_gold"):
        update_user(target_id, **{item_type: user[item_type] + amount})
        await message.answer(f"✅ Выдано {amount} шт. руды игроку {target_id}")
    elif item_type == "harvester":
        lvl = min(HARVESTER_MAX_LEVEL, max(1, amount))
        update_user(target_id, auto_level=lvl, auto_last_at=user.get("auto_last_at") or datetime.now().isoformat())
        await message.answer(f"✅ Игроку {target_id} выдан автосборщик ур. {lvl}")
    elif item_type == "time_skips":
        update_user(target_id, time_skips=(user.get("time_skips", 0) or 0) + amount)
        await message.answer(f"✅ Выдано {amount} скипов времени игроку {target_id}")
    else:
        await message.answer("❌ Неизвестный тип предмета.")

@dp.message(Command("reset"))
async def cmd_reset(message: Message):
    if not is_admin(message.from_user.id):
        return
    args = message.text.split()
    if len(args) != 2:
        await message.answer("❌ Формат: /reset <ID_игрока>")
        return
    try:
        target_id = int(args[1])
    except ValueError:
        await message.answer("❌ ID должен быть числом.")
        return
    if not get_user(target_id):
        await message.answer("❌ Игрок не найден.")
        return
    update_user(target_id, balance=0, xp=0, level=1, pickaxe_key="wood",
                ore_stone=0, ore_iron=0, ore_copper=0, ore_gold=0,
                ore_silver=0, ore_ruby=0, ore_diamond=0, ore_mithril=0,
                auto_level=0, mine_charges=None, mine_charge_ts=None,
                last_mine_at=None, last_bonus_at=None,
                last_case_at=None, jackpot_discount=0, jackpot_until=None,
                location_key="mine_1")
    await message.answer(f"🗑 Прогресс игрока {target_id} сброшен.")

@dp.message(Command("set_config"))
async def cmd_set_config(message: Message):
    if not is_admin(message.from_user.id):
        return
    args = message.text.split()
    if len(args) != 3:
        await message.answer("❌ Формат: /set_config <ключ> <значение>\nКлючи: mine_cooldown, bonus_amount, bonus_hours, case_hours")
        return
    try:
        value = int(args[2])
    except ValueError:
        await message.answer("❌ Значение должно быть числом.")
        return
    set_setting(args[1], value)
    await message.answer(f"✅ Настройка '{args[1]}' установлена в {value}")

@dp.message(Command("set_price"))
async def cmd_set_price(message: Message):
    if not is_admin(message.from_user.id):
        return
    args = message.text.split()
    if len(args) != 3:
        await message.answer("❌ Формат: /set_price <ore_key> <price>\nКлючи: stone, iron, copper, gold")
        return
    try:
        price = int(args[2])
    except ValueError:
        await message.answer("❌ Цена должна быть числом.")
        return
    if args[1] not in ORES:
        await message.answer("❌ Неверная руда.")
        return
    set_ore_price(args[1], price)
    await message.answer(f"✅ Цена руды '{args[1]}' установлена в {price}")

@dp.message(Command("stats"))
async def cmd_stats(message: Message):
    if not is_admin(message.from_user.id):
        return
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM users")
    total_users = cur.fetchone()[0]
    cur.execute("SELECT SUM(balance) FROM users")
    total_money = cur.fetchone()[0] or 0
    cur.execute("SELECT AVG(level) FROM users")
    avg_level = cur.fetchone()[0] or 0
    conn.close()
    await message.answer(
        "📊 Статистика бота\n\n"
        f"👥 Всего игроков: {total_users}\n"
        f"💰 Всего денег в экономике: {total_money}\n"
        f"🏅 Средний уровень: {avg_level:.2f}"
    )

@dp.message(F.text == "📊 Статистика")
async def adm_stats_btn(message: Message):
    if is_admin(message.from_user.id):
        await cmd_stats(message)

@dp.message(F.text == "👥 Выдать")
async def adm_give_start(message: Message):
    if not is_admin(message.from_user.id):
        return
    admin_pending[message.from_user.id] = {"step": "give_id"}
    await message.answer("👥 Напиши ID игрока, которому выдать (число).")

@dp.message(F.text == "🗑 Сброс игрока")
async def adm_reset_start(message: Message):
    if not is_admin(message.from_user.id):
        return
    admin_pending[message.from_user.id] = {"step": "reset_id"}
    await message.answer("🗑 Напиши ID игрока, которого сбросить.")

@dp.message(F.text == "⚙️ Настройка")
async def adm_config_start(message: Message):
    if not is_admin(message.from_user.id):
        return
    admin_pending[message.from_user.id] = {"step": "cfg_key"}
    await message.answer("⚙️ Напиши ключ настройки:\nmine_cooldown, bonus_amount, bonus_hours, case_hours")

@dp.message(F.text == "💎 Цена руды")
async def adm_price_start(message: Message):
    if not is_admin(message.from_user.id):
        return
    admin_pending[message.from_user.id] = {"step": "price_ore"}
    await message.answer("💎 Напиши руду: stone, iron, copper или gold")

@dp.message(F.text == "⛏️ Выдать кирку")
async def adm_pick_start(message: Message):
    if not is_admin(message.from_user.id):
        return
    admin_pending[message.from_user.id] = {"step": "pick_id"}
    await message.answer("⛏️ Напиши ID игрока, которому выдать кирку.")

@dp.message(F.text == "🎭 Выдать персонажа")
async def adm_char_start(message: Message):
    if not is_admin(message.from_user.id):
        return
    admin_pending[message.from_user.id] = {"step": "char_id"}
    await message.answer("🎭 Напиши ID игрока, которому выдать персонажа.")

@dp.message(F.text == "👑 Админка")
async def adm_admin_start(message: Message):
    if not is_admin(message.from_user.id):
        return
    admins = sorted(set(list_admins()) | ADMIN_IDS)
    extra = f"\nСейчас админы: {', '.join(map(str, admins))}" if admins else ""
    admin_pending[message.from_user.id] = {"step": "adm_id"}
    await message.answer(f"👑 Напиши ID игрока.{extra}")

@dp.message(F.text)
async def admin_steps(message: Message):
    state = admin_pending.get(message.from_user.id)
    if not state:
        raise SkipHandler  # нет активного диалога — пусть обрабатывает запасной хендлер
    text = message.text.strip()
    if text in ("🔙 Назад", "отмена"):
        admin_pending.pop(message.from_user.id, None)
        await message.answer("Действие отменено.", reply_markup=main_keyboard())
        return
    step = state["step"]

    if step == "give_id":
        if not text.isdigit():
            await message.answer("❌ ID должен быть числом. Напиши заново или «отмена».")
            return
        state["give_id"] = int(text)
        state["step"] = "give_type"
        await message.answer("Что выдать? Напиши одно из: money, xp, level, auto, charges, ore_stone, ore_iron, ore_copper, ore_gold")
        return

    if step == "give_type":
        types = ("money", "xp", "level", "auto", "charges", "ore_stone", "ore_iron", "ore_copper", "ore_gold")
        if text not in types:
            await message.answer("❌ Напиши одно из: money, xp, level, auto, charges, ore_stone, ore_iron, ore_copper, ore_gold")
            return
        state["give_type"] = text
        state["step"] = "give_amount"
        await message.answer("Теперь напиши количество (число). Для level и auto это уровень.")
        return

    if step == "give_amount":
        if not text.isdigit():
            await message.answer("❌ Количество должно быть числом. Напиши заново.")
            return
        target_id, item_type, amount = state["give_id"], state["give_type"], int(text)
        user = get_user(target_id)
        if not user:
            admin_pending.pop(message.from_user.id, None)
            await message.answer("❌ Игрок не найден в базе.")
            return
        if item_type == "money":
            update_user(target_id, balance=user["balance"] + amount)
        elif item_type == "xp":
            update_user(target_id, xp=user["xp"] + amount)
        elif item_type == "level":
            update_user(target_id, level=max(1, amount))
        elif item_type == "auto":
            update_user(target_id, auto_level=max(user.get("auto_level") or 0, amount))
        elif item_type == "charges":
            update_user(target_id, mine_charges=max(0, min(999, amount)))
        else:
            update_user(target_id, **{item_type: user[item_type] + amount})
        admin_pending.pop(message.from_user.id, None)
        await message.answer(f"✅ Готово! Игроку {target_id} выдано: {amount} ({item_type}).", reply_markup=admin_keyboard())
        return

    if step == "reset_id":
        if not text.isdigit():
            await message.answer("❌ ID должен быть числом. Напиши заново или «отмена».")
            return
        target_id = int(text)
        if not get_user(target_id):
            admin_pending.pop(message.from_user.id, None)
            await message.answer("❌ Игрок не найден.")
            return
        update_user(target_id, balance=0, xp=0, level=1, pickaxe_key="wood",
                    ore_stone=0, ore_iron=0, ore_copper=0, ore_gold=0,
                    ore_silver=0, ore_ruby=0, ore_diamond=0, ore_mithril=0,
                    auto_level=0, mine_charges=None, mine_charge_ts=None,
                    last_mine_at=None, last_bonus_at=None,
                    last_case_at=None, jackpot_discount=0, jackpot_until=None,
                    location_key="mine_1")
        admin_pending.pop(message.from_user.id, None)
        await message.answer(f"🗑 Прогресс игрока {target_id} сброшен.", reply_markup=admin_keyboard())
        return

    if step == "cfg_key":
        if text not in ("mine_cooldown", "bonus_amount", "bonus_hours", "case_hours"):
            await message.answer("❌ Напиши один из ключей: mine_cooldown, bonus_amount, bonus_hours, case_hours")
            return
        state["cfg_key"] = text
        state["step"] = "cfg_value"
        await message.answer("Теперь напиши новое значение (число).")
        return

    if step == "cfg_value":
        if not text.isdigit():
            await message.answer("❌ Значение должно быть числом. Напиши заново.")
            return
        set_setting(state["cfg_key"], int(text))
        admin_pending.pop(message.from_user.id, None)
        await message.answer(f"✅ Настройка «{state['cfg_key']}» = {text}", reply_markup=admin_keyboard())
        return

    if step == "price_ore":
        if text not in ORES:
            await message.answer("❌ Напиши: stone, iron, copper или gold")
            return
        state["ore"] = text
        state["step"] = "price_value"
        await message.answer(f"Теперь напиши новую цену руды «{text}» (число).")
        return

    if step == "price_value":
        if not text.isdigit():
            await message.answer("❌ Цена должна быть числом. Напиши заново.")
            return
        set_ore_price(state["ore"], int(text))
        admin_pending.pop(message.from_user.id, None)
        await message.answer(f"✅ Цена «{state['ore']}» = {text} монет", reply_markup=admin_keyboard())
        return

    if step == "pick_id":
        if not text.isdigit():
            await message.answer("❌ ID должен быть числом. Напиши заново или «отмена».")
            return
        if not get_user(int(text)):
            admin_pending.pop(message.from_user.id, None)
            await message.answer("❌ Игрок не найден в базе.", reply_markup=admin_keyboard())
            return
        state["pick_id"] = int(text)
        state["step"] = "pick_key"
        await message.answer("Ключ кирки: wood, stone, iron, gold, diamond, mithril, ruby, legendary")
        return

    if step == "pick_key":
        if text not in PICKAXE_BY_KEY:
            await message.answer("❌ Нет такой кирки. Ключи: wood, stone, iron, gold, diamond, mithril, ruby, legendary")
            return
        update_user(state["pick_id"], pickaxe_key=text)
        admin_pending.pop(message.from_user.id, None)
        await message.answer(f"⛏️ Игроку {state['pick_id']} выдана кирка: {PICKAXE_BY_KEY[text]['name']}", reply_markup=admin_keyboard())
        return

    if step == "char_id":
        if not text.isdigit():
            await message.answer("❌ ID должен быть числом. Напиши заново или «отмена».")
            return
        if not get_user(int(text)):
            admin_pending.pop(message.from_user.id, None)
            await message.answer("❌ Игрок не найден в базе.", reply_markup=admin_keyboard())
            return
        state["char_id"] = int(text)
        state["step"] = "char_key"
        await message.answer("Ключ персонажа, например: podrugi, kazuya, luffy, jinwoo, gojo, king, simon, alucard, mob")
        return

    if step == "char_key":
        key = text.lower().strip()
        c = get_char(key)
        if not c:
            await message.answer("❌ Нет такого персонажа. Примеры: podrugi, kazuya, luffy, jinwoo, gojo, king, simon, alucard, mob")
            return
        add_user_character(state["char_id"], key)
        admin_pending.pop(message.from_user.id, None)
        await message.answer(f"🎭 Игроку {state['char_id']} выдан персонаж: {c['name']} (+{c['bonus']}%)", reply_markup=admin_keyboard())
        return

    if step == "adm_id":
        if not text.isdigit():
            await message.answer("❌ ID должен быть числом. Напиши заново или «отмена».")
            return
        state["adm_id"] = int(text)
        state["step"] = "adm_action"
        await message.answer("Теперь напиши «выдать» или «снять».")
        return

    if step == "adm_action":
        act = text.lower().strip()
        if act not in ("выдать", "снять"):
            await message.answer("❌ Напиши «выдать» или «снять».")
            return
        uid = state["adm_id"]
        admin_pending.pop(message.from_user.id, None)
        if act == "выдать":
            if not get_user(uid):
                await message.answer("❌ Игрок не найден в базе.", reply_markup=admin_keyboard())
                return
            grant_admin(uid)
            await message.answer(f"👑 Игрок {uid} теперь админ.", reply_markup=admin_keyboard())
        else:
            if uid in ADMIN_IDS:
                await message.answer("❌ Это главный админ (вшит в код) — его снять нельзя.", reply_markup=admin_keyboard())
            else:
                revoke_admin(uid)
                await message.answer(f"👑 Админка снята с {uid}.", reply_markup=admin_keyboard())
        return

# ================= РУССКИЕ КОМАНДЫ (СЛЭШ) =================

@dp.message(Command("копать"))
async def cmd_ru_mine(message: Message): await mine_action(message)
@dp.message(Command("профиль"))
async def cmd_ru_profile(message: Message): await profile(message)
@dp.message(Command("продать"))
async def cmd_ru_sell(message: Message): await sell_ore(message)
@dp.message(Command("бонус"))
async def cmd_ru_bonus(message: Message): await bonus_action(message)
@dp.message(Command("кейс"))
async def cmd_ru_case(message: Message): await open_case(message)
@dp.message(Command("топ"))
async def cmd_ru_top(message: Message): await top_players(message)
@dp.message(Command("магазин"))
async def cmd_ru_shop(message: Message): await shop(message)
@dp.message(Command("рулетка"))
async def cmd_ru_roulette(message: Message): await roulette_start(message)
@dp.message(Command("история"))
async def cmd_ru_history(message: Message): await purchase_history_cmd(message)
@dp.message(Command("скидка"))
async def cmd_ru_discount(message: Message): await show_discount(message)
@dp.message(Command("возврат"))
async def cmd_ru_refund(message: Message): await refund_last_purchase(message)
@dp.message(Command("выдать"))
async def cmd_ru_give(message: Message): await cmd_give(message)
@dp.message(Command("сброс"))
async def cmd_ru_reset(message: Message): await cmd_reset(message)
@dp.message(Command("настройка"))
async def cmd_ru_config(message: Message): await cmd_set_config(message)
@dp.message(Command("цена"))
async def cmd_ru_price(message: Message): await cmd_set_price(message)
@dp.message(Command("статистика"))
async def cmd_ru_stats(message: Message): await cmd_stats(message)
@dp.message(Command("передать2"))
async def cmd_ru_transfer2(message: Message): await cmd_transfer(message)
@dp.message(Command("промокод2"))
async def cmd_ru_promo2(message: Message): await cmd_promo(message)

@dp.message(Command("команды"))
async def cmd_ru_help(message: Message): await cmd_help(message)

# ================= ЗАПАСНОЙ ТЕКСТОВЫЙ ХЕНДЛЕР (САМЫЙ ПОСЛЕДНИЙ) =================


# ================= ЕЖЕДНЕВНЫЕ ЗАДАНИЯ + ОБЩИЕ ЯДРА (бот и панель) =================

QUEST_GOALS = {"mine": 20, "sell": 3, "spin": 5}
QUEST_REWARD = 6500
QUEST_TITLES = {
    "mine": "⛏️ Накопать руды 20 раз",
    "sell": "💰 Продать руду 3 раза",
    "spin": "🎲 Крутить рулетку 5 раз",
}

def quest_refresh(user):
    today = datetime.now().strftime("%Y-%m-%d")
    if user.get("q_date") != today:
        update_user(user["user_id"], q_date=today, q_mine=0, q_sell=0, q_spin=0, q_claimed=0)
        user = get_user(user["user_id"])
    return user

def bump_quest(user_id, key):
    col = {"mine": "q_mine", "sell": "q_sell", "spin": "q_spin"}.get(key)
    if not col:
        return
    user = get_user(user_id)
    if not user or user.get("q_date") != datetime.now().strftime("%Y-%m-%d"):
        return
    with db_lock:
        conn = get_conn()
        conn.execute(f"UPDATE users SET {col} = {col} + 1 WHERE user_id = ?", (user_id,))
        conn.commit()
        conn.close()

def quests_text(user_id):
    user = get_user(user_id)
    if not user:
        return "Сначала запусти бота через /start"
    user = quest_refresh(user)
    all_done = True
    lines = ["🎯 Ежедневные задания (обновляются каждый день):\n"]
    for k, goal in QUEST_GOALS.items():
        cnt = min(int(user.get(f"q_{k}") or 0), goal)
        lines.append(f"{QUEST_TITLES[k]} — {cnt}/{goal} {'✅' if cnt >= goal else '⬜'}")
        if cnt < goal:
            all_done = False
    lines.append(f"\n🎁 Награда за все задания: {int(QUEST_REWARD * eco_mult(get_user(user_id)))} монет")
    if all_done and not user.get("q_claimed"):
        lines.append("Жми «🎁 Забрать награду»!")
    elif all_done:
        lines.append("Награда за сегодня получена ✅ Новые задания — завтра!")
    return "\n".join(lines)

def claim_quests(user_id):
    user = quest_refresh(get_user(user_id))
    if not user:
        return None, "Сначала запусти бота через /start"
    if not all(min(int(user.get(f"q_{k}") or 0), g) >= g for k, g in QUEST_GOALS.items()):
        return None, "Задания ещё не все выполнены — копай, продавай и крути рулетку!"
    if user.get("q_claimed"):
        return None, "Награда за сегодня уже получена ✅"
    q_reward = int(QUEST_REWARD * eco_mult(get_user(user_id)))
    crystals_add(user_id, 1)
    update_user(user_id, balance=user["balance"] + q_reward, q_claimed=1)
    return q_reward, f"🎉 Все задания выполнены! Награда: +{q_reward} монет!\n💎 +1 кристалл за все задания!"

# --- Ядро кейса (бот + панель) ---
def perform_case(user_id):
    user = get_user(user_id)
    if not user:
        return None, "Сначала запусти бота через /start"
    if not can_case(user):
        hours, minutes = hours_until_case(user)
        return None, f"📦 Кейс уже открыт! Следующий — через {hours} ч. {minutes} мин."
    update_user(user_id, last_case_at=datetime.now().isoformat())
    roll = random.uniform(0, 100)
    cumulative = 0.0
    reward = CASE_REWARDS[-1]
    for r in CASE_REWARDS:
        cumulative += r["chance"]
        if roll < cumulative:
            reward = r
            break
    user = get_user(user_id)
    if reward["type"] == "money":
        scaled = int(reward["value"] * eco_mult(user))
        new_balance = user["balance"] + scaled
        update_user(user_id, balance=new_balance)
        result = f"📦 Из кейса выпало: {scaled if reward['type'] == 'money' else reward['name']}!\n💰 Баланс: {new_balance} монет"
    elif reward["type"] == "xp":
        new_level, levelups = add_xp_and_level_up(user_id, user, reward["value"])
        result = f"📦 Из кейса выпало: {reward['name']}!"
        if levelups > 0:
            result += f"\n🎉 Бонусно прокачался до {new_level} уровня!"
    elif reward["type"] == "ore":
        upd, parts = {}, []
        for key in ("silver", "gold", "ruby", "diamond"):
            if random.random() < 0.6:
                cnt = random.randint(2, 5)
                upd[f"ore_{key}"] = user.get(f"ore_{key}", 0) + cnt
                parts.append(f"{ORES[key]['name']} × {cnt}")
        if not parts:
            upd["ore_copper"] = user.get("ore_copper", 0) + 5
            parts.append(f"{ORES['copper']['name']} × 5")
        update_user(user_id, **upd)
        result = "📦 Из кейса выпала пачка руды:\n" + "\n".join("• " + p for p in parts)
    elif reward["type"] == "skip":
        update_user(user_id, time_skips=(user.get("time_skips", 0) or 0) + reward["value"])
        result = f"📦 Из кейса выпал ⏩ Скип времени! Всего у тебя: {(user.get('time_skips', 0) or 0) + reward['value']} шт."
    elif reward["type"] == "char":
        char_line = try_grant_random_character(user_id)
        if char_line:
            result = "📦 В кейсе что-то блеснуло..." + char_line
        else:
            new_balance = user["balance"] + 2000
            update_user(user_id, balance=new_balance)
            result = f"📦 Коллекция уже полная! Вместо персонажа: +2000 монет.\n💰 Баланс: {new_balance} монет"
    elif reward["type"] in ("mat_common", "mat_rare"):
        mats_add(user_id, reward["type"], reward["value"])
        result = f"📦 Из кейса выпало: {MATS_NAMES[reward['type']]} × {reward['value']}!"
    else:
        until = datetime.now() + timedelta(hours=JACKPOT_VALID_HOURS)
        update_user(user_id, jackpot_discount=JACKPOT_DISCOUNT, jackpot_until=until.isoformat())
        result = (
            f"📦 Из кейса выпало: {reward['name']}\n\n"
            f"💥 Твой следующий дроп в магазине будет со скидкой {JACKPOT_DISCOUNT}!\n"
            f"Действует до: {until.strftime('%d.%m.%Y %H:%M')}\n"
            f"Успей купить кирку в «🛒 Магазине»!"
        )
    if random.random() < 0.12:
        crystals_add(user_id, 1)
        result += "\n💎 +1 кристалл из кейса!"
    result += f"\n\n⏰ Следующий кейс — через {get_setting('case_hours', CASE_COOLDOWN_HOURS)} ч."
    return reward, result

def perform_spin(user_id, bet):
    user = get_user(user_id)
    if not user:
        return None, "Сначала запусти бота через /start", None
    if user["level"] < ROULETTE_MIN_LEVEL:
        return None, f"🔒 Рулетка откроется с {ROULETTE_MIN_LEVEL} уровня. Твой уровень: {user['level']}.", None
    if not (ROULETTE_MIN_BET <= bet <= ROULETTE_MAX_BET):
        return None, f"Ставка должна быть от {ROULETTE_MIN_BET} до {ROULETTE_MAX_BET} монет.", None
    if user["balance"] < bet:
        return None, f"Не хватает монет! У тебя {user['balance']}, а нужно {bet}.", None
    roll = random.random()
    cumulative = 0.0
    sector = ROULETTE_SECTORS[-1]
    for s in ROULETTE_SECTORS:
        cumulative += s["chance"]
        if roll < cumulative:
            sector = s
            break
    win = int(bet * sector["mult"])
    delta = win - bet
    new_balance = user["balance"] + delta
    update_user(user_id, balance=new_balance)
    bump_quest(user_id, "spin")
    result = f"🎯 Колесо остановилось!\n\n{sector['name']}"
    if delta > 0:
        result += f"\n\n🎉 Ставка {bet} → выигрыш {win} монет!\n📈 Прибыль: +{delta}"
    elif delta == 0:
        result += f"\n\n⚪ Ставка {bet} вернулась на место."
    else:
        result += f"\n\n💀 Ставка {bet} сгорела."
    result += f"\n\n💰 Баланс: {new_balance} монет"
    return sector, result, delta

# --- Ядро бонуса (для панели) ---
def perform_bonus_core(user_id):
    user = get_user(user_id)
    if not user:
        return None, "Сначала запусти бота через /start"
    if not can_bonus(user):
        hours, minutes = hours_until_bonus(user)
        return None, f"Бонус через {hours} ч {minutes} мин"
    amount = int(random.randint(3000, 8000) * eco_mult(user))
    upd = {"balance": user["balance"] + amount, "last_bonus_at": datetime.now().isoformat()}
    extra = ""
    if random.random() < 0.10:
        parts = []
        for key in ("iron", "copper", "silver", "gold"):
            if random.random() < 0.5:
                cnt = random.randint(1, 3)
                upd[f"ore_{key}"] = user.get(f"ore_{key}", 0) + cnt
                parts.append(f"{ORES[key]['name']} × {cnt}")
        if parts:
            extra = "\n🎒 В придачу руда: " + ", ".join(parts)
    char_line = ""
    if random.random() < 0.015:
        char_line = try_grant_random_character(user_id)
    skip_line = ""
    if random.random() < 0.05:
        skip_line = "\n⏩ Бонусный скип времени!"
        with db_lock:
            conn = get_conn()
            conn.execute("UPDATE users SET time_skips = COALESCE(time_skips, 0) + 1 WHERE user_id = ?", (user_id,))
            conn.commit()
            conn.close()
    crystals_add(user_id, 1)
    update_user(user_id, **upd)
    return amount, (f"🎁 Бонус +{amount} монет!\n💎 +1 кристалл за бонус! Возвращайся через "
                    f"{get_setting('bonus_hours', BONUS_COOLDOWN_HOURS)} ч.{extra}{char_line}{skip_line}")


def try_grant_random_character(user_id):
    owned = set(get_user_characters(user_id))
    available = [c for c in CHARACTERS if c["key"] not in owned]
    if not available:
        return ""
    total_w = sum(c["chance"] for c in available)
    r, acc, chosen = random.uniform(0, total_w), 0.0, available[-1]
    for c in available:
        acc += c["chance"]
        if r < acc:
            chosen = c
            break
    char, dup_coins = grant_character(user_id, chosen["key"])
    if dup_coins:
        return f"\n🔁 Повторка! {chosen['name']} уже был — конвертирован в {dup_coins} монет."
    return f"\n🎉 Джекпот! Выпал персонаж: {chosen['name']} (+{chosen['bonus']}% к добыче)!"

async def quests_cmd(message: Message):
    ensure_user(message)
    uid = message.from_user.id
    text = quests_text(uid)
    user = quest_refresh(get_user(uid))
    all_done = all(min(int(user.get(f"q_{k}") or 0), g) >= g for k, g in QUEST_GOALS.items())
    if all_done and not user.get("q_claimed"):
        await message.answer(text, reply_markup=ReplyKeyboardMarkup(
            keyboard=[[KeyboardButton(text="🎁 Забрать награду")], [KeyboardButton(text="🔙 Назад")]],
            resize_keyboard=True))
    else:
        await message.answer(text, reply_markup=main_keyboard())

@dp.message(F.text == "🎁 Забрать награду")
async def quests_claim(message: Message):
    ensure_user(message)
    uid = message.from_user.id
    ok, msg = claim_quests(uid)
    if ok:
        msg += f"\n💰 Баланс: {get_user(uid)['balance']} монет"
    if not await try_send_img(message, "quests.jpg", msg, reply_markup=main_keyboard()):
        await message.answer(msg, reply_markup=main_keyboard())

@dp.message(F.text == "🖼 Картинки")
async def toggle_images(message: Message):
    ensure_user(message)
    uid = message.from_user.id
    user = get_user(uid)
    new = 0 if user.get("images_on", 1) else 1
    update_user(uid, images_on=new)
    state = "ВКЛ — копка и события будут с фото" if new else "ВЫКЛ — только текст"
    await message.answer(f"🖼 Картинки в боте: {state}", reply_markup=main_keyboard())

@dp.message(F.text)
async def text_commands(message: Message):
    text = message.text.strip().lower()
    commands = {
        "копать": mine_action,
        "профиль": profile,
        "продать": sell_ore,
        "бонус": bonus_action,
        "кейс": open_case,
        "топ": top_players,
        "магазин": shop,
        "рулетка": roulette_start,
        "история": purchase_history_cmd,
        "скидка": show_discount,
        "возврат": refund_last_purchase,
        "команды": cmd_help,
        "админ": admin_panel,
        "панель": panel_cmd, "приложение": panel_cmd,
        "автосборщик": harvester_handler, "сборщик": harvester_handler,
        "экспедиция": expedition_handler,
        "скип": skip_menu, "скип времени": skip_menu,
        "промокод": cmd_promo,
        "шахты": mines_handler,
        "персонажи": characters_handler,
        "задания": quests_cmd,
        "картинки": toggle_images,
    }
    handler = commands.get(text)
    if handler:
        await handler(message)
    else:
        await message.answer(
            "Не понял 🤔 Нажми кнопку на клавиатуре или напиши:\n"
            "копать, продать, профиль, бонус, кейс, топ, магазин, рулетка, приложение"
        )

GIF_AVATAR_MIN_LEVEL = 100

def avatar_is_gif(uid):
    return os.path.exists(os.path.join(IMG_DIR, f"avatar_{uid}.gif"))

# ================= ВЕБ-ПАНЕЛЬ (AIOHTTP, встроенная — 8 вкладок, картинки) =================

LOGIN_PAGE = """<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Аниме-шахты — вход</title>
<script src="https://telegram.org/js/telegram-web-app.js"></script>
<style>body{font-family:sans-serif;background:#0d0d0f;color:#eee;display:flex;flex-direction:column;align-items:center;padding-top:60px;margin:0}
.card{background:#1a1a1e;padding:30px;border-radius:16px;text-align:center;max-width:340px;width:92%}
input{padding:10px;font-size:18px;border-radius:8px;border:none;text-align:center;width:160px;background:#24242a;color:#fff}
button{padding:11px 26px;font-size:16px;background:#c6ff00;color:#111;border:none;border-radius:10px;cursor:pointer;margin-top:12px;font-weight:700}
.err{color:#ff6b6b;margin-top:10px;min-height:20px}
h1{font-size:22px;margin-bottom:6px}</style></head>
<body><div class="card"><h1>⛏️ Аниме-шахты</h1>
<img src="/img/banner.jpg" style="width:100%;border-radius:12px;margin:8px 0" onerror="this.style.display='none'">
<form onsubmit="return doLogin()"><input id="code" placeholder="Код из бота" maxlength="6" inputmode="numeric"><br>
<button>Войти</button></form><div id="msg" class="err"></div></div>
<script>async function doLogin(){e=window.event;e.preventDefault();
const r=await fetch('/api/login',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({code:document.getElementById('code').value.trim()})});
const d=await r.json();if(d.ok){location.href='/panel?token='+d.token}else{document.getElementById('msg').innerText=d.message||'Ошибка'}return false}
window.addEventListener('load',async()=>{
  const tg=window.Telegram&&window.Telegram.WebApp;
  if(tg&&tg.initData){
    const r=await fetch('/api/tg_auth',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({initData:tg.initData})});
    const d=await r.json();
    if(d.ok){location.href='/panel?token='+d.token;}
  }
});</script>
</body></html>"""

PANEL_PAGE = r"""<!DOCTYPE html><html lang="ru"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Аниме-шахты</title>
<script src="https://telegram.org/js/telegram-web-app.js"></script>
<style>
*{margin:0;box-sizing:border-box;font-family:'Segoe UI',sans-serif;-webkit-tap-highlight-color:transparent}
body{background:linear-gradient(180deg,#16161d 0%,#0d0d0f 40%,#101016 100%);color:#fff;min-height:100vh;padding-bottom:96px}
.header{padding:14px 16px;font-size:22px;font-weight:800;display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap}
.htitle{min-width:0;flex:1}
.chip{background:#1a1a1e;border-radius:12px;padding:8px 10px;font-weight:700;font-size:14px}
.chip.bal{animation:pulse 2.4s infinite}
@keyframes pulse{0%,100%{box-shadow:0 0 0 0 rgba(198,255,0,.35)}50%{box-shadow:0 0 0 7px rgba(198,255,0,0)}}
.card{background:#1a1a1e;border:1px solid #2a2a30;box-shadow:0 4px 18px rgba(0,0,0,.35);border-radius:16px;margin:10px 14px;padding:14px;animation:appear .35s ease both}
@keyframes appear{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
.card h3{margin-bottom:8px;font-size:16px}
.btn{width:100%;padding:12px;border:none;border-radius:12px;font-size:16px;font-weight:700;cursor:pointer;margin-top:8px;transition:transform .08s}
.btn:active{transform:scale(.95)}
.g{background:#161a14;color:#9ee000;border:1px solid rgba(158,224,0,.45);box-shadow:none}
.rb{width:auto;padding:7px 12px;font-size:13px;flex-shrink:0;margin-top:0;border-radius:10px}.b{background:#2d6cdf;color:#fff}.r{background:#c0392b;color:#fff}.gr{background:#333;color:#999}
input{width:100%;padding:10px;border-radius:8px;border:none;background:#24242a;color:#fff;font-size:15px;margin-top:6px}
pre{white-space:pre-wrap;font-family:inherit;color:#cfd8dc;font-size:14px}
table{width:100%;border-collapse:collapse}th,td{padding:6px 4px;text-align:left;border-bottom:1px solid #2a2a2e;font-size:13px}th{color:#999}
.sum{margin-top:8px;font-weight:700;color:#c6ff00}
.mine-img{width:100%;border-radius:12px;margin-bottom:10px}
.item{display:flex;gap:10px;align-items:center;margin-top:10px;cursor:pointer;background:#232329;border-radius:12px;padding:9px;transition:transform .1s,background .2s}
.item:active{transform:scale(.97);background:#2b2b34}
.item img,.item .ph{width:56px;height:56px;border-radius:10px;object-fit:cover;display:flex;align-items:center;justify-content:center;font-size:26px;background:#2e2e38;flex:none}
.item .nm{flex:1;min-width:0}.item .nm small{color:#8b8b95;display:block;font-size:12px}
.ok{color:#c6ff00}.no{color:#ff6b6b}.tag{color:#8b8b95;font-size:12px}
#toast{position:fixed;top:12px;left:50%;transform:translateX(-50%);background:#24242a;color:#fff;padding:10px 16px;border-radius:10px;display:none;z-index:9;max-width:90%;text-align:center;font-size:14px;animation:toastin .25s ease}
@keyframes toastin{from{opacity:0;transform:translateX(-50%) translateY(-8px)}to{opacity:1;transform:translateX(-50%)}}
nav{position:fixed;bottom:0;left:0;right:0;background:rgba(22,22,24,.82);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);display:flex;overflow-x:auto;overflow-y:hidden;padding:6px 4px;z-index:10;scrollbar-width:none;-ms-overflow-style:none;scroll-snap-type:x proximity}
nav::-webkit-scrollbar{display:none}
.tab{flex:1 1 0;min-width:0;text-align:center;color:#888;font-size:10px;cursor:pointer;padding:6px 0;transition:color .2s;border-radius:10px}
.tab .i{font-size:18px;display:block}
.tab.active{color:#c6ff00;background:rgba(198,255,0,.10)}
.page{display:none}.page.visible{display:block}
.fly{position:fixed;font-weight:800;color:#c6ff00;font-size:18px;pointer-events:none;z-index:60;animation:flyup 1s ease forwards}
@keyframes flyup{from{opacity:1;transform:translateY(0)}to{opacity:0;transform:translateY(-60px)}}
#modal{position:fixed;inset:0;background:rgba(0,0,0,.72);display:none;z-index:50;align-items:flex-end;justify-content:center}
#modal.open{display:flex}
.mbox{background:#1a1a1e;border-radius:18px 18px 0 0;width:100%;max-width:480px;padding:16px;animation:slideup .25s ease;max-height:85vh;overflow:auto}
@keyframes slideup{from{transform:translateY(50px);opacity:.4}to{transform:none;opacity:1}}
.mbig{width:78%;max-height:230px;object-fit:contain;border-radius:12px;margin:10px auto;display:block}
#jp{position:fixed;inset:0;display:none;align-items:center;justify-content:center;z-index:70;background:radial-gradient(circle,rgba(255,196,0,.25),rgba(0,0,0,.9));font-size:34px;font-weight:900;color:#ffc400;text-shadow:0 0 24px #ff8c00;animation:jpzoom .5s ease}
#jp.show{display:flex}
@keyframes jpzoom{from{transform:scale(.3);opacity:0}to{transform:scale(1);opacity:1}}
.spin{animation:shakex .5s}
@keyframes shakex{0%,100%{transform:none}25%{transform:translateX(-4px)}75%{transform:translateX(4px)}}
.chips{display:flex;flex-wrap:wrap;gap:6px;justify-content:flex-end}
.xpwrap{height:8px;background:#232328;border-radius:6px;margin:0 16px 8px;overflow:hidden}
.xpbar{height:100%;width:0;background:linear-gradient(90deg,#c6ff00,#7dd300);border-radius:6px;transition:width .5s}
.oreslot{display:flex;justify-content:space-between;align-items:center;gap:10px;background:#232329;border-radius:12px;padding:10px 12px;margin-top:8px}
.oname{font-weight:700}
.oval{text-align:right}
.oval small{display:block;color:#8b8b95;font-size:12px}
.toprow{display:flex;align-items:center;gap:10px;padding:8px 0;border-bottom:1px solid #2a2a2e}
.tnm{flex:1;min-width:0}
.tval{font-weight:700;color:#c6ff00;white-space:nowrap}
.tav{width:40px;height:40px;border-radius:50%;object-fit:cover;flex:none}
.tavph{display:flex;align-items:center;justify-content:center;background:#2e2e38;width:40px;height:40px;border-radius:50%;flex:none}
.avatar{width:112px;height:112px;border-radius:50%;object-fit:cover;border:3px solid #c6ff00;box-shadow:0 0 26px rgba(198,255,0,.35);margin:10px auto;display:block}
.pickrow{display:flex;align-items:center;gap:8px;justify-content:center;margin-top:10px}
.pickimg{width:34px;height:34px;border-radius:8px;object-fit:cover}
img[src*="avatar_"]{border-radius:50%;object-fit:cover}
/* === COMPACT UI v2 (в стиле примера Arcanum) === */
body{padding-bottom:84px}
.header{padding:10px 14px;font-size:19px}
.chips{justify-content:flex-start}
.chip{background:#202026;border:1px solid #2e2e36;border-radius:999px;padding:6px 12px;font-size:13px}
.card{margin:8px 10px;padding:12px;border-radius:18px;background:#191920;border:1px solid #26262c;box-shadow:0 6px 16px rgba(0,0,0,.35)}
.card h3{font-size:15px;margin-bottom:6px}
.btn{padding:13px;border-radius:15px;font-size:15px;margin-top:7px}
.btn.big{padding:11px;font-size:14px;border-radius:12px;letter-spacing:.2px}
html,body{max-width:100vw;overflow-x:hidden}.grid2>*,.ring>*,.pgrid>*{min-width:0}.grid2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:7px;margin-top:7px}
.grid2 .btn{margin-top:0}
.grid2 .btn:nth-child(odd):last-child{grid-column:1/-1}
.hero{margin:6px 10px 0}
.mine-img{width:100%;height:30vh;min-height:130px;max-height:280px;object-fit:cover;border-radius:20px;margin-bottom:8px}
.loc-line{display:flex;justify-content:space-between;align-items:baseline;gap:8px;flex-wrap:wrap;margin-bottom:2px}
.item{padding:8px;margin-top:8px;border-radius:14px}
.item img,.item .ph{width:48px;height:48px;border-radius:12px}
.oreslot{padding:8px 10px;margin-top:6px;border-radius:12px;background:#22222a}
.mbox{border-radius:22px 22px 0 0;padding:14px;max-height:88vh}
.mbig{width:86%;max-height:38vh;object-fit:cover;margin:8px auto;border-radius:16px}
nav{padding:7px 4px calc(7px + env(safe-area-inset-bottom))}
.tab .i{font-size:20px}
input{padding:9px;margin-top:5px;font-size:14px}
/* === HUB v5 === */
.hubbg{position:fixed;inset:0;pointer-events:none;z-index:0;background:radial-gradient(600px 420px at 6% 10%,rgba(255,150,60,.10),transparent 60%),radial-gradient(520px 400px at 94% 16%,rgba(255,120,40,.08),transparent 60%),radial-gradient(700px 480px at 50% 104%,rgba(70,40,90,.35),transparent 70%)}
.hubwrap{position:relative;z-index:1;padding:8px 12px 90px}
.hubemblem{width:128px;height:128px;margin:16px auto 10px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:56px;background:radial-gradient(circle at 35% 30%,#4a3b28,#1c1610 72%);border:3px solid #b9884f;box-shadow:0 0 42px rgba(255,160,60,.22),inset 0 0 24px rgba(0,0,0,.6)}
.hubrank{text-align:center;font-size:26px;font-weight:800;color:#ffd9a0}
.hubrankxp{width:210px;height:8px;background:#262018;border-radius:6px;margin:10px auto 6px;overflow:hidden}
.hubrankxp i{display:block;height:100%;background:linear-gradient(90deg,#b9884f,#ffd9a0);border-radius:6px}
.hubranknext{text-align:center;color:#8a7a66;font-size:12px}
.hubchips{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin:14px 0 4px}
.ring{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin:16px 0 4px}
.ringbtn{position:relative;background:#1c1a24;border:1px solid #2c2838;border-radius:18px;padding:14px 4px 10px;text-align:center;cursor:pointer}
.ringbtn:active{transform:scale(.96)}
.ringbtn .ic{font-size:24px}
.ringbtn .lb{font-size:10.5px;color:#b9b2c9;margin-top:5px}
.ringbtn .bdg{position:absolute;top:-6px;right:-2px;background:#e5484d;color:#fff;font-size:10px;font-weight:700;border-radius:9px;padding:2px 6px}
.bigmine{display:block;width:100%;padding:18px;border:none;border-radius:18px;background:#f4f4f8;color:#101014;font-size:19px;font-weight:800;cursor:pointer;margin:16px 0 8px}
.qcard{background:#1a1822;border:1px solid #2a2736;border-radius:16px;padding:14px;margin-top:12px}
/* === PROFILE v5 === */
.profcard{background:#16141d;border:1px solid #262331;border-radius:18px;padding:16px;margin-bottom:12px}
.profrow{display:flex;gap:14px;align-items:center}
.pava{width:84px;height:84px;border-radius:50%;object-fit:cover;border:3px solid #c6ff00}
.pinfo{flex:1;min-width:0}
.pname{font-size:19px;font-weight:800}
.tbadge{display:inline-block;background:#4c1d95;color:#e9d5ff;font-size:11px;font-weight:700;border-radius:9px;padding:3px 8px;vertical-align:middle}
.pchips{display:flex;gap:6px;flex-wrap:wrap;margin:6px 0}
.pxp{max-width:160px;width:100%;height:6px;background:#262031;border-radius:5px;overflow:hidden}
.pxp i{display:block;height:100%;background:linear-gradient(90deg,#a3e635,#c6ff00)}
.preg{color:#8a7a8f;font-size:12px;margin-top:4px}
.lvlromb{width:54px;height:54px;flex:0 0 54px;margin-left:auto;background:linear-gradient(135deg,#8b5cf6,#6d28d9);color:#fff;border-radius:10px;transform:rotate(45deg);display:flex;align-items:center;justify-content:center;font-weight:700;font-size:18px;box-shadow:0 2px 8px rgba(109,40,217,.4)}.lvlromb span{transform:rotate(-45deg)}.pgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}.pgi{background:#1c1520;border:1px solid #2f2533;border-radius:10px;padding:10px 6px;text-align:center;cursor:pointer}.pgi .ic{font-size:20px}.pgi .lb{color:#8a7a8f;font-size:12px;margin-top:2px}
.discb{border:1px solid rgba(212,175,55,.55);background:linear-gradient(160deg,rgba(212,175,55,.10),rgba(0,0,0,.25));border-radius:14px;padding:10px 12px;margin:10px 0}
.discb .dt{color:#d4af37;font-weight:700;font-size:13px}
.discb .ds{color:#9a8fa5;font-size:12px;margin-top:3px}
#splash{position:fixed;inset:0;background:#000;z-index:999;display:flex;align-items:center;justify-content:center;font-size:64px;transition:opacity .5s;pointer-events:none}
</style></head><body>
<div id="splash">⛏️</div>
<div class="header"><span class="htitle">⛏️ Аниме-шахты</span><div class="chips"><span class="chip bal" id="balchip">💰 <span id="bal">0</span></span><span class="chip">🏅 <span id="lvl">1</span></span><span class="chip">⚡ <span id="chg">0/10</span></span></div></div>
<div class="xpwrap"><div class="xpbar" id="xpbar"></div></div>
<div id="toast"></div>
<div id="content"></div>
<div id="modal" onclick="if(event.target===this)this.classList.remove('open')"><div id="mbox" class="mbox"></div></div>
<div id="jp">💥 ДЖЕКПОТ!</div>
<nav id="nav"></nav>
<script>
let S=null,TOKEN=new URLSearchParams(location.search).get('token')||localStorage.getItem('shaxty_t')||'',cur='home',reauth=false;
const tg=window.Telegram&&window.Telegram.WebApp;
function saveT(t){TOKEN=t;try{localStorage.setItem('shaxty_t',t)}catch(e){}}
async function initAuth(){
 if(!tg||!tg.initData)return false;
 try{const r=await fetch('/api/tg_auth',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({initData:tg.initData})});const d=await r.json();if(d.ok){saveT(d.token);return true}}catch(e){}
 return false;
}
function noAuthScreen(){document.getElementById('content').innerHTML='<div class="card" style="text-align:center"><h3>🔐 Нужен вход из Telegram</h3><p class="tag" style="margin-top:8px">Открой игру кнопкой «📱 Открыть игру» прямо в боте — панель подключится автоматически, без кодов. Либо нажми в боте «🖥 Панель» и получи личную ссылку.</p></div>'}
async function api(ep,body){
 let r=await fetch('/api/'+ep,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body||{token:TOKEN})});
 if(r.status===403&&!reauth){reauth=true;if(await initAuth()){r=await fetch('/api/'+ep,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body||{token:TOKEN})})}}
 if(r.status===403){noAuthScreen();throw new Error('auth')}
 return await r.json();
}
async function refresh(){const d=await api('state');if(!d.ok){document.getElementById('content').innerHTML='<div class="card">'+(d.error||'Ошибка')+'</div>';return}S=d;draw()}
function esc(s){return (s+'').replace(/</g,'&lt;').replace(/\n/g,'<br>')}
function rarc(r){return {'обычный':'#9aa3ad','редкий':'#4aa3ff','эпический':'#b46bff','легендарный':'#ffc400','мифический':'#ff5c5c','уникальный':'#00e5c0'}[r]||'#fff'}
let AC=null;
function tone(f,d,t,v,dl){try{if(!AC)AC=new(window.AudioContext||window.webkitAudioContext)();const o=AC.createOscillator(),g=AC.createGain(),now=AC.currentTime+(dl||0);o.type=t||'sine';o.frequency.value=f;g.gain.setValueAtTime(v||.12,now);g.gain.exponentialRampToValueAtTime(.0001,now+d);o.connect(g);g.connect(AC.destination);o.start(now);o.stop(now+d)}catch(e){}}
const SND={click:()=>tone(520,.07,'sine',.06),coin:()=>{tone(900,.09,'square',.07);tone(1350,.12,'square',.07,.07)},win:()=>{tone(523,.16,'sine',.1);tone(659,.16,'sine',.1,.1);tone(784,.24,'sine',.12,.2)},lose:()=>tone(150,.35,'sawtooth',.12),jackpot:()=>{[523,659,784,1046,1318,1568].forEach((f,i)=>tone(f,.3,'triangle',.14,i*.1))}};
function draw(){
 if(!S)return;var sp=document.getElementById('splash');if(sp)sp.style.display='none';
 document.getElementById('bal').textContent=kFmt(S.balance);
 document.getElementById('lvl').textContent=S.level;
 if(document.getElementById('chg'))document.getElementById('chg').textContent=S.charges+'/'+S.charges_max;
 if(document.getElementById('xpbar'))document.getElementById('xpbar').style.width=Math.min(100,Math.round(S.xp/S.xp_needed*100))+'%';
 document.getElementById('nav').innerHTML=TABS.map(t=>'<div class="tab '+(t[0]===cur?'active':'')+'" data-tab="'+t[0]+'"><span class="i">'+t[1]+'</span>'+t[2]+'</div>').join('');
 document.getElementById('content').innerHTML='<div class="page visible">'+(PAGES[cur]||function(){return ''})()+'</div>';
}
function go(t){cur=t;draw()}
function toast(m){const el=document.getElementById('toast');el.textContent=m;el.style.display='block';setTimeout(()=>el.style.display='none',4000)}
function fly(){const el=document.createElement('span');el.className='fly';el.textContent='+💰';const c=document.getElementById('balchip').getBoundingClientRect();el.style.left=(c.left+10)+'px';el.style.top=(c.bottom+6)+'px';document.body.appendChild(el);setTimeout(()=>el.remove(),1000)}
function jpShow(){const el=document.getElementById('jp');el.classList.add('show');setTimeout(()=>el.classList.remove('show'),1800)}
function closeModal(){document.getElementById('modal').classList.remove('open')}
function openModalMine(msg){document.getElementById('mbox').innerHTML='<div class="mbox"><h3>⛏ Добыча</h3>'+(S.location_img?'<img class="mbig" src="'+S.location_img+'" onerror="this.remove()">':'')+'<pre>'+esc(msg)+'</pre><button class="btn gr" data-close="1">Закрыть</button></div>';document.getElementById('modal').classList.add('open')}
function openModal(kind,idx){
 let it=null;
 if(kind==='pick')it=S.shop[idx];
 if(kind==='loc')it=S.locations[idx];
 if(kind==='char')it=S.characters[idx];
 if(!it)return;
 SND.click();
 let h='<div class="mbox"><h3>'+esc(it.name)+'</h3>';
 if(it.img)h+='<img class="mbig" src="'+it.img+'" onerror="this.remove()">';
 if(kind==='pick'){
  h+='<p>Сила: <b>'+it.power+'</b> • Требуется уровень: <b>'+it.level+'</b></p><p class="sum">Цена: '+discPrice(it.price)+' монет</p>';
  if(it.owned)h+='<p class="ok">✅ Уже в руках</p>';
  else if(it.next&&S.level>=it.level)h+='<button class="btn g" data-buy="'+it.key+'">Купить за '+discNum(it.price)+'</button>';
  else if(it.next)h+='<p class="no">🔒 Нужен уровень '+it.level+'</p>';
  else h+='<p class="tag">Сначала купи предыдущую кирку</p>';
 }
 if(kind==='loc'){
  h+='<p>Множитель добычи: <b>×'+it.mult+'</b></p><p class="tag">'+esc(it.desc)+'</p>';
  if(it.current)h+='<p class="ok">📍 Ты сейчас здесь</p>';
  else if(it.available)h+='<button class="btn g" data-loc="'+it.key+'">Перейти сюда</button>';
  else h+='<p class="no">🔒 Откроется с '+it.level+' уровня</p>';
 }
 if(kind==='char'){
  h+='<p>Редкость: <b style="color:'+rarc(it.rar)+'">'+esc(it.rar)+'</b></p><p>Бонус: <b>+'+it.bonus+'%</b> к добыче</p><p>Шанс встретить при копке: <b>'+it.chance+'%</b></p>';
  h+=it.owned?'<p class="ok">✅ Уже в коллекции</p>':'<p class="tag">Ещё не встретился — копай дальше!</p>';
 }
 h+='<button class="btn gr" data-close="1">Закрыть</button></div>';
 document.getElementById('mbox').innerHTML=h;
 document.getElementById('modal').classList.add('open');
}
async function act(ep,extra){
 let d;
 try{d=await api(ep,extra?Object.assign({token:TOKEN},extra):{token:TOKEN})}catch(e){return}
 if(!d.ok)toast(d.error||'Ошибка');else if(ep!=='mine')toast(d.message||'Готово');
 if(d.ok){
  const m=d.message||'';
  if(m.indexOf('ДЖЕКПОТ')>=0||m.indexOf('Джекпот')>=0){SND.jackpot();jpShow()}
  else if(m.indexOf('Проигрыш')>=0){SND.lose()}
  else{SND.win();fly()}
  await refresh();
  if(ep==='mine')openModalMine(m);
 }else{SND.lose()}
}
function doSpin(){const v=document.getElementById('bet').value;if(!v){toast('Введи ставку');return}
 const pre=document.getElementById('wheel');
 const sect=['💥 Джекпот x5','🔥 Выигрыш x3','✅ Выигрыш x2','❌ Проигрыш'];
 let i=0;
 if(pre){const t=setInterval(()=>{i=(i+1)%sect.length;pre.textContent=sect.map((s,j)=>(j===i?'▶️ ':'▫️ ')+s).join('\n')},70)}
 setTimeout(async()=>{clearInterval(t);await act('roulette',{bet:parseInt(v)||0})},1700)}
function doSkipN(n){act('skip',{n:n})}
function doPromo(){const v=document.getElementById('promo').value.trim();if(!v){toast('Введи промокод');return}act('promo',{code:v})}
function doTransfer(){const i=document.getElementById('tr_id').value,a=document.getElementById('tr_amt').value;if(!i||!a){toast('Заполни оба поля');return}act('transfer',{to_id:parseInt(i)||0,amount:parseInt(a)||0})}
function doBank(a){act('bank',{action:a})}
function doPot(i){act('potion',{idx:i})}
function doExp(a,t){act('expedition',t?{action:'start',tier:t}:{action:a})}
function doSkip(){act('skip',{})}
function doD3(a,arg){act('d3',arg!==undefined?{action:a,idx:arg}:{action:a})}
document.addEventListener('click',function(e){
 const t=e.target;
 let st=t.closest('[data-star]');if(st){SND.click();act('stars',{upgrade:st.dataset.star});return}
 let c=t.closest('[data-act]');if(c){SND.click();act(c.dataset.act);return}
 let cb=t.closest('[data-cbuy]');if(cb){SND.click();act('crystals',{buy:cb.dataset.cbuy});return}
 let b=t.closest('[data-buy]');if(b){SND.click();act('buy',{key:b.dataset.buy});closeModal();return}
 let l=t.closest('[data-loc]');if(l){SND.click();act('location',{key:l.dataset.loc});closeModal();return}
 let m=t.closest('[data-modal]');if(m){openModal(m.dataset.modal,+m.dataset.idx);return}
 if(t.closest('[data-close]')){closeModal();return}
 let tb=t.closest('[data-tab]');if(tb){cur=tb.dataset.tab;SND.click();draw();if(cur==='ach')loadAch();return}
});
function buySkip(n){act('skipbuy',{n:n})}
function skipsCard(){const n=S?S.time_skips||0:0;const p=S&&S.skip_prices||{};const f=v=>v?kFmt(v):'…';
 let h='<div class="card"><h3>⏩ Скипы времени</h3><p class="tag">В наличии: '+n+' шт. Мгновенно завершает экспедицию или заряжает автосборщик.</p>';
 h+='<div class="grid2"><button class="btn b" onclick="buySkip(1)">🛒 ×1 — '+f(p["1"])+'</button><button class="btn b" onclick="buySkip(10)">🛒 ×10 (−10%) — '+f(p["10"])+'</button></div>';
 h+='<button class="btn g" style="margin-top:8px" onclick="buySkip(100)">🛒 ×100 (−20%) — '+f(p["100"])+'</button></div>';
 return h}
function achBadge(t){return t<=600?'⚪':t<=850?'🔵':t<=970?'🟣':'🌟'}
function achRender(d){const el=document.getElementById('achbox');if(!el)return;
 if(!d||!d.ok||!d.cats){el.innerHTML='<p class="tag">Не удалось загрузить достижения</p>';return}
 let h='<div class="card"><h3>🏆 Достижения</h3><p class="tag">'+(d.summary||'')+'</p>';
 const ready=d.cats.filter(c=>c.unlocked>c.claimed).length;
 if(ready)h+='<button class="btn g" onclick="actAchClaim()">✅ Забрать всё ('+ready+')</button>';
 else h+='<button class="btn b" onclick="loadAch()">🔄 Обновить</button>';
 h+='<div class="grid2" style="margin-top:8px">';
 d.cats.forEach(c=>{h+='<div class="item"><b>'+achBadge(c.unlocked)+' '+c.name+'</b><p class="tag">'+c.unlocked+' / 1000 · забрано '+c.claimed+'</p><div class="pxp"><i style="width:'+Math.min(100,Math.round(c.unlocked/1000*100))+'%"></i></div></div>'});
 h+='</div></div>';el.innerHTML=h}
function loadAch(){api('ach').then(r=>achRender(r)).catch(()=>{const el=document.getElementById('achbox');if(el)el.innerHTML='<p class="tag">Ошибка сети</p>'})}
function actAchClaim(){api('ach_claim').then(r=>{toast(r.message||'Готово');loadAch()}).catch(()=>{})}
function pgridHtml(){const secs=[["home","⛏","Добыча"],["bag","🎒","Рюкзак"],["chars","🧙","Герои"],["mines","🗺","Шахты"],["shop","🛒","Магазин"],["bank","🏦","Банк"],["pot","🧪","Зелья"],["exp","🧭","Поход"],["boss","🐉","Босс"],["forge","🔨","Кузня"],["pets","🐾","Питомцы"]];
 return secs.map(s=>'<div class="pgi" data-tab="'+s[0]+'"><div class="ic">'+s[1]+'</div><div class="lb">'+s[2]+'</div></div>').join('')}
function discPrice(p){p=+p||0;var d=S.disc||0;return d>0?Math.ceil(p*(100-d)/100):p}
function discNum(p){p=+p||0;return Math.ceil(p*(100-(S.disc||0))/100)}
function discCard(){var d=S.disc||0,j=S.jack||0;if(!d&&!j)return '';var h='<div class="discb">';if(j)h+='<div class="dt">💥 Джекпот! Скидка '+j+'% на следующую покупку</div>';if(d)h+='<div class="dt">🏷️ Скидка магазина: '+d+'%</div>';h+='<div class="ds">Скидка растёт с каждой покупкой — до 15%</div></div>';return h}
function crystalsCard(){var c=S.cshop||[];if(!c.length)return '';var h='<div class="card"><h3>💎 Кристальный магазин</h3>';c.forEach(function(k){h+='<div style="display:flex;align-items:center;justify-content:space-between;gap:8px;padding:9px 0;border-bottom:1px solid rgba(255,255,255,.06)"><div><b>'+k.name+'</b><small style="display:block;color:#8a7a8f">'+k.price+' 💎</small></div><button class="btn g rb" data-cbuy="'+k.key+'">Купить</button></div>'});return h+'</div>'}
const TABS=[["tower","🗼","Башня"],["auto","🤖","Авто"],["quests","🎯","Задания"],["top","🏆","Топ"],["ach","🎖","Достижения"],["me","👤","Профиль"]];
function kFmt(n){n=Math.round(n);return n>=1e6?(n/1e6).toFixed(1)+"M":n>=1e3?(n/1e3).toFixed(1)+"K":""+n}
function rankOf(l){const R=[[1,"Новичок"],[5,"Старатель"],[10,"Шахтёр"],[20,"Мастер-старатель"],[30,"Бригадир"],[45,"Капитан рудника"],[60,"Владыка руды"],[80,"Гномий король"],[100,"Легенда шахт"]];let a=R[0][1],nx=null;for(const[r,n]of R){if(l>=r)a=n;else{nx=n;break}}return{name:a,next:nx}}
const PAGES={
chars(){
 let h='<div class="card"><h3>🧙 Мои герои</h3><p class="tag">Суммарный бонус: <b class="ok">+'+S.char_bonus+'%</b> к добыче</p><p class="tag">🧱 Обычные: '+((S.mats&&S.mats.mat_common)||0)+' • 🌀 Редкие: '+((S.mats&&S.mats.mat_rare)||0)+'</p></div>';
 if(!S.owned_chars||!S.owned_chars.length){h+='<div class="card"><p class="tag">Пока никого — копай руду!</p></div>';return h}
 const RC={'обычный':'#9aa3ad','редкий':'#4aa3ff','эпический':'#b46bff','легендарный':'#ffc400','мифический':'#ff5c5c','уникальный':'#00e5c0'};
 S.owned_chars.forEach(c=>{h+='<div class="item">'+(c.img?'<img src="'+c.img+'" onerror="this.remove()">':'<div class="ph">🧙</div>')+'<div class="nm"><b>'+esc(c.name)+'</b><small style="color:'+(RC[c.rar]||'#9aa3ad')+'">'+esc(c.rar)+' • +'+c.eff+'% • '+'⭐'.repeat(c.stars)+'</small></div>'+(c.stars<5?'<button class="btn g" data-star="'+c.key+'">⭐ Прокачать</button>':'<span class="ok">MAX ★★★★★</span>')+'</div>'});
 return h
},
home(){
 let h='<div class="hubbg"></div><div class="hubwrap">';
 const rk=rankOf(S.level);
 h+=`<div class="hubemblem">`+(S.mine_ready?"⛏":"🧱")+`</div>`;
 h+=`<div class="hubrank">`+rk.name+`</div>`;
 h+=`<div class="hubrankxp"><i style="width:`+Math.min(100,S.xp_needed?Math.round(S.xp/S.xp_needed*100):0)+`%"></i></div>`;
 h+=`<div class="hubranknext">`+(rk.next?("до звания «"+rk.next+"»: "+kFmt(Math.max(0,S.xp_needed-S.xp))+" опыта"):"высшее звание!")+"</div>";
 h+=`<div class="hubchips"><span class="tag">📍 `+esc(S.location)+`</span><span class="tag">⛏ `+esc(S.pickaxe)+`</span><span class="tag">🎒 `+kFmt(S.bag_value)+`</span></div>`;
 h+=`<div class="ring">`
  +`<div class="ringbtn" data-tab="quests"><div class="ic">🎯</div><div class="lb">Задания</div></div>`
  +`<div class="ringbtn" data-tab="top"><div class="ic">🏆</div><div class="lb">Топ</div></div>`
  +`<div class="ringbtn" data-act="bonus"><div class="ic">🎁</div><div class="lb">Бонус</div>`+(S.bonus_ready?`<div class="bdg">!</div>`:"")+`</div>`
  +`<div class="ringbtn" data-act="case"><div class="ic">📦</div><div class="lb">Кейс</div>`+(S.case_ready?`<div class="bdg">!</div>`:"")+`</div>`
  +`<div class="ringbtn" data-tab="bank"><div class="ic">🏦</div><div class="lb">Банк</div></div>`
  +`<div class="ringbtn" data-tab="tower"><div class="ic">🗼</div><div class="lb">Башня</div></div>`
  +`<div class="ringbtn" data-tab="pot"><div class="ic">🧪</div><div class="lb">Зелья</div></div>`
  +`<div class="ringbtn" data-tab="auto"><div class="ic">🤖</div><div class="lb">Авто</div></div>`
  +"</div>";
 h+=`<button class="bigmine" data-act="mine">`+(S.mine_ready?"⛏ КОПАТЬ":("🧱 В ПОИСКАХ НОВОЙ ШАХТЫ"+(S.mine_wait?" — "+S.mine_wait+" СЕК.":"")))+"</button>";
 h+=`<div class="grid2"><button class="btn b" data-act="sell">💰 Продать (`+kFmt(S.bag_value)+`)</button><button class="btn b" data-tab="quests">🎯 Задания</button></div>`;
 h+=`<div class="qcard"><h3>🎯 Задания дня</h3><p class="tag">Выполняй цели — забирай награду. Прогресс и призы внутри.</p><button class="btn b" data-tab="quests">Открыть задания</button></div>`;
 h+=`<div class="card"><h3>🎲 Рулетка</h3>`;
 if(S.roulette_open){h+=`<input id="bet" type="number" placeholder="Ставка `+S.roulette_min+`–`+S.roulette_max+`"><button class="btn r" onclick="doSpin()">🎲 Крутить</button>`}else{h+=`<p class="tag">🔒 Откроется с `+S.roulette_min_level+` уровня</p>`}
 h+=`</div>`;
 return h
},
bag(){
 let h='<div class="card"><h3>🎒 Рюкзак</h3>';
 let any=false;
 S.backpack.forEach(b=>{if(b.count>0){any=true;h+='<div class="oreslot"><span class="oname">'+esc(b.name)+'</span><span class="oval"><b>×'+b.count+'</b><small>'+b.price+' мон./шт → '+(b.count*b.price)+'</small></span></div>'}});
 if(!any)h+='<p class="tag">Пока пусто — сходи покопай ⛏️</p>';
 h+='<p class="sum">💰 Всё это стоит '+S.bag_value+' монет</p>';
 h+='<button class="btn g" data-act="sell">💰 Продать всё</button></div>';
 h+='<div class="card"><h3>🧙 Коллекция</h3><p class="tag">Суммарный бонус: <b class="ok">+'+S.char_bonus+'%</b> к добыче</p>';
 S.characters.forEach(c=>{h+='<div class="item" data-modal="char" data-idx="'+S.characters.indexOf(c)+'">'+(c.img?'<img src="'+c.img+'" onerror="this.remove()">':'<div class="ph">🧙</div>')+'<div class="nm"><b>'+esc(c.name)+'</b><small style="color:'+rarc(c.rar)+'">'+c.rar+' • +'+c.bonus+'%</small></div>'+(c.owned?'<span class="ok">есть</span>':'<span class="tag">—</span>')+'</div>'});
 return h+'</div>'
},
mines(){
 let h='<div class="card"><h3>🗺 Локации шахт — тапни для деталей</h3>';
 S.locations.forEach((l,i)=>{
  h+='<div class="item" data-modal="loc" data-idx="'+i+'">'+(l.img?'<img src="'+l.img+'" onerror="this.remove()">':'<div class="ph">🗺</div>');
  h+='<div class="nm"><b>'+esc(l.name)+'</b><small>×'+l.mult+' — '+esc(l.desc)+' (с '+l.level+' ур.)</small></div>';
  if(l.current)h+='<span class="ok">📍</span>';
  else if(l.available)h+='<button class="btn g" style="width:auto;padding:8px 12px;margin:0" data-loc="'+l.key+'">Выбрать</button>';
  else h+='<span class="no">🔒</span>';
  h+='</div>';
 });
 return h+'</div>'
},
shop(){
 let h=skipsCard();h+=discCard();h+=crystalsCard();h+='<div class="card"><h3>⛏️ Кирки — тапни, чтобы увидеть фото и силу</h3>';
 S.shop.forEach((p,i)=>{
  h+='<div class="item" data-modal="pick" data-idx="'+i+'">'+(p.img?'<img src="'+p.img+'" onerror="this.remove()">':'<div class="ph">⛏️</div>');
  h+='<div class="nm"><b>'+esc(p.name)+'</b><small>Сила '+p.power+' • ур. '+p.level+' • '+discPrice(p.price)+' монет</small></div>';
  h+=p.owned?'<span class="ok">есть</span>':(p.next?'<span class="tag">доступна</span>':'<span class="no">🔒</span>');
  h+='</div>';
 });
 h+='</div><div class="card"><h3>🧙 Персонажи (шанс выпадения при копке ~3%)</h3>';
 S.characters.forEach((c,i)=>{
  h+='<div class="item" data-modal="char" data-idx="'+i+'">'+(c.img?'<img src="'+c.img+'" onerror="this.remove()">':'<div class="ph">🧙</div>');
  h+='<div class="nm"><b>'+esc(c.name)+'</b><small style="color:'+rarc(c.rar)+'">'+c.rar+' • +'+c.bonus+'% • шанс '+c.chance+'%</small></div>';
  h+=(c.owned?'<span class="ok">есть</span>':'<span class="tag">—</span>')+'</div>';
 });
 return h+'</div>'
},
auto(){
 let h='<div class="card"><h3>🤖 Автосбор</h3>';
 if(S.auto_img)h+='<img class="mine-img" src="'+S.auto_img+'" onerror="this.remove()">';
 if(S.auto_level>0){
  h+='<p>Уровень: <b>'+S.auto_level+'</b></p>';
  h+='<p class="tag">Следующий сбор: '+(S.auto_mins_left===0?'прямо сейчас':'через '+Math.floor(S.auto_mins_left/60)+' ч '+S.auto_mins_left%60+' мин')+'</p>';
 }else{
  h+='<p class="tag">Шахта копает сама каждые 3 часа и присылает руду!</p>';
 }
 if(S.auto_mins_left===0)h+='<button class="btn g" data-act="auto_collect">⛏ Забрать добычу</button>';
 if(S.auto_next_price)h+='<button class="btn g" data-act="auto_upgrade">⬆️ Улучшить до ур. '+(S.auto_level+1)+' за '+kFmt(S.auto_next_price)+'</button>';
 else h+='<p class="ok">🏆 Максимальный уровень!</p>';
 return h+'</div>'
},
quests(){
 let h='<div class="card"><h3>🎯 Ежедневные задания</h3>';
 S.quests.items.forEach(q=>{
  h+='<p>'+esc(q.title)+' — <b>'+q.n+'/'+q.goal+'</b> '+(q.n>=q.goal?'<span class="ok">✅</span>':'<span class="tag">⬜</span>')+'</p>';
 });
 h+='<p class="sum">🎁 Награда: '+S.quests.reward+' монет</p>';
 if(S.quests.can_claim)h+='<button class="btn g" data-act="quests">🎁 Забрать награду</button>';
 else h+='<p class="tag">Выполни все задания — и забирай награду. Новые — каждый день!</p>';
 return h+'</div>'
},
top(){
 let h='';
 if(S.top_img)h+='<img class="mine-img" src="'+S.top_img+'" onerror="this.remove()">';
 let h1='<div class="card"><h3>💰 Богатейшие</h3>';
 S.top_rich.forEach((r,i)=>{const md=['🥇','🥈','🥉'][i]||((i+1)+'.');
  h1+='<div class="toprow">'+(r[2]?'<img class="tav" src="'+r[2]+'" onerror="this.remove()">':'<span class="tav tavph">'+md+'</span>')+'<span class="tnm">'+esc(r[0])+'</span><span class="tval">'+r[1]+' монет</span></div>'});
 h+=h1+'</div>';
 let h2='<div class="card"><h3>🏅 По уровню</h3>';
 S.top_level.forEach((r,i)=>{const md=['🥇','🥈','🥉'][i]||((i+1)+'.');
  h2+='<div class="toprow">'+(r[2]?'<img class="tav" src="'+r[2]+'" onerror="this.remove()">':'<span class="tav tavph">'+md+'</span>')+'<span class="tnm">'+esc(r[0])+'</span><span class="tval">ур. '+r[1]+'</span></div>'});
 return h+h2+'</div>'
},
ach(){return '<div id="achbox"><p class="tag">Загрузка…</p></div>'},
me(){
 let h='<div class="profcard"><div class="profrow">';
 if(S.avatar)h+='<img class="pava" src="'+S.avatar+'" onerror="this.remove()">';
 h+='<div class="pinfo"><div class="pname">'+esc(S.username)+(S.title?' <span class="tbadge">'+esc(S.title)+'</span>':'')+'</div>';
 h+='<div class="pchips"><span class="tag">💰 '+kFmt(S.balance)+'</span><span class="tag">💎 '+kFmt(S.crystals||0)+'</span><span class="tag">⚡ '+(S.charges||0)+'/10</span><span class="tag">🏅 ур. '+S.level+'</span></div>';
 h+='<div class="pxp"><i style="width:'+Math.min(100,S.xp_needed?Math.round(S.xp/S.xp_needed*100):0)+'%"></i></div>';
 if(S.xp_needed)h+='<div class="preg">✨ Ещё '+kFmt(Math.max(0,S.xp_needed-(S.xp||0)))+' опыта до ур.</div>';
 if(S.reg_at)h+='<div class="preg">📅 В игре с '+esc(S.reg_at)+'</div>';
 h+='</div><div class="lvlromb"><span>'+S.level+'</span></div></div><pre>'+esc(S.profile||"")+'</pre>';
 if(S.pickaxe_img)h+='<div class="pickrow"><img class="pickimg" src="'+S.pickaxe_img+'" onerror="this.remove()"><span class="tag">⛏ '+esc(S.pickaxe)+'</span></div>';
 h+='</div>';
 h+='<div class="card"><h3>🎮 Разделы</h3><div class="pgrid">'+pgridHtml()+'</div></div>';
 h+='<div class="card"><h3>🎟 Промокод</h3><input id="promo" placeholder="Промокод"><button class="btn b" onclick="doPromo()">Активировать</button></div>';
 h+='<div class="card"><h3>💸 Перевод монет</h3><input id="tr_id" type="number" placeholder="ID игрока"><input id="tr_amt" type="number" placeholder="Сумма"><button class="btn b" onclick="doTransfer()">Перевести</button></div>';
 return h
},
bank(){
 let h='<div class="card"><h3>🏦 Банк</h3>';
 h+='<p>Вклад: <b>'+S.bank_dep+'</b> монет • 📈 Начислено: '+S.bank_acc+'</p>';
 h+='<p class="tag">2% в час, проценты капают даже офлайн (потолок 24 ч). При 💥 обвале шахты вклад цел, а карман — нет!</p>';
 h+='<div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:10px">'
 +'<button class="btn b" style="flex:1" onclick="doBank(\'pct10\')">💰 10%</button>'
 +'<button class="btn b" style="flex:1" onclick="doBank(\'pct25\')">💰 25%</button>'
 +'<button class="btn b" style="flex:1" onclick="doBank(\'pct50\')">💰 50%</button>'
 +'<button class="btn g" style="flex:1" onclick="doBank(\'all\')">💰 Всё</button></div>';
 if(S.bank_dep>0)h+='<button class="btn g" style="width:100%;margin-top:8px" onclick="doBank(\'withdraw\')">🏦 Забрать вклад ('+(S.bank_dep+S.bank_acc)+')</button>';
 return h+'</div><div class="card"><h3>💸 Карман</h3><p class="tag">В кармане: '+S.balance+' монет — они рискуют при обвале. Надёжные бабосики — в банк!</p></div>'
},
pot(){
 let h='<div class="card"><h3>🧪 Зелья</h3><p class="tag">Активные: '+(Object.keys(S.potions_active).length?Object.entries(S.potions_active).map(e=>e[0]+' ×'+e[1]).join(', '):'нет')+'</p></div><div class="card">';
 S.potions.forEach((p,i)=>{
  h+='<div class="item"><div class="ph">🧪</div><div class="nm"><b>'+(p.type==='coins'?'💰 Монеты':p.type==='xp'?'📈 Опыт':p.type==='ore'?'⛏ Руда':'🍀 Удача')+' ×'+p.mult+'</b><small>'+p.minutes+' мин • '+discPrice(p.price)+' монет</small></div><button class="btn g" style="width:auto;padding:8px 12px;margin:0" onclick="doPot('+i+')">Купить</button></div>';
 });
 return h+'</div>'
},
exp(){
 let h='<div class="card"><h3>🧭 Поход</h3>';
 if(S.exp_progress){
  const e=S.exp_progress;
  h+='<p>Маршрут: <b>'+esc(e.tier_name)+'</b> • в пути: '+Math.floor(e.hours)+' ч '+Math.floor((e.hours%1)*60)+' мин</p>';
  h+='<p class="tag">⚔️ Сила отряда: '+e.power+' ('+e.team+' пер.) • 💰 накоплено: '+e.coins+'</p>';
  h+='<p class="tag">🥵 Усталость: '+e.fatigue+'% • 🍲 Еда: '+e.food+'%'+(e.failed?' • <span class="no">ПРОВАЛ — вернётся 25%</span>':'')+'</p>';
  h+='<button class="btn g" onclick="doExp(\'collect\')">📦 Забрать добычу</button>';
  h+='<button class="btn b" style="margin-top:8px" onclick="doSkip()">⏩ Скип времени</button>';h+='<button class="btn g" style="margin-top:8px" onclick="doSkipN(10)">⏩ Скипнуть ×10</button>';h+='<button class="btn g" style="margin-top:8px" onclick="act(\'skipbuy\',{n:1})">🛒 Купить скип ×1</button>';h+='<button class="btn g" style="margin-top:8px" onclick="act(\'skipbuy\',{n:10})">🛒 Купить скип ×10</button>';h+='<button class="btn g" style="margin-top:8px" onclick="act(\'skipbuy\',{n:100})">🛒 Купить скип ×100 (−20%)</button>';
 }else{
  h+='<p class="tag">Отправь отряд (нужно 2+ персонажа) — добыча копится даже офлайн. Провал = только 25% добычи!</p>';
  [['easy','🌿 Лёгкая ⚡1'],['medium','⚔️ Средняя ⚡2'],['hard','🌋 Сложная ⚡3']].forEach(t=>{
   h+='<button class="btn b" style="width:100%;margin-top:8px" onclick="doExp(\'start\',\''+t[0]+'\')">'+t[1]+'</button>';
  });
 }
 return h+'</div>'
},
boss(){
 let b=S.eg.boss,h='<div class="card"><h3>🐉 '+esc(b.name)+' (этап '+b.stage+')</h3>';
 h+=b.alive?'<p>❤️ HP: <b>'+b.hp+'</b> / '+b.max+'</p><p class="tag">Твой урон: '+b.my_dmg+'</p>':'<p class="tag">Босс повержен! Новый выйдет через '+b.next_in_min+' мин</p>';
 if(b.alive)h+='<button class="btn g" onclick="doD3(\'boss_attack\')">⚔️ Атаковать'+(b.cd?' (жди '+b.cd+' сек)':'')+'</button>';
 h+='<div class="card" style="margin-top:10px"><h3>🏆 Топ урона</h3>'+(b.top.map((t,i)=>'<p>'+['🥇','🥈','🥉','▫️','▫️'][i]+' '+esc(t[0])+' — '+t[1]+'</p>').join('')||'<p class="tag">пока никто не бил</p>')+'</div>';
 return h+'</div>'
},
forge(){
 let h='<div class="card"><h3>🔨 Кузница</h3><p class="tag">Пассивы: '+((Object.entries(S.eg.passives).filter(e=>e[1]>0).map(e=>'+'+e[1]+'% '+e[0]).join(', '))||'пока нет')+'</p></div>';
 S.eg.artifacts.forEach(a=>{
  h+='<div class="item"><div class="ph">'+a.icon+'</div><div class="nm"><b>'+esc(a.name)+'</b><small>нужно '+a.lvl+' ур. • '+a.cost_coins+' монет • '+Object.entries(a.cost_ores||{}).map(e=>e[1]+' '+e[0]).join(', ')+' • '+Object.entries(a.bonus).map(e=>'+'+e[1]+'% '+e[0]).join(', ')+'</small></div>'+(a.owned?'<span class="tag">✅</span>':(a.can?'<button class="btn g" style="width:auto;padding:8px 12px;margin:0" onclick="doD3(\'forge\','+a.idx+')">Ковать</button>':'<span class="tag">🔒</span>'))+'</div>';
 });
 return h
},
pets(){
 let h='<div class="card"><h3>🐾 Питомцы</h3><button class="btn g" onclick="doD3(\'pet_egg\')">🥚 Открыть яйцо (50 000)</button></div>';
 if(!S.eg.pets.length)return h+'<div class="card"><p class="tag">Питомцев нет — попробуй яйцо!</p></div>';
 S.eg.pets.forEach(p=>{
  h+='<div class="item"><div class="ph">'+p.icon+'</div><div class="nm"><b>'+esc(p.name)+' ур. '+p.level+' '+'⭐'.repeat(p.stars||0)+'</b><small>+'+p.bonus+'% '+p.stat+' • корм '+p.feed_cost+' + '+esc(p.feed_ore||'руды')+'</small></div><button class="btn b" style="width:auto;padding:8px 12px;margin:0" onclick="doD3(\'pet_feed\','+p.id+')">🍖</button></div>';
 });
 return h
},
tower(){
 let t=S.eg.tower,h='<div class="card"><h3>🗼 Башня глубин</h3><p>Этаж: <b>'+t.floor+'</b> • твоя сила: <b>'+t.power+'</b></p><p class="tag">Победа = монеты + опыт + шанс 35% на редкую руду. Провал = минус 2 этажа!</p>';
 h+=t.cd>0?'<p class="tag">⏳ Жди '+Math.floor(t.cd/60)+' мин '+(t.cd%60)+' сек</p>':'<button class="btn g" onclick="doD3(\'tower\')">🗼 Спуститься глубже</button>';
 h+='<div class="card" style="margin-top:10px"><h3>🔥 Стрик: '+S.eg.streak.count+' дн.</h3>'+(S.eg.streak.claimed?'<p class="tag">✅ Сегодня уже отметился</p>':'<button class="btn b" onclick="doD3(\'streak\')">🔥 Отметиться (+'+S.eg.streak.reward+')</button>')+'<p class="tag">🏆 Достижения: '+S.eg.ach_done+'/17</p></div>';
 return h+'</div>'
},

};
(async function(){
 try{if(tg)tg.expand()}catch(e){}
 if(!TOKEN){await initAuth()}
 if(!TOKEN){noAuthScreen();return}
 refresh()
})();
</script></body></html>"""


def session_user(request):
    token = request.query.get("token") or ""
    s = SESSIONS.get(token)
    if not s or datetime.now() > s["expires_at"]:
        return None, None
    return token, s["user_id"]

async def index_page(request):
    return aio_web.Response(text=LOGIN_PAGE, content_type="text/html")

async def api_login(request):
    data = await request.json()
    code = (data.get("code") or "").strip()
    entry = LOGIN_CODES.get(code)
    if not entry or entry["used"] or datetime.now() > entry["expires_at"]:
        return aio_web.json_response({"ok": False, "message": "Код не найден, истёк или уже использован"}, status=403)
    entry["used"] = True
    token = secrets.token_hex(16)
    SESSIONS[token] = {"user_id": entry["user_id"], "expires_at": datetime.now() + timedelta(hours=SESSION_LIFETIME_HOURS)}
    return aio_web.json_response({"ok": True, "token": token})

# ================= АВТОВХОД ЧЕРЕЗ TELEGRAM MINI APP =================
def verify_init_data(init_data: str):
    try:
        pairs = dict(parse_qsl(init_data, keep_blank_values=True))
        received_hash = pairs.get("hash")
        if not received_hash:
            return None
        check_string = "\n".join(
            f"{k}={v}" for k, v in sorted(parse_qsl(init_data, keep_blank_values=True)) if k != "hash")
        secret = hmac.new(b"WebAppData", TOKEN.encode(), hashlib.sha256).digest()
        calc = hmac.new(secret, check_string.encode(), hashlib.sha256).hexdigest()
        if not hmac.compare_digest(calc, received_hash):
            return None
        user = json.loads(pairs["user"])
        return int(user["id"])
    except Exception:
        return None

async def api_tg_auth(request):
    data = await request.json()
    user_id = verify_init_data(data.get("initData") or "")
    if not user_id:
        return aio_web.json_response({"ok": False}, status=403)
    create_user(user_id, str(user_id))
    token = secrets.token_hex(16)
    SESSIONS[token] = {"user_id": user_id, "expires_at": datetime.now() + timedelta(hours=SESSION_LIFETIME_HOURS)}
    return aio_web.json_response({"ok": True, "token": token})

def auth_body(request, data):
    token = (data.get("token") or request.headers.get("Authorization", "").replace("Bearer ", "")).strip()
    s = SESSIONS.get(token)
    if not s or datetime.now() > s["expires_at"]:
        return None, None
    return get_user(s["user_id"]), token

def err(msg):
    return aio_web.json_response({"ok": False, "error": msg})

def state_payload(user):
    uid = user["user_id"]
    prices = get_prices()
    backpack = [{"key": k, "name": ORES[k]["name"], "count": int(user.get(f"ore_{k}", 0) or 0),
                 "price": prices.get(k, ORES[k]["price"])} for k in ORE_KEYS]
    bag_value = sum(x["count"] * x["price"] for x in backpack)
    pick = PICKAXE_BY_KEY.get(user.get("pickaxe_key", "wood"), PICKAXES[0])
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT user_id, username, balance FROM users ORDER BY balance DESC, level DESC LIMIT 10")
    top_rich = [[r[1], r[2], img_url(f"avatar_{r[0]}." + ("gif" if avatar_is_gif(r[0]) else "jpg"))] for r in cur.fetchall()]
    cur.execute("SELECT user_id, username, level FROM users ORDER BY level DESC, balance DESC LIMIT 10")
    top_level = [[r[1], r[2], img_url(f"avatar_{r[0]}." + ("gif" if avatar_is_gif(r[0]) else "jpg"))] for r in cur.fetchall()]
    conn.close()
    if can_bonus(user):
        bonus_left = "доступен"
    else:
        h, m = hours_until_bonus(user)
        bonus_left = f"{h} ч {m} мин"
    loc_key = user.get("location_key") or "mine_1"
    cur_loc = LOCATION_BY_KEY.get(loc_key, LOCATIONS[0])
    locations = [{"key": l["key"], "name": l["name"], "mult": l["mult"], "level": l["level"], "desc": l["desc"],
                  "current": l["key"] == loc_key, "available": user["level"] >= l["level"],
                  "img": img_url(l["key"] + ".jpg")} for l in LOCATIONS]
    auto_lvl = int(user.get("auto_level") or 0)
    mins_left = 0
    if auto_lvl > 0 and user.get("auto_last_at"):
        end = datetime.fromisoformat(user["auto_last_at"]) + timedelta(hours=HARVESTER_COOLDOWN_HOURS)
        mins_left = max(0, int((end - datetime.now()).total_seconds() // 60))
    owned = get_user_characters(uid)
    characters = [{"key": c["key"], "name": c["name"], "bonus": c["bonus"], "chance": c["chance"],
                   "rar": c["rar"], "owned": c["key"] in owned,
                   "img": img_url(CHAR_IMG[c["key"]])} for c in CHARACTERS]
    user_q = quest_refresh(user)
    quests = {"items": [{"title": QUEST_TITLES[k], "n": min(int(user_q.get(f"q_{k}") or 0), g), "goal": g}
                        for k, g in QUEST_GOALS.items()],
              "reward": int(QUEST_REWARD * eco_mult(user)),
              "can_claim": all(min(int(user_q.get(f"q_{k}") or 0), g) >= g for k, g in QUEST_GOALS.items())
                           and not user_q.get("q_claimed")}
    keys = [p["key"] for p in PICKAXES]
    pidx = keys.index(user.get("pickaxe_key", "wood"))
    shop = [{"key": p["key"], "name": p["name"], "power": p["power"], "price": p["price"], "level": p["level"],
             "owned": i <= pidx, "next": i == pidx + 1, "img": img_url("pick_" + p["key"] + ".jpg")} for i, p in enumerate(PICKAXES)]
    roulette_info = "\\n".join(f"• {s['name']} — {int(s['chance'] * 100)}%" for s in ROULETTE_SECTORS)
    charges, chg_secs = mine_charges_sync(user["user_id"])
    bu = user.get("mine_block_until")
    mine_blocked_left = int(max(0, (datetime.fromisoformat(bu) - datetime.now()).total_seconds())) if bu else 0
    _ttl = ""
    try:
        _owned, _act = _titles_row(uid)
        if _act in _owned:
            _ttl = TITLES[_act][0]
    except Exception:
        _ttl = ""
    if not user.get("reg_at"):
        _now = datetime.now().strftime("%d.%m.%Y")
        try:
            update_user(uid, reg_at=_now)
        except Exception:
            pass
        user["reg_at"] = _now
    payload = {
        "ok": True,
        "charges": charges,
        "charges_max": MINE_MAX_CHARGES,
        "charges_next_min": max(1, (chg_secs + 59) // 60) if charges < MINE_MAX_CHARGES else 0,
        "username": user.get("username", ""),
        "title": _ttl, "reg_at": user.get("reg_at") or "",
        "balance": user["balance"], "xp": user["xp"],
        "xp_needed": xp_needed_for_next_level(user["level"]), "level": user["level"],
        "pickaxe": pick["name"], "pickaxe_img": img_url("pick_" + pick["key"] + ".jpg"),
        "avatar": (img_url(f"avatar_{uid}." + ("gif" if avatar_is_gif(uid) else "jpg"))
                   if user.get("avatar_file_id") or avatar_is_gif(uid) else None),
        "auto_img": img_url("auto_mine.jpg"),
        "top_img": img_url("top.jpg"),
        "backpack": backpack, "bag_value": bag_value,
        "mine_ready": not mine_blocked_left, "mine_wait": mine_blocked_left,
        "bonus_ready": can_bonus(user), "bonus_left": bonus_left,
        "case_ready": can_case(user), "case_hours": get_setting("case_hours", CASE_COOLDOWN_HOURS),
        "shop": shop, "top_rich": top_rich, "top_level": top_level,
        "locations": locations, "location": cur_loc["name"], "location_img": img_url(loc_key + ".jpg"),
        "auto_level": auto_lvl, "auto_mins_left": mins_left if auto_lvl > 0 else None,
        "auto_next_price": auto_next_price(auto_lvl + 1) if auto_lvl < HARVESTER_MAX_LEVEL else None,
        "characters": characters, "char_bonus": char_bonus_percent_with_stars(uid),
        "mats": mats_get(uid),
        "owned_chars": [{"key": k, "name": (get_char(k) or {}).get("name", k),
                         "rar": (get_char(k) or {}).get("rar", "обычный"),
                         "eff": round((get_char(k) or {}).get("bonus", 0) * char_star_mult(uid, k), 1),
                         "stars": char_stars(uid, k),
                         "img": img_url(CHAR_IMG.get(k, ""))} for k in owned],
        "skips": user.get("time_skips", 0) or 0,
        "crystals": crystals_get(uid),
        "disc": get_discount(uid)[0], "jack": get_discount(uid)[2],
        "cshop": CRYSTAL_SHOP,
        "skip_prices": {"1": skip_pack_price(1), "10": skip_pack_price(10), "100": skip_pack_price(100)},
        "quests": quests,
        "roulette_open": user["level"] >= ROULETTE_MIN_LEVEL,
        "roulette_min_level": ROULETTE_MIN_LEVEL,
        "roulette_min": ROULETTE_MIN_BET, "roulette_max": ROULETTE_MAX_BET,
        "roulette_info": roulette_info,
        "profile": profile_text(uid),
        "bank_dep": int(user.get("bank_deposit", 0) or 0),
        "bank_acc": bank_accrued(user),
        "potions": [{"idx": i, "type": p["type"], "mult": p["mult"], "minutes": p["minutes"], "price": p["price"]} for i, p in enumerate(POTIONS)],
        "potions_active": {t: v["mult"] for t, v in get_active_potions(user).items()},
    }
    prog = expedition_progress(uid)
    payload["exp_progress"] = None if not prog else {
        "tier_name": prog["tier"]["name"], "hours": prog["hours"], "coins": prog["coins"],
        "fatigue": int(prog["fatigue"]), "food": int(prog["food"]), "failed": prog["failed"],
        "power": prog["power"], "team": prog["team"],
        "gained": {k: v for k, v in prog["gained"].items() if v}}
    pv = eg_passives(user)
    bs = boss_get()
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT COALESCE(damage, 0) FROM boss_hits WHERE user_id = ?", (uid,))
    _r = cur.fetchone(); my_dmg = _r[0] if _r else 0
    cur.execute("SELECT user_id, damage FROM boss_hits ORDER BY damage DESC LIMIT 5")
    _top = cur.fetchall(); conn.close()
    arts_owned = set(_json_col(user, "artifacts"))
    user_lv = user["level"]
    _pc = get_conn(); _pcr = _pc.cursor()
    _pcr.execute("SELECT id, pet_key, level FROM pets WHERE user_id = ? ORDER BY id", (uid,))
    _pet_rows = _pcr.fetchall(); _pc.close()

    payload["eg"] = {
        "passives": pv,
        "boss": {"name": BOSS_STAGES[min(bs["stage"], len(BOSS_STAGES) - 1)],
                 "stage": bs["stage"] + 1, "hp": bs["hp"], "max": bs["max_hp"],
                 "alive": bs["alive"], "next_in_min": bs["next_in_min"],
                 "my_dmg": my_dmg,
                 "cd": max(0, int(BOSS_ATTACK_CD_SEC - (datetime.now() - datetime.fromisoformat(user["boss_last"])).total_seconds())) if user.get("boss_last") else 0,
                 "top": [[(get_user(r[0]) or {}).get("username", str(r[0])), r[1]] for r in _top]},
        "artifacts": [{"idx": i, "icon": art["name"].split()[0], "name": art["name"],
                       "cost_coins": art["coins"], "cost_ores": art["ores"],
                       "bonus": art["b"], "lvl": art["lvl"], "owned": art["key"] in arts_owned,
                       "can": user_lv >= art["lvl"]} for i, art in enumerate(ARTIFACTS)],
        "pets": [{"id": pid, "key": key,
                   "name": PET_BY_KEY[key]["name"], "icon": PET_BY_KEY[key]["icon"],
                   "level": lvl, "stat": STAT_NAMES[PET_BY_KEY[key]["stat"]],
                   "bonus": PET_BY_KEY[key]["base"] + lvl * PET_BY_KEY[key]["per_lvl"],
                   "feed_cost": pet_feed_cost(lvl)} for pid, key, lvl in _pet_rows],
        "tower": {"floor": int(user.get("tower_floor", 1) or 1),
                  "power": player_power(user, pv),
                  "cd": max(0, int(TOWER_CD_SEC - (datetime.now() - datetime.fromisoformat(user["tower_last"])).total_seconds())) if user.get("tower_last") else 0},
        "streak": {"count": int(user.get("streak_count", 0) or 0),
                   "claimed": user.get("streak_last") == datetime.now().strftime("%Y-%m-%d"),
                   "reward": int(min(8000, 500 + (int(user.get("streak_count", 0) or 0) + (1 if user.get("streak_last") != datetime.now().strftime("%Y-%m-%d") else 0)) * 250) * eco_mult(user))},
        "ach_done": len(_json_col(user, "achievements")),
    }
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT id, pet_key, level, stars FROM pets WHERE user_id = ? ORDER BY id", (uid,))
    pets_rows = cur.fetchall(); conn.close()
    payload["eg"]["pets"] = [{"id": pid, "icon": PET_BY_KEY[k]["icon"], "name": PET_BY_KEY[k]["name"],
                              "level": lvl,
                              "stars": int(stars or 0),
                              "bonus": round((PET_BY_KEY[k]["base"] + lvl * PET_BY_KEY[k]["per_lvl"]) * pet_star_mult(stars), 1),
                              "stat": STAT_NAMES[PET_BY_KEY[k]["stat"]],
                              "feed_cost": pet_feed_cost(lvl),
                              "feed_ore": ORES[PET_FEED_ORE.get(k, ("stone", 5))[0]]["name"] + " ×" + str(PET_FEED_ORE.get(k, ("stone", 5))[1] + lvl // 2)}
                             for pid, k, lvl, stars in pets_rows if k in PET_BY_KEY]
    return payload

async def api_state(request):
    data = await request.json()
    user, token = auth_body(request, data)
    if not user:
        return aio_web.json_response({"ok": False, "error": "Сессия истекла. Получи новый вход: «📱 Приложение» или /panel"}, status=403)
    try:
        return aio_web.json_response(state_payload(user))
    except Exception as e:
        import traceback, sys as _sys
        tb = traceback.format_exc()
        print("[PANEL][state_payload] ERROR\n" + tb, flush=True)
        return aio_web.json_response({"ok": False, "error": f"Ошибка панели: {type(e).__name__}: {e}"}, status=500)

async def api_mine(request):
    data = await request.json()
    user, token = auth_body(request, data)
    if not user:
        return aio_web.json_response({"ok": False, "error": "Сессия истекла"}, status=403)
    msg = perform_mine(user["user_id"])
    u = get_user(user["user_id"])
    return aio_web.json_response({"ok": not msg.startswith(("Подожди", "😴", "🧱")), "message": msg,
                                  "balance": u["balance"], "level": u["level"]})

async def api_sell(request):
    data = await request.json()
    user, token = auth_body(request, data)
    if not user:
        return aio_web.json_response({"ok": False, "error": "Сессия истекла"}, status=403)
    msg = perform_sell(user["user_id"])
    u = get_user(user["user_id"])
    return aio_web.json_response({"ok": not msg.startswith("Рюкзак пуст"), "message": msg, "balance": u["balance"]})

async def api_bonus(request):
    data = await request.json()
    user, token = auth_body(request, data)
    if not user:
        return aio_web.json_response({"ok": False, "error": "Сессия истекла"}, status=403)
    amount, msg = perform_bonus_core(user["user_id"])
    u = get_user(user["user_id"])
    return aio_web.json_response({"ok": amount is not None, "message": msg, "balance": u["balance"]})

async def api_case(request):
    data = await request.json()
    user, token = auth_body(request, data)
    if not user:
        return aio_web.json_response({"ok": False, "error": "Сессия истекла"}, status=403)
    reward, msg = perform_case(user["user_id"])
    u = get_user(user["user_id"])
    return aio_web.json_response({"ok": reward is not None, "message": msg, "balance": u["balance"]})

async def api_quests(request):
    data = await request.json()
    user, token = auth_body(request, data)
    if not user:
        return aio_web.json_response({"ok": False, "error": "Сессия истекла"}, status=403)
    ok, msg = claim_quests(user["user_id"])
    u = get_user(user["user_id"])
    return aio_web.json_response({"ok": ok, "message": msg, "balance": u["balance"]})

async def api_roulette(request):
    data = await request.json()
    user, token = auth_body(request, data)
    if not user:
        return aio_web.json_response({"ok": False, "error": "Сессия истекла"}, status=403)
    if data.get("bet") is None:
        return aio_web.json_response({"ok": True, "message": f"Ставка от {ROULETTE_MIN_BET} до {ROULETTE_MAX_BET} монет"})
    try:
        bet = int(data["bet"])
    except (TypeError, ValueError):
        return err("Ставка — число")
    sector, msg, delta = perform_spin(user["user_id"], bet)
    u = get_user(user["user_id"])
    return aio_web.json_response({"ok": sector is not None, "message": msg, "balance": u["balance"], "sector": sector})

async def api_buy(request):
    data = await request.json()
    user, token = auth_body(request, data)
    if not user:
        return aio_web.json_response({"ok": False, "error": "Сессия истекла"}, status=403)
    wanted = next((p for p in PICKAXES if p["key"] == data.get("key")), None)
    if not wanted:
        return err("Такой кирки нет")
    keys = [p["key"] for p in PICKAXES]
    if keys.index(wanted["key"]) != keys.index(user.get("pickaxe_key", "wood")) + 1:
        return err("Покупай по порядку")
    if user["level"] < wanted["level"]:
        return err(f"Нужен уровень {wanted['level']}")
    discount, base, jackpot = get_discount(user["user_id"])
    price = int(wanted["price"] * (100 - discount) / 100)
    if user["balance"] < price:
        return err(f"Нужно {price} монет (со скидкой {discount}%), у тебя {user['balance']}")
    update_user(user["user_id"], balance=user["balance"] - price, pickaxe_key=wanted["key"])
    if jackpot:
        consume_jackpot(user["user_id"])
    add_purchase(user["user_id"], wanted["key"], price)
    return aio_web.json_response({"ok": True, "message": f"Куплена кирка: {wanted['name']} за {price} монет!"})

async def api_location(request):
    data = await request.json()
    user, token = auth_body(request, data)
    if not user:
        return aio_web.json_response({"ok": False, "error": "Сессия истекла"}, status=403)
    loc = next((l for l in LOCATIONS if l["key"] == data.get("key")), None)
    if not loc:
        return err("Такой локации нет")
    if user["level"] < loc["level"]:
        return err(f"«{loc['name']}» откроется с {loc['level']} уровня")
    update_user(user["user_id"], location_key=loc["key"])
    return aio_web.json_response({"ok": True, "message": f"Локация: {loc['name']} ({loc['desc']})"})

async def api_auto_upgrade(request):
    data = await request.json()
    user, token = auth_body(request, data)
    if not user:
        return aio_web.json_response({"ok": False, "error": "Сессия истекла"}, status=403)
    lvl = int(user.get("auto_level") or 0)
    if lvl >= HARVESTER_MAX_LEVEL:
        return err("Максимальный уровень автосбора")
    price = auto_next_price(lvl + 1)
    if user["balance"] < price:
        return err(f"Не хватает монет: нужно {price}, у тебя {user['balance']}")
    kwargs = {"balance": user["balance"] - price, "auto_level": lvl + 1}
    if lvl == 0:
        kwargs["auto_last_at"] = datetime.now().isoformat()
    update_user(user["user_id"], **kwargs)
    return aio_web.json_response({"ok": True, "message": f"Автосборщик прокачан до уровня {lvl + 1}! Сбор раз в {HARVESTER_COOLDOWN_HOURS} часа."})

async def api_auto_collect(request):
    data = await request.json()
    user, token = auth_body(request, data)
    if not user:
        return aio_web.json_response({"ok": False, "error": "Сессия истекла"}, status=403)
    uid = user["user_id"]
    lvl = user.get("auto_level") or 0
    if lvl <= 0:
        return aio_web.json_response({"ok": False, "error": "Сначала купи автосборщик в магазине"})
    fresh = get_user(uid)
    left = harvester_mins_left(fresh)
    if left > 0:
        return aio_web.json_response({"ok": False, "error": f"Сборщик ещё копает — осталось {left // 60} ч. {left % 60} мин."})
    text = harvester_collect(uid)
    if not text:
        return aio_web.json_response({"ok": False, "error": "Пока нечего забирать"})
    return aio_web.json_response({"ok": True, "message": text})

async def api_promo(request):
    data = await request.json()
    user, token = auth_body(request, data)
    if not user:
        return aio_web.json_response({"ok": False, "error": "Сессия истекла"}, status=403)
    code = (data.get("code") or "").strip().upper()
    if not code:
        return err("Введи промокод")
    result, error = redeem_promo(user["user_id"], code)
    if error:
        return err(error)
    ptype, amount = result
    return aio_web.json_response({"ok": True, "message": f"Активирован: +{amount} {PROMO_TYPES.get(ptype, ptype)}"})

async def api_transfer(request):
    data = await request.json()
    user, token = auth_body(request, data)
    if not user:
        return aio_web.json_response({"ok": False, "error": "Сессия истекла"}, status=403)
    try:
        to_id = int(data.get("to_id"))
        amount = int(data.get("amount"))
    except (TypeError, ValueError):
        return err("ID и сумма — числа")
    moved, error = transfer_coins(user["user_id"], to_id, amount)
    if error:
        return err(error)
    u = get_user(user["user_id"])
    return aio_web.json_response({"ok": True, "message": f"Переведено {moved} монет игроку {to_id}!", "balance": u["balance"]})

async def img_handler(request):
    name = request.match_info.get("name", "")
    if "/" in name or ".." in name or not name:
        return aio_web.Response(status=404)
    real = find_img_file(name)
    path = os.path.join(IMG_DIR, real)
    if not os.path.exists(path):
        return aio_web.Response(status=404)
    ctype = ("image/png" if real.endswith(".png")
             else "image/webp" if real.endswith(".webp")
             else "image/gif" if real.endswith(".gif")
             else "image/jpeg")
    return aio_web.Response(body=open(path, "rb").read(), content_type=ctype)

async def panel_page(request):
    return aio_web.Response(text=PANEL_PAGE, content_type="text/html")

LANDING_HTML = """<!DOCTYPE html><html lang="ru"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>PRIME</title>
<style>
html,body{margin:0;height:100%;background:#000;overflow:hidden;font-family:-apple-system,'Segoe UI',Roboto,sans-serif}
.wrap{position:fixed;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-bottom:64px}
.fig{width:min(78vw,320px);animation:breathe 6s ease-in-out infinite;transform-origin:50% 32%}
.fig svg{width:100%;height:auto;display:block;filter:drop-shadow(0 0 22px rgba(255,255,255,.18))}
.logo{margin-top:18px;font-size:clamp(28px,8vw,40px);font-weight:600;letter-spacing:.52em;padding-left:.52em;
background:linear-gradient(90deg,#7d7d7d,#ffffff 55%,#cfcfcf);-webkit-background-clip:text;background-clip:text;color:transparent;
animation:glow 3.2s ease-in-out infinite;white-space:nowrap}
.bar{margin-top:26px;width:230px;height:3px;background:#242424;border-radius:3px;position:relative}
.bar i{position:absolute;top:0;left:0;height:100%;width:110px;border-radius:3px;
background:linear-gradient(90deg,rgba(255,255,255,0),#fff);animation:sweep 2.6s ease-in-out infinite}
.bar i::after{content:'';position:absolute;right:-5px;top:50%;width:9px;height:9px;margin-top:-4.5px;border-radius:50%;
background:#fff;box-shadow:0 0 12px 4px rgba(255,255,255,.75)}
.foot{position:fixed;left:0;right:0;bottom:calc(26px + env(safe-area-inset-bottom));color:#6d6d6d;font-size:14px;
line-height:1.55;text-align:center;padding:0 30px}
.btn{display:inline-block;margin-top:30px;padding:14px 36px;border:1px solid #3a3a3a;border-radius:999px;color:#eee;
text-decoration:none;font-size:15px;letter-spacing:.06em;background:#0d0d0d}
@keyframes breathe{0%,100%{transform:scale(1);opacity:.9}50%{transform:scale(1.028);opacity:1}}
@keyframes glow{0%,100%{filter:drop-shadow(0 0 6px rgba(255,255,255,.12))}50%{filter:drop-shadow(0 0 18px rgba(255,255,255,.35))}}
@keyframes sweep{0%,100%{transform:translateX(0)}50%{transform:translateX(120px)}}
</style></head><body>
<div class="wrap">
  <div class="fig"><svg viewBox="0 0 400 540" fill="none" xmlns="http://www.w3.org/2000/svg">
    <defs><linearGradient id="lg" x1="200" y1="0" x2="200" y2="540" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#a8a8a8"/><stop offset=".42" stop-color="#ffffff"/><stop offset="1" stop-color="#7f7f7f"/>
    </linearGradient></defs>
    <g stroke="url(#lg)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
      <path d="M196,64 C238,58 272,88 283,122 C288,140 286,154 283,166 C294,172 299,180 295,189 L309,212 C306,221 299,224 296,226 C304,232 305,238 298,242 C306,248 306,256 296,262 C300,270 296,280 285,286 C277,300 267,308 263,318 C261,334 259,348 257,360 C249,392 233,414 214,428 C196,442 176,470 168,540"/>
      <path d="M196,64 C158,62 126,88 111,124 C95,164 91,214 95,268 C99,332 95,398 83,470 C79,500 77,522 79,540"/>
      <path d="M150,112 C130,152 123,212 127,282 C131,352 125,422 111,502"/>
      <path d="M120,150 C108,196 104,252 107,312 C110,372 106,428 96,488"/>
      <path d="M232,238 C244,290 246,352 240,422 C236,470 238,510 236,540"/>
      <path d="M283,122 C270,152 262,182 258,212 C256,232 250,248 240,258"/>
      <path d="M295,178 C287,174 277,174 269,179"/>
      <path d="M299,196 C291,190 279,190 273,197 L299,197 M305,194 L299,197"/>
      <circle cx="285" cy="198" r="4.5"/>
      <path d="M276,205 C280,208 288,208 292,205"/>
      <path d="M238,190 C246,196 248,206 242,214 C238,220 232,220 230,216"/>
      <path d="M204,120 C188,140 178,168 174,200 C170,232 174,262 186,286"/>
    </g>
  </svg></div>
  <div class="logo">PRIME</div>
  <div class="bar"><i></i></div>
</div>
<div class="foot">Копай руду, качай кирки, собирай аниме-персонажей и лови джекпот.<br>Вход — по кнопке из бота.</div>
{{BOTBTN}}
</body></html>"""
ADMIN_PAGE_HTML = """<!DOCTYPE html><html lang="ru"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Админ — Аниме-шахты</title>
<style>
*{margin:0;box-sizing:border-box;font-family:'Segoe UI',sans-serif}
body{background:#0d0d0f;color:#fff;padding:16px}
.card{background:#1a1a1e;border-radius:16px;margin:10px 0;padding:14px}
h3{margin-bottom:8px}h1{font-size:22px;margin:6px 0}
input{width:100%;padding:10px;border-radius:8px;border:none;background:#24242a;color:#fff;font-size:15px;margin-top:6px}
.btn{width:100%;padding:11px;border:none;border-radius:12px;font-weight:700;font-size:15px;cursor:pointer;margin-top:8px}
.g{background:#c6ff00;color:#111}.b{background:#2d6cdf;color:#fff}.gr{background:#333;color:#999}
.tag{color:#8b8b95;font-size:13px}.ok{color:#c6ff00}.no{color:#ff6b6b}
table{width:100%;border-collapse:collapse}th,td{padding:5px 4px;text-align:left;border-bottom:1px solid #2a2a2e;font-size:13px}th{color:#999}
#msg{margin-top:10px;min-height:22px;font-weight:700}
select{width:100%;padding:10px;border-radius:8px;border:none;background:#24242a;color:#fff;font-size:15px;margin-top:6px}
</style></head><body>
<h1>⚙️ Админ-панель</h1>
<div class="card"><input id="tok" placeholder="Токен админа" type="password"><button class="btn g" onclick="saveTok()">Войти</button></div>
<div class="card"><h3>📊 Статистика</h3><div id="stats" class="tag">—</div></div>
<div class="card"><h3>👥 Выдать игроку</h3>
<input id="g_id" type="number" placeholder="ID игрока">
<select id="g_field"><option value="coins">Монеты</option><option value="xp">Опыт</option><option value="level">Уровень</option><option value="stone">🪨 Камень</option><option value="iron">⚪ Железо</option><option value="copper">🟤 Медь</option><option value="silver">⚪ Серебро</option><option value="gold">🟡 Золото</option><option value="ruby">🔴 Рубины</option><option value="diamond">💎 Алмазы</option><option value="mithril">🔮 Мифрил</option><option value="charges">⚡ Энергия (походы/башня)</option><option value="pickaxe">⛏️ Кирка (ключ ниже)</option><option value="char">🎭 Персонаж (ключ ниже)</option></select>
<input id="g_val" type="number" placeholder="Количество">
<input id="g_extra" placeholder="Ключ кирки или персонажа (только для них)">
<button class="btn b" onclick="give()">Выдать</button></div>
<div class="card"><h3>🎟 Промокод</h3>
<input id="p_code" placeholder="КОД">
<select id="p_type"><option value="money">Монеты</option><option value="xp">Опыт</option><option value="stone">Камень</option><option value="iron">Железо</option><option value="copper">Медь</option><option value="silver">Серебро</option><option value="gold">Золото</option><option value="ruby">Рубины</option><option value="diamond">Алмазы</option><option value="mithril">Мифрил</option></select>
<input id="p_amt" type="number" placeholder="Количество">
<input id="p_uses" type="number" placeholder="Активаций" value="10">
<button class="btn b" onclick="genpromo()">Создать</button></div>
<div class="card"><h3>📣 Рассылка всем</h3>
<textarea id="b_text" rows="3" style="width:100%;padding:10px;border-radius:8px;border:none;background:#24242a;color:#fff;font-size:15px" placeholder="Текст рассылки"></textarea>
<button class="btn r" onclick="broadcast()">Разослать</button></div>
<div class="card"><h3>👑 Администраторы</h3>
<input id="a_id" type="number" placeholder="ID игрока">
<button class="btn g" onclick="setadmin('grant')">👑 Выдать админку</button>
<button class="btn b" onclick="setadmin('revoke')">Снять админку</button>
<div id="admins" class="tag" style="margin-top:8px">—</div></div>
<div class="card"><h3>🏆 Топ-50 игроков</h3><div id="users">—</div></div>
<div id="msg"></div>
<script src="https://telegram.org/js/telegram-web-app.js"></script>
<script>
let TOK=localStorage.getItem('shaxty_admin')||'';
document.getElementById('tok').value=TOK;
function saveTok(){TOK=document.getElementById('tok').value.trim();localStorage.setItem('shaxty_admin',TOK);loadAll()}
function msg(m,ok){document.getElementById('msg').innerHTML=(ok?'<span class="ok">':'<span class="no">')+m+'</span>'}
async function adm(ep,body){
 const r=await fetch('/api/admin/'+ep,{method:'POST',headers:{'Content-Type':'application/json','X-Admin-Token':TOK},body:JSON.stringify(body||{})});
 if(r.status===403){msg('Неверный токен',false);throw new Error('auth')}
 return await r.json();
}
async function loadAll(){
 try{
  const s=await adm('stats');
  document.getElementById('stats').innerHTML='Игроков: <b>'+s.players+'</b> • Монет у всех: <b>'+s.coins+'</b> • Покупок: <b>'+s.purchases+'</b> • Промокодов: <b>'+s.promos+'</b> • Автосбор: <b>'+s.autos+'</b>';
  loadAdmins();
  const u=await adm('users');
  let h='<table><tr><th>ID</th><th>Игрок</th><th>Монеты</th><th>Ур.</th></tr>';
  u.users.forEach(x=>{h+='<tr><td>'+x[0]+'</td><td>'+String(x[1]).replace(/</g,'&lt;')+'</td><td>'+x[2]+'</td><td>'+x[3]+'</td></tr>'});
  document.getElementById('users').innerHTML=h+'</table>';
 }catch(e){}
}
async function give(){const d=await adm('give',{user_id:+document.getElementById('g_id').value,field:document.getElementById('g_field').value,value:+document.getElementById('g_val').value,extra:document.getElementById('g_extra').value.trim()});msg(d.message||d.error||'Готово',d.ok);if(d.ok)loadAll()}
async function setadmin(a){const d=await adm('setadmin',{user_id:+document.getElementById('a_id').value,action:a});msg(d.message||d.error||'Готово',d.ok);loadAdmins()}
async function loadAdmins(){try{const d=await adm('admins');document.getElementById('admins').innerHTML='Админы: <b>'+d.admins.join(', ')+'</b>'}catch(e){}}
async function genpromo(){const d=await adm('genpromo',{code:document.getElementById('p_code').value.trim(),ptype:document.getElementById('p_type').value,amount:+document.getElementById('p_amt').value,uses:+document.getElementById('p_uses').value});msg(d.message||d.error||'Готово',d.ok);if(d.ok)loadAll()}
async function broadcast(){if(!confirm('Разослать ВСЕМ игрокам?'))return;const d=await adm('broadcast',{text:document.getElementById('b_text').value.trim()});msg(d.message||d.error||'Готово',d.ok)}
if(TOK)loadAll();
</script></body></html>"""
# ================= ЛЕНДИНГ (любой неизвестный адрес) =================
async def landing_page(request):
    uname = (os.getenv("BOT_USERNAME") or "").strip().lstrip("@")
    btn = ""
    if uname:
        btn = '<a class="btn" href="https://t.me/' + uname + '">🎮 Открыть бота</a>'
    return aio_web.Response(text=LANDING_HTML.replace("{{BOTBTN}}", btn), content_type="text/html")

# ================= ВЕБ-АДМИНКА /admin =================
def admin_auth(request, data=None):
    tok = (request.headers.get("X-Admin-Token") or ((data or {}).get("token") or "")).strip()
    return bool(tok) and tok == ADMIN_TOKEN

async def admin_page(request):
    return aio_web.Response(text=ADMIN_PAGE_HTML, content_type="text/html")

async def api_admin_stats(request):
    data = await request.json()
    if not admin_auth(request, data):
        return aio_web.json_response({"ok": False}, status=403)
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT COUNT(*), COALESCE(SUM(balance),0) FROM users")
    n, total = cur.fetchone()
    cur.execute("SELECT COUNT(*) FROM purchase_history")
    purchases = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM promos")
    promos = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM users WHERE auto_level > 0")
    autos = cur.fetchone()[0]
    conn.close()
    return aio_web.json_response({"ok": True, "players": n, "coins": total, "purchases": purchases, "promos": promos, "autos": autos})

async def api_admin_give(request):
    data = await request.json()
    if not admin_auth(request, data):
        return aio_web.json_response({"ok": False}, status=403)
    try:
        uid = int(data.get("user_id") or 0)
        val = int(data.get("value") or 0)
    except (TypeError, ValueError):
        return err("ID и количество — числа")
    field = data.get("field") or ""
    u = get_user(uid)
    if not u:
        return err("Игрок с таким ID не найден")
    ADMIN_FIELD_MAP = {
        "coins": "balance", "level": "level", "charges": "mine_charges",
        "stone": "ore_stone", "iron": "ore_iron",
        "copper": "ore_copper", "silver": "ore_silver", "gold": "ore_gold",
        "ruby": "ore_ruby", "diamond": "ore_diamond", "mithril": "ore_mithril",
    }
    if field == "xp":
        add_xp_and_level_up(uid, u, val)
        return aio_web.json_response({"ok": True, "message": f"Выдано {val} опыта игроку {uid}"})
    if field == "pickaxe":
        pk = (data.get("extra") or "").strip().lower()
        if pk not in PICKAXE_BY_KEY:
            return err("Нет такой кирки: wood, stone, iron, gold, diamond, mithril, ruby, legendary")
        update_user(uid, pickaxe_key=pk)
        return aio_web.json_response({"ok": True, "message": f"Игроку {uid} выдана кирка: {PICKAXE_BY_KEY[pk]['name']}"})
    if field == "char":
        ck = (data.get("extra") or "").strip().lower()
        if not get_char(ck):
            return err("Нет такого персонажа — напиши ключ, например luffy, gojo, king")
        add_user_character(uid, ck)
        return aio_web.json_response({"ok": True, "message": f"Игроку {uid} выдан персонаж: {(get_char(ck) or {}).get('name')}"})
    if field not in ADMIN_FIELD_MAP:
        return err("Неизвестное поле")
    col = ADMIN_FIELD_MAP[field]
    new_val = max(0, int(u.get(col, 0) or 0) + val)
    update_user(uid, **{col: new_val})
    return aio_web.json_response({"ok": True, "message": f"Игроку {uid}: {field} = {new_val}"})

async def api_admin_genpromo(request):
    data = await request.json()
    if not admin_auth(request, data):
        return aio_web.json_response({"ok": False}, status=403)
    code = (data.get("code") or "").strip().upper()
    ptype = (data.get("ptype") or "money").strip()
    amount = int(data.get("amount") or 0)
    uses = int(data.get("uses") or 1)
    if not code:
        return err("Придумай код промокода")
    if ptype not in PROMO_TYPES:
        return err("Тип: " + ", ".join(PROMO_TYPES))
    create_promo(code, ptype, amount, uses)
    return aio_web.json_response({"ok": True, "message": f"Промокод {code}: {amount} {PROMO_TYPES[ptype]}, активаций {uses}"})

async def api_admin_broadcast(request):
    data = await request.json()
    if not admin_auth(request, data):
        return aio_web.json_response({"ok": False}, status=403)
    text = (data.get("text") or "").strip()
    if not text:
        return err("Пустой текст рассылки")
    BROADCAST_QUEUE.append(text)
    return aio_web.json_response({"ok": True, "message": "Рассылка поставлена в очередь"})

async def api_admin_users(request):
    data = await request.json()
    if not admin_auth(request, data):
        return aio_web.json_response({"ok": False}, status=403)
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT user_id, username, balance, level FROM users ORDER BY balance DESC LIMIT 50")
    rows = [list(r) for r in cur.fetchall()]
    conn.close()
    return aio_web.json_response({"ok": True, "users": rows})

async def api_admin_setadmin(request):
    data = await request.json()
    if not admin_auth(request, data):
        return aio_web.json_response({"ok": False}, status=403)
    try:
        uid = int(data.get("user_id") or 0)
    except (TypeError, ValueError):
        return err("ID должен быть числом")
    action = (data.get("action") or "").strip()
    if action == "grant":
        if not get_user(uid):
            return err("Игрок не найден в базе")
        grant_admin(uid)
        return aio_web.json_response({"ok": True, "message": f"Игрок {uid} теперь админ"})
    if action == "revoke":
        if uid in ADMIN_IDS:
            return err("Это главный админ — его снять нельзя")
        revoke_admin(uid)
        return aio_web.json_response({"ok": True, "message": f"Админка снята с {uid}"})
    return err("Действие: grant или revoke")

async def api_admin_admins(request):
    data = await request.json()
    if not admin_auth(request, data):
        return aio_web.json_response({"ok": False}, status=403)
    ids = sorted(set(list_admins()) | ADMIN_IDS)
    return aio_web.json_response({"ok": True, "admins": ids})

async def broadcast_worker():
    while True:
        try:
            if not BROADCAST_QUEUE:
                await asyncio.sleep(2)
                continue
            text = BROADCAST_QUEUE.pop(0)
            conn = get_conn(); cur = conn.cursor()
            cur.execute("SELECT user_id FROM users")
            ids = [r[0] for r in cur.fetchall()]
            conn.close()
            for uid in ids:
                try:
                    await bot.send_message(uid, text)
                except Exception:
                    pass
                await asyncio.sleep(0.05)
        except Exception:
            await asyncio.sleep(2)

def run_web():
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    app = aio_web.Application()
    app.router.add_get("/", index_page)
    app.router.add_get("/panel", panel_page)
    app.router.add_get("/app", panel_page)
    app.router.add_get("/admin", admin_page)
    app.router.add_post("/api/admin/stats", api_admin_stats)
    app.router.add_post("/api/admin/give", api_admin_give)
    app.router.add_post("/api/admin/genpromo", api_admin_genpromo)
    app.router.add_post("/api/admin/broadcast", api_admin_broadcast)
    app.router.add_post("/api/admin/users", api_admin_users)
    app.router.add_post("/api/admin/setadmin", api_admin_setadmin)
    app.router.add_post("/api/admin/admins", api_admin_admins)
    app.router.add_post("/api/login", api_login)
    app.router.add_post("/api/tg_auth", api_tg_auth)
    app.router.add_post("/api/state", api_state)
    app.router.add_post("/api/mine", api_mine)
    app.router.add_post("/api/sell", api_sell)
    app.router.add_post("/api/bonus", api_bonus)
    app.router.add_post("/api/case", api_case)
    app.router.add_post("/api/quests", api_quests)
    app.router.add_post("/api/roulette", api_roulette)
    app.router.add_post("/api/buy", api_buy)
    app.router.add_post("/api/location", api_location)
    app.router.add_post("/api/auto_upgrade", api_auto_upgrade)
    app.router.add_post("/api/auto_collect", api_auto_collect)
    app.router.add_post("/api/promo", api_promo)
    app.router.add_post("/api/transfer", api_transfer)
    app.router.add_post("/api/bank", api_bank)
    app.router.add_post("/api/potion", api_potion)
    app.router.add_post("/api/expedition", api_expedition)
    app.router.add_post("/api/skip", api_skip)
    app.router.add_post("/api/skipbuy", api_skipbuy)
    app.router.add_post("/api/d3", api_d3)
    app.router.add_get("/img/{name}", img_handler)
    register_patch_routes(app)
    app.router.add_get("/{tail:.*}", landing_page)
    port = int(os.getenv("PORT", 8080))
    runner = aio_web.AppRunner(app)
    loop.run_until_complete(runner.setup())
    site = aio_web.TCPSite(runner, "0.0.0.0", port)
    loop.run_until_complete(site.start())
    print("[WEB] панель запущена на порту", port, flush=True)
    loop.run_forever()


# ============================================================
# ============ РАСШИРЕНИЕ: БАНК, СОКРОВИЩНИЦЫ, ОБВАЛ, ЗЕЛЬЯ ==
# ============================================================
# Ничего из исходного кода не удалено. Нужные функции и клавиатуры просто
# ПЕРЕОПРЕДЕЛЕНЫ ниже (в Python позднее определение перекрывает раннее),
# а новые хендлеры зарегистрированы последними — в aiogram 3 они проверяются
# первыми, поэтому кнопки «🏦 Банк» и «🧪 Зелья» работают поверх запасного
# текстового хендлера.

import json as _json

# --- Банк ---
BANK_RATE_PER_HOUR = 2.0   # % в час на вклад
BANK_MAX_HOURS = 24        # проценты капают максимум за 24 часа (потолок +48%)
BANK_MIN_DEPOSIT = 100     # минимальный взнос (кроме «Вложить всё»)

# --- Обвал шахты ---
COLLAPSE_CHANCE_PCT = 0.5  # базовый шанс обвала за копку, % (можно менять: /set_config collapse_percent <число>)
COLLAPSE_MAX_PCT = 3.0     # потолок шанса в самых глубоких шахтах

# --- Сокровищницы ---
TREASURE_CHANCE_PCT = 1.2  # шанс найти сокровищницу за копку, %

# --- Зелья: тип, множитель, длительность (мин), цена ---
POTIONS = [
    {"type": "coins", "mult": 2,  "minutes": 20, "price": 1500},
    {"type": "coins", "mult": 5,  "minutes": 20, "price": 12000},
    {"type": "coins", "mult": 10, "minutes": 15, "price": 75000},
    {"type": "xp",    "mult": 2,  "minutes": 20, "price": 1500},
    {"type": "xp",    "mult": 5,  "minutes": 20, "price": 12000},
    {"type": "xp",    "mult": 10, "minutes": 15, "price": 75000},
    {"type": "ore",   "mult": 2,  "minutes": 20, "price": 1500},
    {"type": "ore",   "mult": 5,  "minutes": 20, "price": 12000},
    {"type": "ore",   "mult": 10, "minutes": 15, "price": 75000},
    {"type": "luck",  "mult": 2,  "minutes": 20, "price": 2500},
    {"type": "luck",  "mult": 5,  "minutes": 20, "price": 20000},
    {"type": "luck",  "mult": 10, "minutes": 15, "price": 120000},
]
POTION_ICON = {"coins": "💰", "xp": "📈", "ore": "⛏️", "luck": "🍀"}
POTION_WORD = {"coins": "монет", "xp": "опыта", "ore": "руды", "luck": "удачи"}
POTION_DESC = {
    "coins": "множит монеты с продажи руды и с экспедиций",
    "xp":    "множит опыт с копки и экспедиций",
    "ore":   "множит добычу руды за копку",
    "luck":  "множит шанс найти редкую руду",
}
for _p in POTIONS:
    _p["name"] = f"{POTION_ICON[_p['type']]} Зелье {POTION_WORD[_p['type']]} ×{_p['mult']}"
POTION_BY_BUTTON = {p["name"]: p for p in POTIONS}


def _ext_migrate():
    """Добавляет новые колонки в таблицу users (безопасно, если уже есть)."""
    with db_lock:
        conn = get_conn()
        cur = conn.cursor()
        for col, typ in [("bank_deposit", "INTEGER DEFAULT 0"),
                         ("bank_last_ts", "TEXT"),
                         ("potions", "TEXT")]:
            try:
                cur.execute(f"ALTER TABLE users ADD COLUMN {col} {typ}")
            except sqlite3.OperationalError:
                pass
        conn.commit()
        conn.close()

_ext_migrate()


# ================= ЗЕЛЬЯ (логика) =================
def get_active_potions(user):
    """Возвращает {тип: {"mult": м, "until": datetime}} только по живым зельям."""
    try:
        data = _json.loads(user.get("potions") or "{}")
    except Exception:
        data = {}
    now = datetime.now()
    active = {}
    for ptype, info in (data or {}).items():
        try:
            until = datetime.fromisoformat(info["until"])
        except Exception:
            continue
        if until > now:
            active[ptype] = {"mult": int(info.get("mult", 2)), "until": until}
    return active


def potion_active(user, ptype):
    return get_active_potions(user).get(ptype, {}).get("mult", 1)


def grant_potion(user_id, ptype, mult, minutes):
    """Выдаёт зелье. Если уже действует более сильное — не понижает (возвращает False)."""
    user = get_user(user_id)
    if not user:
        return False
    data = get_active_potions(user)
    cur = data.get(ptype)
    new_until = datetime.now() + timedelta(minutes=minutes)
    if cur and cur["mult"] >= mult:
        # такое же или более сильное зелье уже активено — продлеваем время
        data[ptype] = {"mult": mult, "until": max(cur["until"], new_until).isoformat()}
    else:
        data[ptype] = {"mult": mult, "until": new_until.isoformat()}
    update_user(user_id, potions=_json.dumps(data, ensure_ascii=False))
    return True


def potions_status_line(user):
    active = get_active_potions(user)
    if not active:
        return None
    now = datetime.now()
    parts = []
    for ptype, info in active.items():
        mins = max(1, int((info["until"] - now).total_seconds() // 60) + 1)
        parts.append(f"{POTION_ICON[ptype]} {POTION_WORD[ptype]} ×{info['mult']} ({mins} мин)")
    return "🧪 Зелья: " + ", ".join(parts)


# ================= БАНК (логика) =================
def bank_accrued(user):
    dep = int(user.get("bank_deposit", 0) or 0)
    ts = user.get("bank_last_ts")
    if dep <= 0 or not ts:
        return 0
    try:
        hours = (datetime.now() - datetime.fromisoformat(ts)).total_seconds() / 3600
    except ValueError:
        return 0
    hours = max(0.0, min(BANK_MAX_HOURS, hours))
    return int(dep * BANK_RATE_PER_HOUR / 100 * hours)


def bank_info_text(user):
    dep = int(user.get("bank_deposit", 0) or 0)
    accrued = bank_accrued(user)
    text = (
        "🏦 Б А Н К\n\n"
        f"💰 Вклад: {dep} монет\n"
        f"📈 Начислено процентов: {accrued} монет ({BANK_RATE_PER_HOUR:g}% в час)\n"
        f"💼 В кармане: {user['balance']} монет\n\n"
        "Проценты капают даже офлайн — максимум за "
        f"{BANK_MAX_HOURS} ч (потолок +{int(BANK_MAX_HOURS * BANK_RATE_PER_HOUR)}% к вкладу).\n\n"
        "⚠️ ОБВАЛ ШАХТЫ: с малым шансом потолок в шахте обрушается и ты теряешь "
        "весь рюкзак И монеты из кармана. Но вклад в банке остаётся целым — "
        "поэтому надёжные бабосики держи в банке!"
    )
    return text


def bank_keyboard():
    return ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text="💰 Вложить 10%"), KeyboardButton(text="💰 Вложить 25%")],
        [KeyboardButton(text="💰 Вложить 50%"), KeyboardButton(text="💰 Вложить всё")],
        [KeyboardButton(text="🏦 Забрать вклад"), KeyboardButton(text="🔙 Назад")],
    ], resize_keyboard=True, input_field_placeholder="Выбери действие ⬇️")


def bank_deposit(uid, amount):
    user = get_user(uid)
    if not user:
        return None
    amount = int(amount)
    if amount <= 0 or user["balance"] < amount:
        return None
    dep = int(user.get("bank_deposit", 0) or 0) + bank_accrued(user) + amount
    update_user(uid, bank_deposit=dep, balance=user["balance"] - amount,
                bank_last_ts=datetime.now().isoformat())
    return dep


def bank_withdraw(uid):
    user = get_user(uid)
    if not user:
        return None
    dep = int(user.get("bank_deposit", 0) or 0)
    if dep <= 0:
        return None, 0
    accrued = bank_accrued(user)
    payout = dep + accrued
    update_user(uid, bank_deposit=0, bank_last_ts=None,
                balance=user["balance"] + payout)
    return payout, accrued


# ================= СОКРОВИЩНИЦЫ (логика) =================
def try_treasure(user, loc_mult):
    """С малым шансом в шахте попадается сокровищница. Возвращает словарь или None."""
    if random.random() * 100 >= TREASURE_CHANCE_PCT:
        return None
    level = user["level"]
    roll = random.random()
    if roll < 0.70:
        name = "🪙 Малая сокровищница"
        coins = int(random.uniform(0.8, 1.3) * 800 * (1 + level * 0.15) * loc_mult)
        ore = random.choice([{"silver": random.randint(1, 2)}, {"gold": 1},
                             {"iron": random.randint(2, 4)}])
    elif roll < 0.95:
        name = "🎁 Большая сокровищница"
        coins = int(random.uniform(0.8, 1.3) * 5000 * (1 + level * 0.20) * loc_mult)
        ore = random.choice([{"gold": random.randint(1, 3)}, {"ruby": random.randint(1, 2)},
                             {"diamond": 1}])
    else:
        name = "🌟 ЛЕГЕНДАРНАЯ сокровищница"
        coins = int(random.uniform(0.8, 1.3) * 25000 * (1 + level * 0.25) * loc_mult)
        ore = {"mithril": random.randint(1, 3)}
    gift = random.choice(POTIONS) if random.random() < 0.35 else None
    return {"name": name, "coins": coins, "ore": ore, "gift": gift}


def treasure_text_lines(treasure):
    lines = [f"\n✨ {treasure['name']}!"]
    lines.append(f"💰 Найдено монет: +{treasure['coins']}")
    for k, v in treasure["ore"].items():
        lines.append(f"📦 Найдена руда: {ORES[k]['name']} × {v}")
    if treasure["gift"]:
        g = treasure["gift"]
        lines.append(f"🎁 Внутри лежало зелье: {g['name']} (действует {g['minutes']} мин) — активировано!")
    return lines



# --- Экспедиция: зелье монет добавляет монеты к награде ---
_orig_expedition_finish = expedition_finish

_EXP_MATS_NOTE = ""


def expedition_finish(user_id, full=True):
    global _EXP_MATS_NOTE
    _EXP_MATS_NOTE = ""
    res = _orig_expedition_finish(user_id, full)
    if res is None:
        return res
    prog, gained, coins, total_xp = res
    user = get_user(user_id)
    coin_mult = potion_active(user, "coins")
    if coin_mult != 1 and coins > 0:
        extra = int(coins * (coin_mult - 1))
        update_user(user_id, balance=user["balance"] + extra)
        coins += extra
    if full:
        rar = int((prog.get("tier") or {}).get("rar", 0))
        common = (1, 2, 3)[min(rar, 2)]
        rare = 1 if (rar >= 2 and random.random() < 0.5) else 0
        if common: mats_add(user_id, "mat_common", common)
        if rare: mats_add(user_id, "mat_rare", rare)
        if common or rare:
            note = f"🧱 {MATS_NAMES['mat_common']} +{common}"
            if rare: note += f", 🌀 {MATS_NAMES['mat_rare']} +{rare}"
            _EXP_MATS_NOTE = f"\n⛏ Материалы для звёзд: {note}"
    return prog, gained, coins, total_xp


def _title_line(user_id):
    try:
        owned, active = _titles_row(user_id)
        if active in owned:
            return f"🏅 Титул: {TITLES[active][0]}"
    except Exception:
        pass
    return "🏅 Титул: —"


# ================= ПРОФИЛЬ (+ Банк и Зелья) =================
def profile_text(user_id):
    user = get_user(user_id)
    if not user:
        return "Сначала запусти бота через /start"
    pick = PICKAXE_BY_KEY[user["pickaxe_key"]]
    needed = xp_needed_for_next_level(user["level"])
    filled = max(0, min(10, int(user["xp"] * 10 // needed))) if needed else 10
    bar = "▰" * filled + "▱" * (10 - filled)
    backpack = ", ".join(
        f"{ORES[key]['name']} × {user.get(f'ore_{key}', 0)}"
        for key in ORE_KEYS if user.get(f"ore_{key}", 0) > 0
    ) or "пусто"
    discount, base, jackpot = get_discount(user_id)
    charges_now, chg_next = mine_charges_sync(user_id)
    charge_line = (f"⚡ Энергия (походы/башня): {charges_now}/{MINE_MAX_CHARGES} — полны!"
                   if charges_now >= MINE_MAX_CHARGES else
                   f"⚡ Энергия (походы/башня): {charges_now}/{MINE_MAX_CHARGES} (+1 через {chg_next // 60} мин {chg_next % 60} сек)")
    h_lvl = user.get("auto_level") or 0
    harv_line = "🤖 Сборщик: " + (f"ур. {h_lvl} ({'готов' if harvester_mins_left(user) == 0 else 'на перезарядке'})" if h_lvl else "нет")
    exp_line = "🧭 Экспедиция: " + ("отряд в пути" if user.get("exp_tier") else "не начата")
    chars = get_user_characters(user_id)
    pot_line = potions_status_line(user) or "🧪 Зелья: нет активных"
    text = (
        f"👤 П Р О Ф И Л Ь\n\n"
        f"🧑 Игрок: {user['username']}\n"
        f"{_title_line(user_id)}\n"
        f"🏅 Уровень: {user['level']}   📊 Опыт: {user['xp']} / {needed}\n"
        f"{bar}\n\n"
        f"💰 Баланс: {user['balance']} монет\n"
        f"🏦 Банк (вклад): {int(user.get('bank_deposit', 0) or 0)} монет\n"
        f"⛏️ Кирка: {pick['name']} (сила {pick['power']})\n"
        f"🗺 Локация: {current_location(user)['name']}\n"
        f"{charge_line}\n\n"
        f"🎒 Рюкзак: {backpack}\n"
        f"🎭 Коллекция: {len(chars)} персонажей (+{char_bonus_percent_with_stars(user_id)}% к добыче)\n\n"
        f"{pot_line}\n"
        f"🏷 Скидка: {discount}%" + (f" (базовая {base}% + джекпот {jackpot}%)" if jackpot else "") + "\n"
        f"⏰ Бонус: {'доступен' if can_bonus(user) else 'ещё не скоро'}\n"
        f"📦 Кейс: {'доступен' if can_case(user) else 'уже открыт сегодня'}\n"
        f"🎲 Рулетка: {'открыта' if user['level'] >= ROULETTE_MIN_LEVEL else f'с {ROULETTE_MIN_LEVEL} уровня'}\n"
        f"{harv_line}\n"
        f"{exp_line}\n"
        f"⏩ Скипы времени: {user.get('time_skips', 0) or 0}\n\n"
        f"🖼 Аватарка: нажми «🖼 Сменить аву» и пришли фото/GIF (GIF — с {GIF_AVATAR_MIN_LEVEL} уровня!)"
    )
    return text


# ================= ХЕНДЛЕРЫ: БАНК =================
@dp.message(Command("банк"))
@dp.message(F.text == "🏦 Банк")
async def bank_handler(message: Message):
    user = ensure_user(message)
    await message.answer(bank_info_text(user), reply_markup=bank_keyboard())


@dp.message(F.text.in_({"💰 Вложить 10%", "💰 Вложить 25%", "💰 Вложить 50%", "💰 Вложить всё"}))
async def bank_deposit_handler(message: Message):
    user = ensure_user(message)
    uid = user["user_id"]
    pct_text = message.text.replace("💰 Вложить ", "")
    if pct_text == "всё":
        amount = int(user["balance"])
    else:
        amount = int(user["balance"] * int(pct_text.rstrip("%")) // 100)
    if amount <= 0:
        await message.answer("Карман пуст — копай руду и продавай её, потом приходи 🙂", reply_markup=bank_keyboard())
        return
    if pct_text != "всё" and amount < BANK_MIN_DEPOSIT:
        await message.answer(f"❌ Минимальный взнос — {BANK_MIN_DEPOSIT} монет. "
                             f"В {pct_text} от твоего баланса помещается только {amount}. "
                             "Попробуй «💰 Вложить всё».", reply_markup=bank_keyboard())
        return
    new_dep = bank_deposit(uid, amount)
    await message.answer(
        f"🏦 Вклад принят: +{amount} монет.\n"
        f"💰 В банке: {new_dep} монет ({BANK_RATE_PER_HOUR:g}% в час).\n"
        f"💼 В кармане осталось: {get_user(uid)['balance']} монет.\n\n"
        "Проценты уже капают — даже офлайн!",
        reply_markup=bank_keyboard())


@dp.message(F.text == "🏦 Забрать вклад")
async def bank_withdraw_handler(message: Message):
    user = ensure_user(message)
    uid = user["user_id"]
    res = bank_withdraw(uid)
    if not res or res[0] is None:
        await message.answer("🏦 У тебя нет вклада. Сначала вложи монеты!", reply_markup=bank_keyboard())
        return
    payout, accrued = res
    await message.answer(
        f"🏦 Вклад забран: {payout} монет.\n"
        f"(вклад {payout - accrued} + проценты {accrued})\n"
        f"💼 Теперь в кармане: {get_user(uid)['balance']} монет.\n\n"
        "⚠️ В кармане монеты не защищены от обвала!",
        reply_markup=bank_keyboard())


# ================= ХЕНДЛЕРЫ: ЗЕЛЬЯ =================
def potions_keyboard():
    kb = []
    for i in range(0, len(POTIONS), 2):
        kb.append([KeyboardButton(text=POTIONS[i]["name"])]
                  + ([KeyboardButton(text=POTIONS[i + 1]["name"])] if i + 1 < len(POTIONS) else []))
    kb.append([KeyboardButton(text="🔙 Назад")])
    return ReplyKeyboardMarkup(keyboard=kb, resize_keyboard=True,
                               input_field_placeholder="Выбери зелье ⬇️")


def potions_shop_text(user):
    text = "🧪 З Е Л Ь Я\n\nНажми на зелье ниже, чтобы купить и активировать его сразу.\n\n"
    active = get_active_potions(user)
    now = datetime.now()
    for ptype in ("coins", "xp", "ore", "luck"):
        info = active.get(ptype)
        if info:
            mins = max(1, int((info["until"] - now).total_seconds() // 60) + 1)
            text += f"▶️ {POTION_ICON[ptype]} {POTION_WORD[ptype]} ×{info['mult']} — активно ещё {mins} мин\n"
    text += "\nЦены и эффекты:\n"
    for p in POTIONS:
        text += f"• {p['name']} — {p['minutes']} мин за {p['price']} монет ({POTION_DESC[p['type']]})\n"
    text += ("\nБолее сильное зелье того же типа перекрывает слабое. "
             "Зелья можно и выиграть — в сокровищницах под землёй!")
    return text


@dp.message(Command("зелья"))
@dp.message(F.text == "🧪 Зелья")
async def potions_handler(message: Message):
    user = ensure_user(message)
    await message.answer(potions_shop_text(user), reply_markup=potions_keyboard())


@dp.message(F.text.in_(set(POTION_BY_BUTTON)))
async def buy_potion(message: Message):
    user = ensure_user(message)
    uid = user["user_id"]
    pot = POTION_BY_BUTTON.get(message.text.strip())
    if not pot:
        return
    fresh = get_user(uid)
    if fresh["balance"] < pot["price"]:
        await message.answer(f"❌ Не хватает монет: нужно {pot['price']}, у тебя {fresh['balance']}.\n"
                             "Копай руду или проверь «📦 Кейс» 🙂", reply_markup=potions_keyboard())
        return
    grant_potion(uid, pot["type"], pot["mult"], pot["minutes"])
    update_user(uid, balance=fresh["balance"] - pot["price"])
    await message.answer(
        f"🧪 Куплено и активировано: {pot['name']}!\n"
        f"⏱ Действует {pot['minutes']} минут — {POTION_DESC[pot['type']]}.\n"
        f"💰 Списано {pot['price']} монет. Баланс: {get_user(uid)['balance']}",
        reply_markup=potions_keyboard())


# ================= СПРАВКА (переопределение: + новые команды) =================
@dp.message(Command("help"))
@dp.message(Command("команды"))
async def cmd_help(message: Message):
    text = (
        "📜 Список команд:\n"
        "/копать — Добыть руду\n"
        "/профиль — Баланс и рюкзак (коротко: /б)\n"
        "/продать — Продать руду\n"
        "/бонус — Получить бонус (коротко: /бо)\n"
        "/кейс — Открыть ежедневный кейс\n"
        "/топ — Лучшие игроки\n"
        "/магазин — Магазин кирок\n"
        "/банк — Вложить монеты под процент\n"
        "/зелья — Магазин зелий (×2, ×5, ×10)\n"
        "/рулетка — Играть в рулетку\n"
        "/история — История покупок кирок\n"
        "/скидка — Твоя текущая скидка\n"
        "/возврат — Вернуть последнюю покупку (15 мин)\n"
        "/промокод — Активировать промокод\n"
        "/передать — Перевести монеты игроку\n"
        "/panel — Открыть приложение (ссылка без кода)\n"
        "/команды — Этот список\n"
        "/admin — Админ-панель (только для админов)"
    )
    await message.answer(text, reply_markup=main_keyboard())




# ================= ЗАПУСК =================

# ================= ВЕБ: БАНК / ЗЕЛЬЯ / ПОХОД / СКИП =================
async def api_bank(request):
    data = await request.json()
    user, token = auth_body(request, data)
    if not user:
        return aio_web.json_response({"ok": False, "error": "Сессия истекла"}, status=403)
    uid = user["user_id"]
    action = data.get("action")
    if action == "withdraw":
        payout, accrued = bank_withdraw(uid)
        if payout is None:
            return err("Вклад пуст — сначала вложи монеты")
        return aio_web.json_response({"ok": True, "message": f"🏦 Забрано: {payout} монет (из них проценты: {accrued})", "balance": get_user(uid)["balance"]})
    pct = {"pct10": 10, "pct25": 25, "pct50": 50, "all": 100}.get(action)
    if not pct:
        return err("Не понял действие")
    amount = user["balance"] * pct // 100
    if pct < 100 and amount < BANK_MIN_DEPOSIT:
        return err(f"Минимальный взнос — {BANK_MIN_DEPOSIT} монет")
    if amount <= 0:
        return err("Нечего вкладывать")
    dep = bank_deposit(uid, amount)
    if dep is None:
        return err("Не получилось вложить")
    return aio_web.json_response({"ok": True, "message": f"💰 Вложено {amount} монет. Вклад теперь: {dep}", "balance": get_user(uid)["balance"]})


async def api_potion(request):
    data = await request.json()
    user, token = auth_body(request, data)
    if not user:
        return aio_web.json_response({"ok": False, "error": "Сессия истекла"}, status=403)
    uid = user["user_id"]
    try:
        idx = int(data.get("idx"))
    except (TypeError, ValueError):
        return err("Такого зелья нет")
    if not (0 <= idx < len(POTIONS)):
        return err("Такого зелья нет")
    p = POTIONS[idx]
    u = get_user(uid)
    if u["balance"] < p["price"]:
        return err(f"Не хватает монет — нужно {p['price']}")
    update_user(uid, balance=u["balance"] - p["price"])
    grant_potion(uid, p["type"], p["mult"], p["minutes"])
    u = get_user(uid)
    return aio_web.json_response({"ok": True,
                                  "message": f"🧪 Зелье «{POTION_WORD[p['type']]} ×{p['mult']}» на {p['minutes']} мин активировано!",
                                  "balance": u["balance"]})


async def api_expedition(request):
    data = await request.json()
    user, token = auth_body(request, data)
    if not user:
        return aio_web.json_response({"ok": False, "error": "Сессия истекла"}, status=403)
    uid = user["user_id"]
    action = data.get("action")
    prog = expedition_progress(uid)
    if action == "start":
        if prog:
            return err("Отряд уже в походе")
        tier_key = data.get("tier") or "easy"
        tier = EXP_TIERS.get(tier_key)
        if not tier:
            return err("Такого маршрута нет")
        if user["level"] < tier["level"]:
            return err(f"«{tier['name']}» откроется с {tier['level']} уровня")
        if len(expedition_team(uid)) < 2:
            return err("Нужно минимум 2 персонажа в коллекции")
        need_e = tier.get("energy", 1)
        charges, _ = mine_charges_sync(uid)
        if charges < need_e:
            return err(f"⚡ Не хватает энергии (нужно {need_e}, есть {charges}). Копится сама: +1 каждые 30 мин.")
        update_user(uid, exp_tier=tier_key, exp_start=datetime.now().isoformat(),
                    mine_charges=charges - need_e)
        return aio_web.json_response({"ok": True, "message": f"🧭 Отряд отправился: {tier['name']}! (⚡ −{need_e}, осталось {charges - need_e}/{MINE_MAX_CHARGES})"})
    if action == "collect":
        if not prog:
            return err("Отряд не в походе")
        mins = (datetime.now() - datetime.fromisoformat(user["exp_start"])).total_seconds() / 60
        if mins < EXP_MIN_MINUTES:
            return err(f"Забирать добычу можно через {EXP_MIN_MINUTES} мин после старта")
        res = expedition_finish(uid, full=not prog["failed"])
        if not res:
            return err("Ошибка завершения похода")
        _p, gained, coins, total_xp = res
        msg = "❌ Отряд на пределе — привёз только 25% добычи" if prog["failed"] else "✅ Поход завершён!"
        msg += f"\n💰 Монет: +{coins}\n📦 Руды: {sum(gained.values())} шт.\n📈 Опыт: +{total_xp}"
        msg += _EXP_MATS_NOTE
        return aio_web.json_response({"ok": True, "message": msg})
    return err("Не понял действие")


async def api_skip(request):
    data = await request.json()
    user, token = auth_body(request, data)
    if not user:
        return aio_web.json_response({"ok": False, "error": "Сессия истекла"}, status=403)
    uid = user["user_id"]
    prog = expedition_progress(uid)
    if prog:
        if (user.get("time_skips", 0) or 0) <= 0:
            return err(f"Нет скипов времени! Купи в «🛒 Магазине» за {TIME_SKIP_PRICE} монет.")
        update_user(uid, time_skips=(user.get("time_skips", 0) or 0) - 1)
        res = expedition_finish(uid, full=True)
        if not res:
            return err("Ошибка завершения похода")
        _p, gained, coins, total_xp = res
        ore_sum = sum(gained.values())
        return aio_web.json_response({"ok": True,
                                      "message": f"⏩ Скип: часы промотаны — отряд вернулся с полной добычей!\n📦 Руды: {ore_sum} шт.\n💰 Монет: +{coins}\n📈 Опыт: +{total_xp}" + _EXP_MATS_NOTE})
    if int(user.get("auto_level") or 0) > 0 and user.get("auto_last_at"):
        if harvester_mins_left(user) == 0:
            return err("Сборщик и так готов!")
        skips = user.get("time_skips", 0) or 0
        if skips <= 0:
            return err(f"Нет скипов времени! Купи в «🛒 Магазине» за {TIME_SKIP_PRICE} монет.")
        n = min((10 if str(data.get("n")) == "10" else 1), skips)
        done = 0
        for _ in range(n):
            update_user(uid, auto_last_at=None)
            if harvester_collect(uid) is None:
                break
            done += 1
        update_user(uid, time_skips=skips - done)
        msg = "⏩ Скип: автосборщик заряжен!" if done == 1 else f"⏩ Скипов потрачено: {done} — сборов: {done}. Добыча в рюкзаке!"
        return aio_web.json_response({"ok": True, "message": msg})


def skip_pack_price(n):
    disc = SKIP_PACK_DISCOUNT.get(n, 0)
    return int(TIME_SKIP_PRICE * n * (1 - disc))


async def api_skipbuy(request):
    data = await request.json()
    user, token = auth_body(request, data)
    if not user:
        return aio_web.json_response({"ok": False, "error": "Сессия истекла"}, status=403)
    uid = user["user_id"]
    n = 100 if str(data.get("n")) == "100" else (10 if str(data.get("n")) == "10" else 1)
    price = skip_pack_price(n)
    discount, base, jackpot = get_discount(uid)
    final_price = price * (100 - discount) // 100
    if user["balance"] < final_price:
        return err(f"Нужно {final_price} монет (скидка {discount}%), у тебя {user['balance']}")
    update_user(uid, balance=user["balance"] - final_price, time_skips=(user.get("time_skips", 0) or 0) + n)
    if jackpot:
        consume_jackpot(uid)
    add_purchase(uid, "time_skip", final_price)
    return aio_web.json_response({"ok": True, "message": f"⏩ Куплено скипов: {n} за {final_price} монет!"})
    return err("Нечего ускорять")



# =====================================================================
#  ЭНДГЕЙМ v3: МИРОВОЙ БОСС / КОВКА АРТЕФАКТОВ / ПИТОМЦЫ / БАШНЯ
#  ГЛУБИН / ДОСТИЖЕНИЯ / ЕЖЕДНЕВНЫЙ СТРИК
# =====================================================================
BOSS_STAGES = ["Гниль Копей", "Каменный Пожиратель", "Тень Глубин",
               "Кристальный Титан", "Магмовый Владыка", "Древний Владыка"]
BOSS_ATTACK_CD_SEC = 120      # атака раз в 2 минуты
BOSS_RESPAWN_MIN = 30         # пауза после победы
BOSS_TOP3_SHARE = 0.65        # топ-3 делят 65% приза (50/30/20)

def boss_max_hp(stage):
    return int(80000 * 1.6 ** stage)

# --- Ковка артефактов ---
ARTIFACTS = [
    {"key": "amulet",   "name": "💍 Амулет жадности",       "lvl": 10,  "coins": 50000,    "ores": {"silver": 5},               "b": {"coins": 10}},
    {"key": "shard",    "name": "🧲 Осколок жилы",           "lvl": 15,  "coins": 120000,   "ores": {"gold": 8},                 "b": {"ore": 10}},
    {"key": "scroll",   "name": "📜 Свиток мудрости",        "lvl": 20,  "coins": 200000,   "ores": {"silver": 10},              "b": {"xp": 10}},
    {"key": "clover",   "name": "🍀 Заколдованный клевер",   "lvl": 25,  "coins": 300000,   "ores": {"gold": 5, "ruby": 2},      "b": {"luck": 10}},
    {"key": "heart",    "name": "⚙️ Железное сердце",        "lvl": 30,  "coins": 500000,   "ores": {"ruby": 5},                 "b": {"boss": 15}},
    {"key": "eye",      "name": "👁 Кристальный глаз",       "lvl": 40,  "coins": 800000,   "ores": {"ruby": 8, "diamond": 2},   "b": {"luck": 20, "xp": 10}},
    {"key": "hand",     "name": "🖐 Золотая рука",           "lvl": 50,  "coins": 1500000,  "ores": {"gold": 15, "diamond": 3},  "b": {"coins": 25}},
    {"key": "core",     "name": "🌋 Расплавленное ядро",     "lvl": 60,  "coins": 2500000,  "ores": {"mithril": 3, "diamond": 5},"b": {"ore": 25, "boss": 10}},
    {"key": "horn",     "name": "📯 Рог времени",            "lvl": 70,  "coins": 4000000,  "ores": {"mithril": 5, "ruby": 10},  "b": {"coins": 15, "xp": 15}},
    {"key": "scale",    "name": "🛡 Чешуя дракона",          "lvl": 80,  "coins": 7000000,  "ores": {"mithril": 8, "diamond": 8},"b": {"boss": 30}},
    {"key": "lens",     "name": "🔭 Линза бесконечности",    "lvl": 90,  "coins": 12000000, "ores": {"mithril": 12, "diamond": 12}, "b": {"luck": 30, "coins": 20}},
    {"key": "star",     "name": "🌟 Звезда шахтёра",         "lvl": 100, "coins": 30000000, "ores": {"mithril": 25, "diamond": 20}, "b": {"coins": 15, "ore": 15, "xp": 15, "luck": 15, "boss": 15}},
]
STAT_NAMES = {"coins": "💰 монеты", "ore": "⛏ добыча", "xp": "📈 опыт",
              "luck": "🍀 удача", "boss": "⚔️ урон по боссу"}

# --- Питомцы ---
PETS = [
    {"key": "hamster", "name": "Хомяк-копатель",   "icon": "🐹", "drop": 30,  "stat": "coins", "base": 2.0, "per_lvl": 0.4},
    {"key": "turtle",  "name": "Черепаха-мудрец",  "icon": "🐢", "drop": 25,  "stat": "xp",    "base": 1.5, "per_lvl": 0.3},
    {"key": "falcon",  "name": "Сокол-рудознатец", "icon": "🦅", "drop": 18,  "stat": "ore",   "base": 1.8, "per_lvl": 0.4},
    {"key": "wolf",    "name": "Волк глубин",      "icon": "🐺", "drop": 12,  "stat": "boss",  "base": 2.0, "per_lvl": 0.5},
    {"key": "fox",     "name": "Лисий следопыт",   "icon": "🦊", "drop": 8,   "stat": "luck",  "base": 2.0, "per_lvl": 0.4},
    {"key": "bear",    "name": "Медведь-шахтёр",   "icon": "🐻", "drop": 4,   "stat": "ore",   "base": 3.0, "per_lvl": 0.6},
    {"key": "dragon",  "name": "Дракончик",        "icon": "🐉", "drop": 2.5, "stat": "boss",  "base": 4.0, "per_lvl": 1.0},
    {"key": "serpent", "name": "Небесный змей",    "icon": "🐍", "drop": 0.5, "stat": "luck",  "base": 5.0, "per_lvl": 1.0},
]
PET_BY_KEY = {p["key"]: p for p in PETS}
PET_EGG_PRICE = 50000
PET_MAX_LVL = 20
PET_MAX_STARS = 5
PET_STAR_BONUS = 0.25  # +25% к бонусу питомца за каждую звезду
# руда для кормления по редкости питомца
PET_FEED_ORE = {
    "hamster": ("stone", 5), "turtle": ("stone", 5),
    "falcon": ("stone", 10),
    "wolf": ("copper", 15), "fox": ("copper", 15),
    "bear": ("iron", 20),
    "dragon": ("mithril", 30),
    "serpent": ("ruby", 40),
}

def pet_stars_str(stars):
    stars = int(stars or 0)
    return "⭐" * stars if stars > 0 else ""

def pet_star_mult(stars):
    return 1.0 + PET_STAR_BONUS * int(stars or 0)

def pet_feed_cost(lvl):
    return 15000 + lvl * 7500

def pet_bonus(pet):
    p = PET_BY_KEY.get(pet["pet_key"])
    if not p:
        return 0.0, ""
    b = p["base"] + pet["level"] * p["per_lvl"]
    return b * pet_star_mult(pet.get("stars", 0) or 0), p["stat"]

# --- Башня глубин ---
TOWER_CD_SEC = 600
TOWER_FLOOR_BASE = 150
TOWER_FLOOR_MULT = 1.35
TOWER_RARE_CHANCE = 0.35

def tower_floor_power(floor):
    return int(TOWER_FLOOR_BASE * TOWER_FLOOR_MULT ** max(0, floor - 1))

def player_power(user, pv):
    return int((PICKAXE_BY_KEY[user["pickaxe_key"]]["power"] * 2 + user["level"] * 10) * (1 + pv["boss"] / 100))

# --- Достижения (17) ---
ACHIEVEMENTS = [
    {"key": "rich1",    "name": "💰 Первая тысяча",     "desc": "Накопи 1 000 монет",          "reward": 1000,
     "chk": lambda u, s: u["balance"] >= 1000},
    {"key": "rich10",   "name": "💵 Десять тысяч",      "desc": "Накопи 10 000 монет",         "reward": 5000,
     "chk": lambda u, s: u["balance"] >= 10000},
    {"key": "rich1m",   "name": "🏆 Миллионер",         "desc": "Накопи 1 000 000 монет",      "reward": 100000,
     "chk": lambda u, s: u["balance"] >= 1000000},
    {"key": "lvl10",    "name": "📈 Профи",             "desc": "Достигни 10 уровня",          "reward": 5000,
     "chk": lambda u, s: u["level"] >= 10},
    {"key": "lvl30",    "name": "🎖 Ветеран",           "desc": "Достигни 30 уровня",          "reward": 30000,
     "chk": lambda u, s: u["level"] >= 30},
    {"key": "lvl50",    "name": "🥇 Мастер шахт",       "desc": "Достигни 50 уровня",          "reward": 100000,
     "chk": lambda u, s: u["level"] >= 50},
    {"key": "lvl100",   "name": "👑 Легенда",           "desc": "Достигни 100 уровня",         "reward": 500000,
     "chk": lambda u, s: u["level"] >= 100},
    {"key": "pickmax",  "name": "⛏️ Полный арсенал",    "desc": "Купи ЛЕГЕНДАРНУЮ кирку",      "reward": 1000000,
     "chk": lambda u, s: u["pickaxe_key"] == "legendary"},
    {"key": "char10",   "name": "🧙 Десять друзей",     "desc": "Собери 10 персонажей",        "reward": 20000,
     "chk": lambda u, s: s["chars"] >= 10},
    {"key": "charall",  "name": "🧙‍♀️ Вся банда",       "desc": "Собери 24 персонажа",         "reward": 200000,
     "chk": lambda u, s: s["chars"] >= 24},
    {"key": "mine1k",   "name": "⛏ Тысяча руды",        "desc": "Добудь 1 000 руды",           "reward": 3000,
     "chk": lambda u, s: s["mined"] >= 1000},
    {"key": "mine10k",  "name": "⛏ Десять тысяч руды",  "desc": "Добудь 10 000 руды",          "reward": 50000,
     "chk": lambda u, s: s["mined"] >= 10000},
    {"key": "mine100k", "name": "⛏ Ста тысячник",       "desc": "Добудь 100 000 руды",         "reward": 500000,
     "chk": lambda u, s: s["mined"] >= 100000},
    {"key": "pet1",     "name": "🐾 Друг животных",     "desc": "Получи первого питомца",      "reward": 10000,
     "chk": lambda u, s: s["pets"] >= 1},
    {"key": "art1",     "name": "🔨 Первая ковка",      "desc": "скуй первый артефакт",        "reward": 20000,
     "chk": lambda u, s: s["arts"] >= 1},
    {"key": "artall",   "name": "🔨 Кузнец-легенда",    "desc": "скуй все 12 артефактов",      "reward": 1000000,
     "chk": lambda u, s: s["arts"] >= 12},
    {"key": "boss1m",   "name": "⚔️ Гроза владык",      "desc": "Нанеси 1 000 000 урона боссам", "reward": 300000,
     "chk": lambda u, s: s["boss_dmg"] >= 1000000},
]

def _eg_migrate():
    with db_lock:
        conn = get_conn()
        conn.execute("""CREATE TABLE IF NOT EXISTS boss_state (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                stage INTEGER DEFAULT 0, hp INTEGER, max_hp INTEGER, next_spawn TEXT)""")
        conn.execute("""CREATE TABLE IF NOT EXISTS boss_hits (
                user_id INTEGER PRIMARY KEY, damage INTEGER DEFAULT 0)""")
        conn.execute("""CREATE TABLE IF NOT EXISTS pets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER, pet_key TEXT, level INTEGER DEFAULT 1)""")
        try:
            conn.execute("ALTER TABLE pets ADD COLUMN stars INTEGER DEFAULT 0")
        except sqlite3.OperationalError:
            pass
        for col, typ in [("artifacts", "TEXT"), ("achievements", "TEXT"),
                         ("tower_floor", "INTEGER DEFAULT 1"), ("tower_last", "TEXT"),
                         ("streak_count", "INTEGER DEFAULT 0"), ("streak_last", "TEXT"),
                         ("total_mined", "INTEGER DEFAULT 0"), ("boss_last", "TEXT")]:
            try:
                conn.execute(f"ALTER TABLE users ADD COLUMN {col} {typ}")
            except sqlite3.OperationalError:
                pass
        conn.commit()
        conn.close()

_eg_migrate()

def _json_col(user, col):
    try:
        return json.loads(user.get(col) or "[]")
    except Exception:
        return []

def get_artifacts(user_id):
    return _json_col(get_user(user_id), "artifacts")

def eg_passives(user):
    """Суммарные пассивные бонусы: артефакты + питомцы (в процентах)."""
    pv = {"coins": 0.0, "ore": 0.0, "xp": 0.0, "luck": 0.0, "boss": 0.0}
    for key in _json_col(user, "artifacts"):
        art = next((x for x in ARTIFACTS if x["key"] == key), None)
        if art:
            for k, v in art["b"].items():
                pv[k] = pv.get(k, 0) + v
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT pet_key, level, stars FROM pets WHERE user_id = ?", (user["user_id"],))
    for pet_key, lvl, stars in cur.fetchall():
        p = PET_BY_KEY.get(pet_key)
        if p:
            pv[p["stat"]] = pv.get(p["stat"], 0) + (p["base"] + (lvl or 1) * p["per_lvl"]) * pet_star_mult(stars)
    conn.close()
    return pv

def eg_stats(user):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM pets WHERE user_id = ?", (user["user_id"],))
    pets_n = cur.fetchone()[0]
    cur.execute("SELECT COALESCE(damage, 0) FROM boss_hits WHERE user_id = ?", (user["user_id"],))
    row = cur.fetchone()
    boss_dmg = row[0] if row else 0
    conn.close()
    return {"chars": len(get_user_characters(user["user_id"])),
            "mined": int(user.get("total_mined", 0) or 0),
            "pets": pets_n, "arts": len(_json_col(user, "artifacts")),
            "boss_dmg": boss_dmg,
            "tower": int(user.get("tower_floor", 1) or 1)}

def achievement_check(user_id):
    user = get_user(user_id)
    if not user:
        return []
    done = set(_json_col(user, "achievements"))
    st = eg_stats(user)
    fresh = []
    for ach in ACHIEVEMENTS:
        if ach["key"] in done:
            continue
        if ach["chk"](user, st):
            fresh.append(ach)
            done.add(ach["key"])
    if not fresh:
        return []
    upd = {"achievements": json.dumps(list(done))}
    total = sum(x["reward"] for x in fresh)
    upd["balance"] = user["balance"] + total
    update_user(user_id, **upd)
    return fresh

# --- Босс ---
def boss_get():
    with db_lock:
        conn = get_conn()
        cur = conn.cursor()
        cur.execute("SELECT stage, hp, max_hp, next_spawn FROM boss_state WHERE id = 1")
        row = cur.fetchone()
        now = datetime.now()
        if not row:
            hp = boss_max_hp(0)
            conn.execute("INSERT INTO boss_state (id, stage, hp, max_hp, next_spawn) VALUES (1, 0, ?, ?, NULL)",
                         (hp, hp))
            conn.commit()
            conn.close()
            return {"stage": 0, "hp": hp, "max_hp": hp, "alive": True, "next_in_min": 0}
        stage, hp, max_hp, next_spawn = row
        alive = hp > 0
        if not alive:
            if next_spawn:
                try:
                    until = datetime.fromisoformat(next_spawn)
                except ValueError:
                    until = now
                if now >= until:
                    stage += 1
                    hp = boss_max_hp(stage)
                    conn.execute("UPDATE boss_state SET stage = ?, hp = ?, max_hp = ?, next_spawn = NULL WHERE id = 1",
                                 (stage, hp, hp))
                    conn.execute("DELETE FROM boss_hits")
                    conn.commit()
                    alive = True
                    next_spawn = None
        conn.close()
        next_in = 0
        if not alive and next_spawn:
            try:
                next_in = max(0, int((datetime.fromisoformat(next_spawn) - now).total_seconds() // 60))
            except ValueError:
                pass
        return {"stage": stage, "hp": max(0, hp), "max_hp": max_hp, "alive": alive, "next_in_min": next_in}

def boss_attack(user_id):
    user = get_user(user_id)
    if not user:
        return None
    bs = boss_get()
    if not bs["alive"]:
        return (f"🐉 Босс повержен! Следующий, ещё сильнее, выйдет через {bs['next_in_min']} мин.\n"
                f"Собирай руду и куй артефакты для урона.")
    last = user.get("boss_last")
    if last:
        left = BOSS_ATTACK_CD_SEC - (datetime.now() - datetime.fromisoformat(last)).total_seconds()
        if left > 0:
            return f"⏳ Кирка ещё нагрета от прошлого удара. Жди {int(left // 60)} мин {int(left % 60)} сек."
    pv = eg_passives(user)
    dmg = int((PICKAXE_BY_KEY[user["pickaxe_key"]]["power"] + user["level"] * 3) * 10 * (1 + pv["boss"] / 100))
    new_hp = max(0, bs["hp"] - dmg)
    with db_lock:
        conn = get_conn()
        conn.execute("UPDATE boss_state SET hp = ? WHERE id = 1", (new_hp,))
        conn.execute("""INSERT INTO boss_hits (user_id, damage) VALUES (?, ?)
                        ON CONFLICT(user_id) DO UPDATE SET damage = damage + ?""",
                     (user_id, dmg, dmg))
        if new_hp <= 0:
            conn.execute("UPDATE boss_state SET next_spawn = ? WHERE id = 1",
                         ((datetime.now() + timedelta(minutes=BOSS_RESPAWN_MIN)).isoformat(),))
        conn.commit()
        conn.close()
    update_user(user_id, boss_last=datetime.now().isoformat())
    text = (f"⚔️ Ты бьёшь 🐉 {BOSS_STAGES[min(bs['stage'], len(BOSS_STAGES) - 1)]}:\n"
            f"💥 Урон: {dmg} (осталось HP: {new_hp} / {bs['max_hp']})\n"
            f"📊 Прогресс: {'▰' * max(0, 10 - int(new_hp * 10 / max(1, bs['max_hp'])))}{'▱' * int(new_hp * 10 / max(1, bs['max_hp']))}")
    if new_hp <= 0:
        pool = int(bs["max_hp"] * 0.9)
        text += f"\n\n🎉 БОСС ПОВЕРЖЕН! Призовой фонд: {pool} монет.\nТоп-3 урона получат {int(BOSS_TOP3_SHARE * 100)}% — проверь «📋 Топ урона» через пару секунд!"
        # начислим сразу: топ-3 и остальные
        conn = get_conn()
        cur = conn.cursor()
        cur.execute("SELECT user_id, damage FROM boss_hits ORDER BY damage DESC")
        rows = cur.fetchall()
        conn.close()
        if rows:
            total_all = sum(r[1] for r in rows) or 1
            paid = []
            top3 = rows[:3]
            for share, (uid2, d2) in zip([0.5, 0.3, 0.2], top3):
                paid.append((uid2, int(pool * BOSS_TOP3_SHARE * share)))
            rest = [r for r in rows[3:]]
            if rest:
                rest_sum = sum(r[1] for r in rest)
                for uid2, d2 in rest:
                    paid.append((uid2, int(pool * (1 - BOSS_TOP3_SHARE) * d2 / rest_sum)))
            for uid2, amount in paid:
                u2 = get_user(uid2)
                if u2:
                    update_user(uid2, balance=u2["balance"] + amount)
            text += "\n\n🏆 Выплаты:\n"
            medals = ["🥇", "🥈", "🥉"]
            for i, (uid2, amount) in enumerate(paid):
                u2 = get_user(uid2)
                name = u2["username"] if u2 else str(uid2)
                text += f"{medals[i] if i < 3 else '▫️'} {name} — {amount} монет\n"
    fresh = achievement_check(user_id)
    for ach in fresh:
        text += f"\n🏆 Достижение: {ach['name']} (+{ach['reward']} монет)"
    return text

def boss_top_text():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT user_id, damage FROM boss_hits ORDER BY damage DESC LIMIT 10")
    rows = cur.fetchall()
    conn.close()
    bs = boss_get()
    text = (f"🐉 Босс: {BOSS_STAGES[min(bs['stage'], len(BOSS_STAGES) - 1)]}\n"
            f"❤️ HP: {bs['hp']} / {bs['max_hp']}\n\n⚔️ Топ урона в этом бою:\n")
    if not rows:
        text += "пока никто не бил — будь первым!"
    medals = ["🥇", "🥈", "🥉"] + ["▫️"] * 7
    for i, (uid, dmg) in enumerate(rows):
        u = get_user(uid)
        text += f"{medals[i]} {(u or {}).get('username', uid)} — {dmg}\n"
    return text

# --- Кузница ---
def _ore_cost_str(ores):
    return ", ".join(f"{ORES[k]['name']} ×{v}" for k, v in ores.items())

def forge_text(user_id):
    user = get_user(user_id)
    owned = set(_json_col(user, "artifacts"))
    pv = eg_passives(user)
    text = (f"🔨 К У З Н И Ц А\n\n"
            f"Артефакты дают ПОСТОЯННЫЕ бонусы и складываются с зельями и персонажами.\n"
            f"Сейчас у тебя: {' '.join(f'+{v:g}% {STAT_NAMES[k]}' for k, v in pv.items() if v)}\n"
            f"или ничего, если кузня пуста.\n\n")
    for i, art in enumerate(ARTIFACTS):
        mark = "✅ " if art["key"] in owned else f"{i + 1}. "
        lock = " 🔒" if user["level"] < art["lvl"] else ""
        text += f"{mark}{art['name']} — нужно {art['lvl']} ур.{lock}\n   💰 {art['coins']} + {_ore_cost_str(art['ores'])}\n   Бонус: {' '.join(f'+{v}% {STAT_NAMES[k]}' for k, v in art['b'].items())}\n"
    return text

def forge_craft(user_id, idx):
    user = get_user(user_id)
    if not user:
        return None
    if not (0 <= idx < len(ARTIFACTS)):
        return None
    art = ARTIFACTS[idx]
    owned = _json_col(user, "artifacts")
    if art["key"] in owned:
        return None, "Этот артефакт уже выкован."
    if user["level"] < art["lvl"]:
        return None, f"Нужен {art['lvl']} уровень (у тебя {user['level']})."
    if user["balance"] < art["coins"]:
        return None, f"Не хватает монет: нужно {art['coins']}, у тебя {user['balance']}."
    for k, v in art["ores"].items():
        if int(user.get(f"ore_{k}", 0) or 0) < v:
            return None, f"Не хватает руды: {_ore_cost_str(art['ores'])}"
    upd = {"balance": user["balance"] - art["coins"]}
    for k, v in art["ores"].items():
        upd[f"ore_{k}"] = int(user.get(f"ore_{k}", 0) or 0) - v
    upd["artifacts"] = json.dumps(owned + [art["key"]])
    update_user(user_id, **upd)
    text = (f"🔨 Артефакт выкован: {art['name']}!\n"
            f"Бонус навсегда: {' '.join(f'+{v}% {STAT_NAMES[k]}' for k, v in art['b'].items())}\n"
            f"💰 Потрачено: {art['coins']} монет + {_ore_cost_str(art['ores'])}")
    fresh = achievement_check(user_id)
    for ach in fresh:
        text += f"\n🏆 Достижение: {ach['name']} (+{ach['reward']} монет)"
    return True, text

# --- Питомцы ---
def pets_text(user_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, pet_key, level, stars FROM pets WHERE user_id = ? ORDER BY id", (user_id,))
    rows = cur.fetchall()
    conn.close()
    pv = eg_passives(get_user(user_id))
    text = ("🐾 П И Т О М Ц Ы\n\n"
            "Питомцы дают постоянные бонусы и работают все одновременно. Кормление качает их до ур. 20.\n")
    if not rows:
        text += "\nПитомцев нет — открой яйцо «🥚 Яйцо» за 50 000 монет!"
    for pid, key, lvl, stars in rows:
        p = PET_BY_KEY.get(key)
        if not p:
            continue
        b, stat = (p["base"] + lvl * p["per_lvl"]) * pet_star_mult(stars), p["stat"]
        okey, obase = PET_FEED_ORE.get(key, ("stone", 5))
        st = pet_stars_str(stars)
        text += (f"\n{p['icon']} {p['name']} {st} — ур. {lvl} | +{b:g}% {STAT_NAMES[stat]}"
                 f"\n   🍖 Корм: {pet_feed_cost(lvl)} монет + {ORES[okey]['name']} ×{obase + lvl // 2}")
    if pv:
        text += "\n\nСуммарно от питомцев и артефактов: " + " ".join(f"+{v:g}% {STAT_NAMES[k]}" for k, v in pv.items() if v)
    return text

def pet_egg(user_id):
    user = get_user(user_id)
    if not user:
        return None
    if user["balance"] < PET_EGG_PRICE:
        return None, f"Яйцо стоит {PET_EGG_PRICE} монет, у тебя {user['balance']}."
    total_w = sum(p["drop"] for p in PETS)
    r, acc, chosen = random.uniform(0, total_w), 0.0, PETS[0]
    for p in PETS:
        acc += p["drop"]
        if r < acc:
            chosen = p
            break
    with db_lock:
        conn = get_conn()
        cur = conn.cursor()
        cur.execute("SELECT id, stars FROM pets WHERE user_id = ? AND pet_key = ?", (user_id, chosen["key"]))
        row = cur.fetchone()
        if row:
            st = (row[1] or 0)
            if st < PET_MAX_STARS:
                conn.execute("UPDATE pets SET stars = stars + 1 WHERE id = ?", (row[0],))
                dup_msg = (f"\n🔁 {chosen['name']} уже был у тебя — звезда повышена! "
                           f"Теперь {pet_stars_str(st + 1)} ({st + 1}/{PET_MAX_STARS})\n"
                           f"Бонус питомца вырос: каждая звезда = +{int(PET_STAR_BONUS * 100)}% к его бонусу\n💎 +1 кристалл")
            else:
                dup_msg = f"\n🔁 {chosen['name']} уже с максимальными звёздами — дубликат конвертирован\n💎 +1 кристалл"
            crystals_add(user_id, 1)
        else:
            conn.execute("INSERT INTO pets (user_id, pet_key, level, stars) VALUES (?, ?, 1, 0)",
                         (user_id, chosen["key"]))
            dup_msg = ""
        conn.commit()
        conn.close()
    update_user(user_id, balance=user["balance"] - PET_EGG_PRICE)
    text = (f"🥚 Яйцо треснуло...\n{chosen['icon']} Из него вылез {chosen['name']}!\n"
            f"Бонус: +{chosen['base']:g}% {STAT_NAMES[chosen['stat']]} (растёт с уровнем)\n"
            f"💰 Потрачено: {PET_EGG_PRICE} монет")
    if dup_msg:
        text += dup_msg
    fresh = achievement_check(user_id)
    for ach in fresh:
        text += f"\n🏆 Достижение: {ach['name']} (+{ach['reward']} монет)"
    return True, text

def pet_feed(user_id, pet_id):
    user = get_user(user_id)
    if not user:
        return None
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, pet_key, level, stars FROM pets WHERE id = ? AND user_id = ?", (pet_id, user_id))
    row = cur.fetchone()
    conn.close()
    if not row:
        return None, "Такого питомца у тебя нет."
    pid, key, lvl, stars = row
    p = PET_BY_KEY.get(key)
    if not p:
        return None, "Ошибка данных питомца."
    if lvl >= PET_MAX_LVL:
        return None, f"{p['icon']} {p['name']} уже максимального уровня ({PET_MAX_LVL})!"
    ore_key, ore_base = PET_FEED_ORE.get(key, ("stone", 5))
    cost_coins = pet_feed_cost(lvl)
    cost_ore = ore_base + lvl // 2
    have_ore = int(user.get(f"ore_{ore_key}", 0) or 0)
    if user["balance"] < cost_coins:
        return None, f"Не хватает монет на корм: нужно {cost_coins}."
    if have_ore < cost_ore:
        return None, (f"Не хватает руды на корм: {ORES[ore_key]['name']} ×{cost_ore} "
                      f"(у тебя {have_ore}). Добычай в шахте!")
    update_user(user_id, balance=user["balance"] - cost_coins, **{f"ore_{ore_key}": have_ore - cost_ore})
    with db_lock:
        conn = get_conn()
        conn.execute("UPDATE pets SET level = level + 1 WHERE id = ?", (pid,))
        conn.commit()
        conn.close()
    new_b = (p["base"] + (lvl + 1) * p["per_lvl"]) * pet_star_mult(stars)
    star_up = ""
    if new_b:
        star_up = f"\nЗвёзды: {pet_stars_str(stars)} (+{int(PET_STAR_BONUS * (stars or 0) * 100)}% к бонусу)"
    return True, (f"🍖 {p['icon']} {p['name']} накормлен! Уровень {lvl} → {lvl + 1}\n"
                  f"Бонус теперь: +{new_b:g}% {STAT_NAMES[p['stat']]}{star_up}")

# --- Башня глубин ---
def tower_text(user_id):
    user = get_user(user_id)
    if not user:
        return None
    pv = eg_passives(user)
    pw = player_power(user, pv)
    floor = int(user.get("tower_floor", 1) or 1)
    fp = tower_floor_power(floor)
    chance = min(0.95, max(0.05, pw / (pw + fp)))
    left = 0
    if user.get("tower_last"):
        left = max(0, int(TOWER_CD_SEC - (datetime.now() - datetime.fromisoformat(user["tower_last"])).total_seconds()))
    text = (f"🗼 Б А Ш Н Я   Г Л У Б И Н\n\n"
            f"Ты стоишь на этаже {floor}. Чем глубже — тем богаче награда и страшнее стражи.\n"
            f"⚔️ Твоя сила: {pw} | Страж этажа: {fp}\n"
            f"🎯 Шанс победы: {int(chance * 100)}%\n"
            f"🏅 Награда за этаж: ~{int(3000 * floor * (1 + pv['coins'] / 100))} монет + опыт\n"
            f"💣 Проиграешь — упадёшь на 2 этажа вниз!\n"
            f"⚡ Цена попытки: 1 энергия, перерыв 10 мин.")
    if left > 0:
        text += f"\n⏳ Следующая попытка через {left // 60} мин {left % 60} сек."
    return text

def tower_climb(user_id):
    user = get_user(user_id)
    if not user:
        return None
    if user.get("tower_last"):
        left = TOWER_CD_SEC - (datetime.now() - datetime.fromisoformat(user["tower_last"])).total_seconds()
        if left > 0:
            return None, f"⏳ Стражи ещё не сменились. Жди {int(left // 60)} мин {int(left % 60)} сек."
    charges, _ = mine_charges_sync(user_id)
    if charges <= 0:
        return None, f"⚡ Нет энергии! Копится сама: +1 каждые 30 мин (макс {MINE_MAX_CHARGES})."
    user = get_user(user_id)
    pv = eg_passives(user)
    floor = int(user.get("tower_floor", 1) or 1)
    pw = player_power(user, pv)
    fp = tower_floor_power(floor)
    win_chance = min(0.95, max(0.05, pw / (pw + fp)))
    update_user(user_id, mine_charges=charges - 1, tower_last=datetime.now().isoformat())
    if random.random() < win_chance:
        coins = int(3000 * floor * (1 + pv["coins"] / 100))
        xp = 500 * floor
        upd = {"balance": user["balance"] + coins, "tower_floor": floor + 1}
        ore_txt = ""
        if random.random() < TOWER_RARE_CHANCE:
            rare = random.choice(["gold", "diamond", "mithril"])
            amt = max(1, floor // 3)
            upd[f"ore_{rare}"] = int(user.get(f"ore_{rare}", 0) or 0) + amt
            ore_txt = f"\n💎 Редкая находка: {ORES[rare]['name']} × {amt}"
        update_user(user_id, **upd)
        add_xp_and_level_up(user_id, user, xp)
        text = (f"🗼 Этаж {floor}: страж повержен!\n"
                f"💰 +{coins} монет\n📈 +{xp} опыта{ore_txt}\n"
                f"🔓 Открыт этаж {floor + 1}!")
    else:
        back = 2 if floor > 2 else 0
        upd = {"tower_floor": max(1, floor - back)}
        update_user(user_id, **upd)
        text = (f"🗼 Этаж {floor}: страж оказался сильнее...\n"
                f"🪤 Ты падаешь на {max(1, floor - back)} этаж. Ничего не потерял, но награды нет.")
    fresh = achievement_check(user_id)
    for ach in fresh:
        text += f"\n🏆 Достижение: {ach['name']} (+{ach['reward']} монет)"
    return True, text

# --- Стрик ---
def streak_text(user):
    cnt = int(user.get("streak_count", 0) or 0)
    today = datetime.now().strftime("%Y-%m-%d")
    claimed = user.get("streak_last") == today
    reward = min(8000, 500 + cnt * 250)
    text = (f"🔥 Е Ж Е Д Н Е В Н Ы Й   С Т Р И К\n\n"
            f"Твоя серия: {cnt} дн.\n"
            f"Награда за следующий вход: {reward} монет (растёт до 30 дней).\n"
            f"⚠️ Пропустишь день — серия сгорит и начнётся заново!")
    if claimed:
        text += "\n\n✅ Сегодня уже отметился — приходи завтра!"
    return text

def streak_claim(user_id):
    user = get_user(user_id)
    if not user:
        return None
    today = datetime.now().strftime("%Y-%m-%d")
    if user.get("streak_last") == today:
        return None, "Сегодня награда уже получена. Приходи завтра!"
    yesterday = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
    if user.get("streak_last") == yesterday:
        new_cnt = int(user.get("streak_count", 0) or 0) + 1
    else:
        new_cnt = 1
    reward = int(min(8000, 500 + new_cnt * 250) * eco_mult(get_user(user_id)))
    update_user(user_id, streak_count=new_cnt, streak_last=today, balance=user["balance"] + reward)
    crystals_add(user_id, 1)
    return True, (f"🔥 Стрик: {new_cnt} дн. подряд!\n💰 Награда: +{reward} монет\n💎 +1 кристалл за стрик!")

# --- Клавиатуры и хендлеры эндгейма ---
def forge_keyboard():
    rows = [[KeyboardButton(text=f"🔨 Ковать {art['name']}")] for art in ARTIFACTS]
    rows.append([KeyboardButton(text="🔙 Назад")])
    return ReplyKeyboardMarkup(keyboard=rows, resize_keyboard=True)

def pets_keyboard(user_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, pet_key, level, stars FROM pets WHERE user_id = ?", (user_id,))
    rows_db = cur.fetchall()
    conn.close()
    rows = [[KeyboardButton(text="🥚 Открыть яйцо (50 000)")]]
    for pid, key, lvl, stars in rows_db:
        p = PET_BY_KEY.get(key)
        if p:
            rows.append([KeyboardButton(text=f"🍖 Кормить {p['icon']} {p['name']} {pet_stars_str(stars)}")])
    rows.append([KeyboardButton(text="🔙 Назад")])
    return ReplyKeyboardMarkup(keyboard=rows, resize_keyboard=True)

def boss_keyboard():
    return ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text="⚔️ Атаковать босса"), KeyboardButton(text="📋 Топ урона")],
        [KeyboardButton(text="🔙 Назад")],
    ], resize_keyboard=True)

def tower_keyboard():
    return ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text="🗼 Спуститься глубже")],
        [KeyboardButton(text="🔙 Назад")],
    ], resize_keyboard=True)

PET_FEED_BTNS = {}

@dp.message(Command("босс"))
@dp.message(F.text == "🐉 Босс")
async def boss_handler(message: Message):
    user = ensure_user(message)
    uid = user["user_id"]
    bs = boss_get()
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT COALESCE(damage, 0) FROM boss_hits WHERE user_id = ?", (uid,))
    row = cur.fetchone()
    my_dmg = row[0] if row else 0
    conn.close()
    text = (f"🐉 М И Р О В О Й   Б О С С\n\n"
            f"Текущий владыка: {BOSS_STAGES[min(bs['stage'], len(BOSS_STAGES) - 1)]} (этап {bs['stage'] + 1})\n"
            f"❤️ HP: {bs['hp']} / {bs['max_hp']}\n"
            f"💥 Твой урон в этом бою: {my_dmg}\n\n"
            f"Босс общий для ВСЕХ игроков. Урон зависит от кирки, уровня и артефактов.\n"
            f"Победа — призовой фонд 90% от HP босса: топ-3 получают 65% (50/30/20), остальные делят остаток.\n"
            f"⏳ Атаковать можно раз в {BOSS_ATTACK_CD_SEC // 60} мин.")
    if not bs["alive"]:
        text = f"🐉 Босс повержен! Следующий (этап {bs['stage'] + 2}) выйдет через {bs['next_in_min']} мин.\nУспей вложиться в топ урона!"
    await message.answer(text, reply_markup=boss_keyboard())

@dp.message(F.text == "⚔️ Атаковать босса")
async def boss_attack_btn(message: Message):
    res = boss_attack(message.from_user.id)
    if res is None:
        await message.answer("Сначала запусти бота через /start", reply_markup=main_keyboard())
        return
    await message.answer(res, reply_markup=boss_keyboard())

@dp.message(F.text == "📋 Топ урона")
async def boss_top_btn(message: Message):
    ensure_user(message)
    await message.answer(boss_top_text(), reply_markup=boss_keyboard())

@dp.message(Command("ковка"))
@dp.message(F.text == "🔨 Кузница")
async def forge_handler(message: Message):
    ensure_user(message)
    await message.answer(forge_text(message.from_user.id), reply_markup=forge_keyboard())

@dp.message(F.text.startswith("🔨 Ковать "))
async def forge_craft_btn(message: Message):
    user = ensure_user(message)
    wanted = message.text.replace("🔨 Ковать ", "")
    art = next((x for x in ARTIFACTS if x["name"] == wanted), None)
    if not art:
        await message.answer("Такого артефакта нет.")
        return
    res = forge_craft(user["user_id"], ARTIFACTS.index(art))
    if res is None:
        await message.answer("Не получилось — попробуй ещё раз.", reply_markup=forge_keyboard())
        return
    ok, text = res
    await message.answer(text, reply_markup=forge_keyboard() if ok else forge_keyboard())

@dp.message(Command("питомцы"))
@dp.message(F.text == "🐾 Питомцы")
async def pets_handler(message: Message):
    user = ensure_user(message)
    global PET_FEED_BTNS
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, pet_key, stars FROM pets WHERE user_id = ?", (user["user_id"],))
    PET_FEED_BTNS[user["user_id"]] = {}
    for pid, key, stars in cur.fetchall():
        p = PET_BY_KEY.get(key)
        if p:
            PET_FEED_BTNS[user["user_id"]][f"🍖 Кормить {p['icon']} {p['name']} {pet_stars_str(stars)}"] = pid
    conn.close()
    await message.answer(pets_text(user["user_id"]), reply_markup=pets_keyboard(user["user_id"]))

@dp.message(F.text == "🥚 Открыть яйцо (50 000)")
async def pet_egg_btn(message: Message):
    res = pet_egg(message.from_user.id)
    if res is None:
        await message.answer("Сначала запусти бота через /start", reply_markup=main_keyboard())
        return
    ok, text = res
    await message.answer(text, reply_markup=pets_keyboard(message.from_user.id))

@dp.message(F.text.startswith("🍖 Кормить "))
async def pet_feed_btn(message: Message):
    user = ensure_user(message)
    pet_id = (PET_FEED_BTNS.get(user["user_id"]) or {}).get(message.text)
    if pet_id is None:
        conn = get_conn()
        cur = conn.cursor()
        cur.execute("SELECT id FROM pets WHERE user_id = ?", (user["user_id"],))
        pet_id = cur.fetchone()
        conn.close()
        if not pet_id:
            await message.answer("Сначала открой меню «🐾 Питомцы».", reply_markup=main_keyboard())
            return
        pet_id = pet_id[0]
    res = pet_feed(user["user_id"], pet_id)
    if res is None:
        await message.answer("Не получилось — попробуй ещё раз.", reply_markup=pets_keyboard(user["user_id"]))
        return
    ok, text = res
    await message.answer(text, reply_markup=pets_keyboard(user["user_id"]))

@dp.message(Command("башня"))
@dp.message(F.text == "🗼 Башня")
async def tower_handler(message: Message):
    user = ensure_user(message)
    text = tower_text(user["user_id"])
    await message.answer(text, reply_markup=tower_keyboard())

@dp.message(F.text == "🗼 Спуститься глубже")
async def tower_climb_btn(message: Message):
    res = tower_climb(message.from_user.id)
    if res is None:
        await message.answer("Сначала запусти бота через /start", reply_markup=main_keyboard())
        return
    ok, text = res
    await message.answer(text, reply_markup=tower_keyboard())

@dp.message(Command("стрик"))
@dp.message(F.text == "🔥 Стрик")
async def streak_handler(message: Message):
    user = ensure_user(message)
    text = streak_text(user)
    if user.get("streak_last") != datetime.now().strftime("%Y-%m-%d"):
        text += "\n\nЖми «🔥 Отметиться»!"
    await message.answer(text, reply_markup=ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text="🔥 Отметиться")], [KeyboardButton(text="🔙 Назад")],
    ], resize_keyboard=True))

@dp.message(F.text == "🔥 Отметиться")
async def streak_claim_btn(message: Message):
    res = streak_claim(message.from_user.id)
    if res is None:
        await message.answer("Сначала запусти бота через /start", reply_markup=main_keyboard())
        return
    ok, text = res
    await message.answer(text, reply_markup=main_keyboard())

@dp.message(Command("достижения"))
async def achievements_cmd(message: Message):
    user = ensure_user(message)
    done = set(_json_col(user, "achievements"))
    st = eg_stats(user)
    text = "🏆 Д О С Т И Ж Е Н И Я\n\n"
    n_done = 0
    for ach in ACHIEVEMENTS:
        if ach["key"] in done:
            text += f"✅ {ach['name']} — {ach['desc']}\n"
            n_done += 1
        else:
            text += f"▫️ {ach['name']} — {ach['desc']}\n"
    text += f"\nОткрыто: {n_done} / {len(ACHIEVEMENTS)}"
    await message.answer(text, reply_markup=main_keyboard())

# --- Новая главная клавиатура (с эндгеймом) ---
def main_keyboard():
    kb = []
    if PANEL_URL:
        kb.append([KeyboardButton(text="📱 Открыть игру", web_app=WebAppInfo(url=PANEL_URL))])
    kb += [
        [KeyboardButton(text="⛏️ Накопать"), KeyboardButton(text="💰 Продать руду")],
        [KeyboardButton(text="🎁 Бонус"), KeyboardButton(text="📦 Кейс")],
        [KeyboardButton(text="🛒 Магазин"), KeyboardButton(text="🎲 Рулетка")],
        [KeyboardButton(text="🏦 Банк"), KeyboardButton(text="🧪 Зелья")],
        [KeyboardButton(text="🗺 Шахты"), KeyboardButton(text="🧙 Персонажи")],
        [KeyboardButton(text="🤖 Автосборщик"), KeyboardButton(text="🎯 Задания")],
        [KeyboardButton(text="🧭 Экспедиция"), KeyboardButton(text="⏩ Скип времени")],
        [KeyboardButton(text="🐉 Босс"), KeyboardButton(text="🔨 Кузница")],
        [KeyboardButton(text="🐾 Питомцы"), KeyboardButton(text="🗼 Башня")],
        [KeyboardButton(text="🔥 Стрик"), KeyboardButton(text="🏆 Топ")],
        [KeyboardButton(text="🏆 Достижения"), KeyboardButton(text="💎 Кристаллы")],
        [KeyboardButton(text="⏩ Скипы"), KeyboardButton(text="🎁 Кейсы")],
        [KeyboardButton(text="⚔️ Арена"), KeyboardButton(text="🏅 Титулы")],
        [KeyboardButton(text="💼 Профиль"), KeyboardButton(text="🖼 Картинки")],
        [KeyboardButton(text="📱 Приложение"), KeyboardButton(text="⚙️ Админ")],
    ]
    return ReplyKeyboardMarkup(keyboard=kb, resize_keyboard=True,
                               input_field_placeholder="Выбери действие ⬇️")

# --- Профиль: добавляем блок эндгейма ---
_orig_profile_text_v3 = profile_text

def profile_text(user_id):
    base = _orig_profile_text_v3(user_id)
    user = get_user(user_id)
    if not user:
        return base
    pv = eg_passives(user)
    st = eg_stats(user)
    done = _json_col(user, "achievements")
    pv_str = " ".join(f"+{v:g}% {STAT_NAMES[k]}" for k, v in pv.items() if v) or "нет"
    return (base + "\n\n" +
            "🐉 Э Н Д Г Е Й М\n"
            f"🗼 Башня: этаж {st['tower']}\n"
            f"🔥 Стрик: {int(user.get('streak_count', 0) or 0)} дн.\n"
            f"🏆 Достижения: {len(done)}/{len(ACHIEVEMENTS)}\n"
            f"🔨 Артефакты: {st['arts']}/12 • 🐾 Питомцы: {st['pets']}\n"
            f"💪 Пассивы: {pv_str}")

# --- Копка: пассивы артефактов и питомцев ---
def perform_mine(user_id):
    user = get_user(user_id)
    if not user:
        create_user(user_id, str(user_id))
        user = get_user(user_id)
    # --- Гейт обвала: после обвала 15 минут копать нельзя ---
    bu = user.get("mine_block_until")
    if bu:
        left = (datetime.fromisoformat(bu) - datetime.now()).total_seconds()
        if left > 0:
            return (f"🧱 В поисках новой шахты… Копать можно через "
                    f"{int(left) // 60} мин {int(left) % 60} сек.")
        update_user(user_id, mine_block_until=None)
    pick = PICKAXE_BY_KEY[user["pickaxe_key"]]
    loc = current_location(user)
    bonus_pct = char_bonus_percent_with_stars(user_id)
    pv = eg_passives(user)
    ore_mult = potion_active(user, "ore")
    luck_mult = potion_active(user, "luck")
    xp_mult = potion_active(user, "xp")
    mult = loc["mult"] * (1 + bonus_pct / 100) * ore_mult * (1 + pv["ore"] / 100)

    collapse_pct = min(COLLAPSE_MAX_PCT, get_setting("collapse_percent", int(COLLAPSE_CHANCE_PCT * 10)) / 10.0 * loc["mult"])
    if random.random() * 100 < collapse_pct:
        lost_ores = {k: int(user.get(f"ore_{k}", 0) or 0)
                     for k in ORE_KEYS if int(user.get(f"ore_{k}", 0) or 0) > 0}
        lost_coins = int(user["balance"])
        upd = {f"ore_{k}": 0 for k in lost_ores}
        upd["balance"] = 0
        upd["mine_block_until"] = (datetime.now() + timedelta(minutes=15)).isoformat()
        if upd:
            update_user(user_id, **upd)
        text = "💥 ОБВАЛ ШАХТЫ!\n\nПотолок не выдержал — тебя завалило обломками!\n"
        text += "⛏ 15 минут будешь в поисках новой шахты — копать нельзя.\n"
        if lost_ores:
            text += "\nПотерян весь рюкзак:\n" + "\n".join(f"{ORES[k]['name']} × {v}" for k, v in lost_ores.items()) + "\n"
        else:
            text += "Рюкзак был пуст — руда не пострадала.\n"
        if lost_coins > 0:
            text += f"\n💸 Из кармана высыпало {lost_coins} монет!"
        dep = int(user.get("bank_deposit", 0) or 0)
        if dep > 0:
            text += f"\n🏦 Вклад в банке ({dep} монет) цел — банк защищает деньги!"
        else:
            text += "\n💡 Совет: держи часть монет в банке — «🏦 Банк»."
        bump_quest(user_id, "mine")
        return text

    gained = {"stone": int(round((2 + pick["power"] // 5 + user["level"] - 1) * mult))}
    base_chances = {"iron": 0.24, "copper": 0.16, "silver": 0.10,
                    "gold": 0.06, "ruby": 0.045, "diamond": 0.028, "mithril": 0.018}
    luck = (pick["power"] / 100 + (user["level"] - 1) / 50) * luck_mult * (1 + pv["luck"] / 100)
    for key, base in base_chances.items():
        cnt = 1 if random.random() < min(0.95, base * (1 + luck)) else 0
        if key in ("iron", "copper") and cnt:
            cnt = random.randint(1, 2)
        gained[key] = int(round(cnt * mult)) if cnt else 0

    total_xp = int(sum(gained[k] * ORES[k]["xp"] for k in gained) * xp_mult * (1 + pv["xp"] / 100))
    upd = {f"ore_{k}": user.get(f"ore_{k}", 0) + v for k, v in gained.items()}
    upd["total_mined"] = int(user.get("total_mined", 0) or 0) + sum(gained.values())

    treasure = try_treasure(user, loc["mult"])
    if treasure:
        upd["balance"] = user["balance"] + int(treasure["coins"] * (1 + pv["coins"] / 100))
        for k, v in treasure["ore"].items():
            upd[f"ore_{k}"] = user.get(f"ore_{k}", 0) + v
            gained[k] = gained.get(k, 0) + v
        if treasure["gift"]:
            grant_potion(user_id, treasure["gift"]["type"], treasure["gift"]["mult"],
                         treasure["gift"]["minutes"])
    update_user(user_id, **upd)

    new_level, levelups = add_xp_and_level_up(user_id, user, total_xp)
    text = f"⛏️ Локация: {loc['name']}"
    if mult != 1.0:
        text += f" (добыча ×{mult:g})"
    text += "\n\nТы накопал (ушло в рюкзак):\n"
    for k in ORE_KEYS:
        if gained.get(k):
            text += f"{ORES[k]['name']} × {gained[k]}\n"
    text += f"\n📈 Получено опыта: {total_xp}"
    if xp_mult != 1 or pv["xp"]:
        tags = []
        if xp_mult != 1:
            tags.append(f"зелье ×{xp_mult}")
        if pv["xp"]:
            tags.append(f"артефакты +{pv['xp']:g}%")
        text += " (" + ", ".join(tags) + ")"
    text += "\n💡 Продай руду через «💰 Продать руду»"
    if treasure:
        text += "\n" + "\n".join(treasure_text_lines(treasure))
    status_line = potions_status_line(get_user(user_id))
    if status_line:
        text += "\n" + status_line
    if levelups > 0:
        text += f"\n🎉 Новый уровень: {new_level}! Теперь руды будет больше."
    text += try_char_drop(user_id)
    fresh = achievement_check(user_id)
    for ach in fresh:
        text += f"\n🏆 Достижение: {ach['name']} (+{ach['reward']} монет)"
    if random.random() < 0.003:
        try:
            crystals_add(user_id, 1)
            text += "\n💎 В жиле блеснул кристалл! +1 кристалл!"
        except Exception:
            pass
    bump_quest(user_id, "mine")
    return text

# --- Продажа: пассив монет ---
def perform_sell(user_id):
    user = get_user(user_id)
    if not user:
        return "Сначала запусти бота через /start"
    prices = get_prices()
    pv = eg_passives(user)
    coin_mult = potion_active(user, "coins")
    lines, total = [], 0
    zero = {}
    for key in ORE_KEYS:
        count = int(user.get(f"ore_{key}", 0) or 0)
        zero[f"ore_{key}"] = 0
        if count > 0:
            money = int(count * prices.get(key, ORES[key]["price"]) * coin_mult * (1 + pv["coins"] / 100))
            suffix = f" (зелье ×{coin_mult})" if coin_mult != 1 else ""
            if pv["coins"]:
                suffix += f" 🔨+{pv['coins']:g}%"
            lines.append(f"{ORES[key]['name']} × {count} = {money} монет{suffix}")
            total += money
    if total == 0:
        return "Рюкзак пуст! Сначала накопай руду через «⛏️ Накопать»."
    zero["balance"] = user["balance"] + total
    update_user(user_id, **zero)
    bump_quest(user_id, "sell")
    fresh = achievement_check(user_id)
    extra = "".join(f"\n🏆 Достижение: {ach['name']} (+{ach['reward']} монет)" for ach in fresh)
    return "Продано:\n" + "\n".join(lines) + f"\n\n💰 Итого получено: {total} монет!" + extra

# ================= ВЕБ: эндпоинт эндгейма =================
async def api_d3(request):
    data = await request.json()
    user, token = auth_body(request, data)
    if not user:
        return aio_web.json_response({"ok": False, "error": "Сессия истекла"}, status=403)
    uid = user["user_id"]
    action = data.get("action")
    res = None
    if action == "boss_attack":
        res = boss_attack(uid)
    elif action == "tower":
        res = tower_climb(uid)
    elif action == "streak":
        res = streak_claim(uid)
    elif action == "pet_egg":
        res = pet_egg(uid)
    elif action == "forge":
        res = forge_craft(uid, int(data.get("idx", -1)))
    elif action == "pet_feed":
        res = pet_feed(uid, int(data.get("pet_id", 0)))
    else:
        return err("Не понял действие")
    if res is None:
        return err("Не получилось")
    ok, text = res if isinstance(res, tuple) else (True, res)
    if not ok:
        return aio_web.json_response({"ok": False, "error": text})
    u = get_user(uid)
    return aio_web.json_response({"ok": True, "message": text, "balance": u["balance"]})


async def main():
    threading.Thread(target=run_web, daemon=True).start()
    asyncio.create_task(broadcast_worker()) # рассылка из админки
    # Фикс автосборщика после слияния веток: чиним битые auto_last_at у всех игроков
    try:
        conn = get_conn(); cur = conn.cursor()
        cur.execute("SELECT user_id FROM users")
        for (uid_,) in cur.fetchall():
            fix_merge_autocollector(uid_)
        conn.close()
    except Exception as _e:
        print("[fix_merge_autocollector]", _e)
    try:
        me = await bot.get_me()
        if me and me.username:
            os.environ["BOT_USERNAME"] = me.username
    except Exception:
        pass
    print("[BOT] бот запущен, опрос активен", flush=True)
    await dp.start_polling(bot)



 # =====================================================================
#  ⛏️ АНИМЕ-ШАХТЫ — ПАТЧ v4 (ТОЛЬКО ДЛЯ БОТА, БЕЗ ВЕБ-ПАНЕЛИ)
#  Вставить в самый конец файла main.py, ПЕРЕД строкой if __name__ == "__main__":
# =====================================================================

import asyncio
from datetime import datetime, timedelta
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, Message, CallbackQuery

# ---------------------------------------------------------------------
# 0. НАСТРОЙКИ
# ---------------------------------------------------------------------
def _patch_use_time_skip(uid):
    """Пытается использовать один скип: сначала экспедицию, потом автосборщик.
    Сама уменьшает time_skips на 1 при успехе.
    """
    user = get_user(uid)
    if not user:
        return False
    have = int(user.get("time_skips", 0) or 0)
    if have <= 0:
        return False
    # 1. Если идёт экспедиция — завершаем её с полной наградой
    if user.get("exp_tier") and user.get("exp_start"):
        update_user(uid, time_skips=have - 1)
        res = expedition_finish(uid, full=True)
        return res is not None
    # 2. Если сборщик на кулдауне — сбрасываем кулдаун
    if (user.get("auto_level") or 0) > 0:
        left = 0
        last = user.get("auto_last_at")
        if last:
            try:
                end = datetime.fromisoformat(last) + timedelta(hours=HARVESTER_COOLDOWN_HOURS)
                left = max(0, int((end - datetime.now()).total_seconds() // 60))
            except Exception:
                left = 0
        if left > 0:
            update_user(uid, time_skips=have - 1, auto_last_at=None)
            return True
    return False

USE_TIME_SKIP_FN = _patch_use_time_skip

# ---------------------------------------------------------------------
# 1. ОБЩИЕ ПОМОЩНИКИ
# ---------------------------------------------------------------------
def fmt_num(n):
    n = int(n)
    if n < 1_000_000:
        return f"{n:,}".replace(",", " ")
    suf = ["тыс", "млн", "млрд", "трлн", "квдрлн", "квнтлн", "скс", "спт",
           "окт", "ннл", "дцл", "ундцл", "дуодцл", "тредцл", "квтрдцл",
           "квндцл", "сексдцл", "сптдцл", "октдцл", "нндцл", "вигл"]
    e = (len(str(n)) - 1) // 3
    if e < len(suf):
        return f"{n / (1000 ** e):,.1f}".replace(",", " ").replace(".", ",") + " " + suf[e - 1]
    m, p = f"{n:e}".split("e")
    return f"{float(m):.2f}·10^{int(p)}"

async def _edit(cq, text, kb):
    if cq.message:
        try:
            await cq.message.edit_text(text, reply_markup=kb)
        except Exception:
            try:
                await cq.message.answer(text, reply_markup=kb)
            except Exception:
                pass

# ---------------------------------------------------------------------
# 2. АВТОСБОРЩИК
# ---------------------------------------------------------------------
def harvester_mins_left(user):
    last = user.get("auto_last_at")
    if not last or not isinstance(last, str) or len(last) < 10:
        return 0
    try:
        end = datetime.fromisoformat(last) + timedelta(hours=HARVESTER_COOLDOWN_HOURS)
    except (ValueError, TypeError):
        return 0
    return max(0, int((end - datetime.now()).total_seconds() // 60))

def fix_merge_autocollector(uid):
    """Битое auto_last_at после слияния = сбор готов сейчас, а не через 3 часа."""
    user = get_user(uid)
    if not user:
        return
    last = user.get("auto_last_at")
    if last is None:
        return
    ok = False
    if isinstance(last, str) and len(last) >= 10:
        try:
            datetime.fromisoformat(last)
            ok = True
        except (ValueError, TypeError):
            ok = False
    if not ok:
        update_user(uid, auto_last_at=None)
# ---------------------------------------------------------------------
# 3. СКИПЫ ПАЧКАМИ
# ---------------------------------------------------------------------
SKIP_PACK_DISCOUNT = {10: 0.10, 100: 0.20}

def skip_buy(uid, n):
    user = get_user(uid)
    if not user: return False, "Сначала запусти бота через /start"
    disc = SKIP_PACK_DISCOUNT.get(n, 0)
    price = int(TIME_SKIP_PRICE * n * (1 - disc))
    have = int(user.get("balance", 0) or 0)
    if have < price:
        return False, f"Не хватает монет: нужно {fmt_num(price)}, у тебя {fmt_num(have)}"
    update_user(uid, balance=have - price, time_skips=int(user.get("time_skips", 0) or 0) + n)
    txt = f"⏩ Куплено скипов: {n} за {fmt_num(price)} монет"
    if disc: txt += f" (скидка {int(disc * 100)}%)"
    return True, txt

def skip_use(uid, n):
    if USE_TIME_SKIP_FN is None:
        return False, "⚠️ В шапке патча не задана USE_TIME_SKIP_FN — впиши имя функции скипа"
    user = get_user(uid)
    if not user: return False, "Сначала запусти бота через /start"
    have = int(user.get("time_skips", 0) or 0)
    if have <= 0: return False, "Скипов нет — купи в магазине"
    n = min(n, have)
    done = 0
    for _ in range(n):
        try: ok = USE_TIME_SKIP_FN(uid)
        except Exception: ok = False
        if not ok: break
        done += 1
    if not done: return False, "Нечего скипать: запусти экспедицию или подожди зарядки сборщика"
    return True, f"⏩ Потрачено скипов: {done}"

def skip_menu_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⏩ Купить ×1", callback_data="skip:buy:1")],
        [InlineKeyboardButton(text="⏩ Купить ×10", callback_data="skip:buy:10")],
        [InlineKeyboardButton(text="⏩ Купить ×100", callback_data="skip:buy:100")],
        [InlineKeyboardButton(text="▶️ Потратить ×10", callback_data="skip:use:10")],
        [InlineKeyboardButton(text="▶️ Потратить ВСЁ", callback_data="skip:use:999999")],
        [InlineKeyboardButton(text="« Назад", callback_data="skip:main:0")],
    ])

def skip_menu_text(uid):
    user = get_user(uid)
    have = int(user.get("time_skips", 0) or 0) if user else 0
    d10 = SKIP_PACK_DISCOUNT.get(10, 0); d100 = SKIP_PACK_DISCOUNT.get(100, 0)
    return ("⏩ СКИПЫ ВРЕМЕНИ\n"
            f"В наличии: {have} шт.\n\n"
            f"Цена за 1: {fmt_num(TIME_SKIP_PRICE)} монет\n"
            f"Упаковка ×10: {fmt_num(int(TIME_SKIP_PRICE * 10 * (1 - d10)))} монет (−{int(d10 * 100)}%)\n"
            f"Упаковка ×100: {fmt_num(int(TIME_SKIP_PRICE * 100 * (1 - d100)))} монет (−{int(d100 * 100)}%)\n\n"
            "Трата: завершает экспедицию с полной наградой и заряжает автосборщик.")

@dp.message(F.text == "⏩ Скипы")
async def skip_menu_btn(message: Message):
    await message.answer(skip_menu_text(message.from_user.id), reply_markup=skip_menu_kb())

@dp.callback_query(F.data.startswith("skip:"))
async def skip_cb(cq: CallbackQuery):
    uid = cq.from_user.id
    _, act, val = cq.data.split(":")
    if act == "main":
        await _edit(cq, skip_menu_text(uid), skip_menu_kb()); await cq.answer(); return
    if act == "buy":
        ok, msg = skip_buy(uid, int(val))
        await cq.answer(msg, show_alert=True)
        if ok: await _edit(cq, skip_menu_text(uid), skip_menu_kb())
        return
    if act == "use":
        ok, msg = skip_use(uid, int(val))
        await cq.answer(msg, show_alert=True)
        if ok: await _edit(cq, skip_menu_text(uid), skip_menu_kb())
        return
    await cq.answer()

# ---------------------------------------------------------------------
# 4. МАТЕРИАЛЫ И ЗВЁЗДЫ
# ---------------------------------------------------------------------
def _mats_init():
    conn = get_conn(); cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS mats (uid INTEGER, key TEXT, cnt INTEGER DEFAULT 0, PRIMARY KEY (uid, key))")
    conn.commit(); conn.close()
_mats_init()

def mats_add(uid, key, n):
    if n <= 0: return
    conn = get_conn(); cur = conn.cursor()
    cur.execute("INSERT INTO mats (uid, key, cnt) VALUES (?,?,?) ON CONFLICT(uid, key) DO UPDATE SET cnt = cnt + ?", (uid, key, n, n))
    conn.commit(); conn.close()

def mats_get(uid):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT key, cnt FROM mats WHERE uid=?", (uid,))
    res = {k: c for k, c in cur.fetchall()}; conn.close()
    return res

MATS_NAMES = {"mat_common": "🧱 Обычные", "mat_rare": "🌀 Редкие"}
STAR_BONUS_PER = 0.25
STAR_COSTS = {2: (10, 0), 3: (25, 5), 4: (50, 15), 5: (120, 40)}

def _stars_init():
    conn = get_conn(); cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS char_stars (uid INTEGER, key TEXT, stars INTEGER DEFAULT 1, PRIMARY KEY (uid, key))")
    conn.commit(); conn.close()
_stars_init()

def char_stars(uid, key):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT stars FROM char_stars WHERE uid=? AND key=?", (uid, key))
    row = cur.fetchone(); conn.close()
    return row[0] if row else 1

def char_star_mult(uid, key):
    return 1 + STAR_BONUS_PER * (char_stars(uid, key) - 1)

def char_star_upgrade(uid, key, base_bonus):
    st = char_stars(uid, key)
    if st >= 5: return False, "Максимум звёзд (5★) у этого персонажа."
    cost = STAR_COSTS[st + 1]
    have = mats_get(uid)
    c_have, r_have = have.get("mat_common", 0), have.get("mat_rare", 0)
    if c_have < cost[0] or r_have < cost[1]:
        need = []
        if c_have < cost[0]: need.append(f"🧱 обычных: {cost[0] - c_have}")
        if r_have < cost[1]: need.append(f"🌀 редких: {cost[1] - r_have}")
        return False, "Не хватает материалов: " + ", ".join(need)
    mats_add(uid, "mat_common", -cost[0]); mats_add(uid, "mat_rare", -cost[1])
    conn = get_conn(); cur = conn.cursor()
    cur.execute("INSERT INTO char_stars (uid, key, stars) VALUES (?,?,?) ON CONFLICT(uid, key) DO UPDATE SET stars=?", (uid, key, st + 1, st + 1))
    conn.commit(); conn.close()
    new_bonus = base_bonus * (1 + STAR_BONUS_PER * (st + 1 - 1))
    return True, f"⭐ {key}: теперь {st + 1}★! Бонус: +{fmt_num(new_bonus)}%"

def char_list_line(name, rar, base_bonus, stars):
    emo = {"обычный": "⚪", "редкий": "🔵", "эпический": "🟣", "легендарный": "🟠", "мифический": "🔴", "уникальный": "🌈"}.get(rar, "⚪")
    return f"{emo} {name} {'⭐' * stars} — +{fmt_num(base_bonus * (1 + STAR_BONUS_PER * (stars - 1)))}%"

def sort_characters(chars):
    RARITY_SORT_IDX = {r: i for i, r in enumerate(RARITY_ORDER)}
    def sort_key(c):
        stars = c.get("stars", 1)
        return (-RARITY_SORT_IDX.get(c.get("rar", "обычный"), 0), -(c.get("bonus", 0) * (1 + STAR_BONUS_PER * (stars - 1))), -stars)
    return sorted(chars, key=sort_key)

# ---------------------------------------------------------------------
# 5. КРИСТАЛЛЫ
# ---------------------------------------------------------------------
def _cry_init():
    conn = get_conn(); cur = conn.cursor()
    try: cur.execute("ALTER TABLE users ADD COLUMN crystals INTEGER DEFAULT 0")
    except Exception: pass
    cur.execute("CREATE TABLE IF NOT EXISTS temp_boosts (uid INTEGER, kind TEXT, mult REAL, until TEXT, PRIMARY KEY (uid, kind))")
    cur.execute("CREATE TABLE IF NOT EXISTS perm_boosts (uid INTEGER, kind TEXT, value REAL, PRIMARY KEY (uid, kind))")
    conn.commit(); conn.close()
_cry_init()

def crystals_get(uid):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT crystals FROM users WHERE user_id=?", (uid,))
    row = cur.fetchone(); conn.close()
    return int(row[0]) if row and row[0] is not None else 0

def crystals_add(uid, n):
    if n <= 0: return
    conn = get_conn(); cur = conn.cursor()
    cur.execute("UPDATE users SET crystals = COALESCE(crystals, 0) + ? WHERE user_id=?", (n, uid))
    conn.commit(); conn.close()

def _tempboost_set(uid, kind, mult, hours):
    conn = get_conn(); cur = conn.cursor()
    until = (datetime.now() + timedelta(hours=hours)).isoformat()
    cur.execute("INSERT INTO temp_boosts (uid, kind, mult, until) VALUES (?,?,?,?) ON CONFLICT(uid, kind) DO UPDATE SET mult=?, until=?", (uid, kind, mult, until, mult, until))
    conn.commit(); conn.close()

def temp_boost_mult(uid, kind):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT mult, until FROM temp_boosts WHERE uid=? AND kind=?", (uid, kind))
    row = cur.fetchone(); conn.close()
    if not row: return 1.0
    try:
        if datetime.fromisoformat(row[1]) < datetime.now(): return 1.0
    except (ValueError, TypeError): return 1.0
    return float(row[0])

def perm_boost(uid, kind):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT value FROM perm_boosts WHERE uid=? AND kind=?", (uid, kind))
    row = cur.fetchone(); conn.close()
    return float(row[0]) if row else 0.0

CRYSTAL_SHOP = [
    {"key": "boost_mine", "name": "🔥 Буст добычи ×3 (2 ч)", "price": 8, "type": "temp", "kind": "mine", "mult": 3.0},
    {"key": "boost_coins", "name": "💰 Буст монет ×3 (2 ч)", "price": 8, "type": "temp", "kind": "coins", "mult": 3.0},
    {"key": "boost_xp", "name": "📈 Буст опыта ×3 (2 ч)", "price": 8, "type": "temp", "kind": "xp", "mult": 3.0},
    {"key": "skip5", "name": "⏩ 5 скипов времени", "price": 10, "type": "skip", "value": 5},
    {"key": "mat_pack_s", "name": "🧱 10 обычных", "price": 12, "type": "mat", "mat": "mat_common", "value": 10},
    {"key": "mat_pack_r", "name": "🌀 5 редких", "price": 25, "type": "mat", "mat": "mat_rare", "value": 5},
    {"key": "perm_mine", "name": "⛏️ +5% добычи (навсегда)", "price": 60, "type": "perm", "kind": "mine", "value": 0.05},
    {"key": "perm_coins", "name": "🪙 +5% монет (навсегда)", "price": 50, "type": "perm", "kind": "coins", "value": 0.05},
    {"key": "perm_xp", "name": "📈 +5% опыта (навсегда)", "price": 40, "type": "perm", "kind": "xp", "value": 0.05},
    {"key": "frame_gold", "name": "🖼 Рамка «Золотая»", "price": 15, "type": "frame", "value": "gold"},
    {"key": "frame_fire", "name": "🖼 Рамка «Огненная»", "price": 30, "type": "frame", "value": "fire"},
    {"key": "frame_neon", "name": "🖼 Рамка «Неон»", "price": 45, "type": "frame", "value": "neon"},
    {"key": "frame_galaxy", "name": "🖼 Рамка «Галактика»", "price": 80, "type": "frame", "value": "galaxy"},
]
CRYSTAL_SHOP_BY_KEY = {i["key"]: i for i in CRYSTAL_SHOP}

def _frames_init():
    conn = get_conn(); cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS frames_state (uid INTEGER PRIMARY KEY, owned TEXT DEFAULT '[]', active TEXT DEFAULT '')")
    conn.commit(); conn.close()
_frames_init()

def frames_get(uid):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT owned, active FROM frames_state WHERE uid=?", (uid,))
    row = cur.fetchone(); conn.close()
    if not row: return [], ""
    try: return json.loads(row[0]), (row[1] or "")
    except Exception: return [], ""

def frames_grant(uid, key):
    owned, active = frames_get(uid)
    if key not in owned: owned.append(key)
    conn = get_conn(); cur = conn.cursor()
    cur.execute("INSERT INTO frames_state (uid, owned, active) VALUES (?,?,?) ON CONFLICT(uid) DO UPDATE SET owned=?", (uid, json.dumps(owned), active, json.dumps(owned)))
    conn.commit(); conn.close()

def crystals_shop_text(uid):
    bal = crystals_get(uid)
    lines = ["💎 КРИСТАЛЬНЫЙ МАГАЗИН", f"Баланс: 💎 {bal}", "",]
    for it in CRYSTAL_SHOP:
        lines.append(f"• {it['name']} — 💎 {it['price']}")
    return "\n".join(lines)

def crystals_buy(uid, key):
    user = get_user(uid)
    if not user: return False, "Сначала запусти бота через /start"
    it = CRYSTAL_SHOP_BY_KEY.get(key)
    if not it: return False, "Товар не найден."
    bal = crystals_get(uid)
    if bal < it["price"]: return False, f"Не хватает кристаллов: нужно 💎 {it['price']}, у тебя 💎 {bal}"
    crystals_add(uid, -it["price"])
    t = it["type"]
    if t == "temp":
        _tempboost_set(uid, it["kind"], it["mult"], 2)
        msg = f"🔥 {it['name']} — активен 2 часа!"
    elif t == "skip":
        update_user(uid, time_skips=int(user.get("time_skips", 0) or 0) + it["value"])
        msg = f"⏩ +{it['value']} скипов времени!"
    elif t == "mat":
        mats_add(uid, it["mat"], it["value"])
        msg = f"{MATS_NAMES.get(it['mat'], 'Материалы')}: +{it['value']}"
    elif t == "perm":
        conn = get_conn(); cur = conn.cursor()
        cur.execute("INSERT INTO perm_boosts (uid, kind, value) VALUES (?,?,?) ON CONFLICT(uid, kind) DO UPDATE SET value = value + ?", (uid, it["kind"], it["value"], it["value"]))
        conn.commit(); conn.close()
        total = perm_boost(uid, it["kind"])
        msg = f"✨ НАВСЕГДА +{int(total * 100)}% ({it['kind']}). Итого: +{int(total * 100)}%"
    elif t == "frame":
        frames_grant(uid, it["value"])
        msg = "🖼 Рамка куплена! Активируй её в разделе «Сменить аву»."
    else: msg = "Ок!"
    return True, f"💎 −{it['price']}\n{msg}"

def crystals_kb():
    rows = []
    for i in range(0, len(CRYSTAL_SHOP), 2):
        rows.append([InlineKeyboardButton(text=f"{it['name']} · 💎{it['price']}", callback_data=f"cshop:buy:{it['key']}") for it in CRYSTAL_SHOP[i:i + 2]])
    return InlineKeyboardMarkup(inline_keyboard=rows)

@dp.message(F.text == "💎 Кристаллы")
async def crystals_menu_btn(message: Message):
    if not get_user(message.from_user.id):
        await message.answer("Сначала запусти бота через /start"); return
    await message.answer(crystals_shop_text(message.from_user.id), reply_markup=crystals_kb())

@dp.callback_query(F.data.startswith("cshop:"))
async def crystals_cb(cq: CallbackQuery):
    uid = cq.from_user.id
    _, act, key = cq.data.split(":")
    if act == "buy":
        ok, msg = crystals_buy(uid, key)
        await cq.answer(msg, show_alert=True)
        if ok: await _edit(cq, crystals_shop_text(uid), crystals_kb())
        return
    await cq.answer()

# ---------------------------------------------------------------------
# 6. КЕЙСЫ
# ---------------------------------------------------------------------
MATCASE_COOLDOWN_HOURS = 6
MATCASE_PRICE = 2_000_000

def _matcase_init():
    conn = get_conn(); cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS matcase (uid INTEGER PRIMARY KEY, last TEXT)")
    conn.commit(); conn.close()
_matcase_init()

def matcase_mins_left(uid):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT last FROM matcase WHERE uid=?", (uid,))
    row = cur.fetchone(); conn.close()
    if not row or not row[0]: return 0
    try: end = datetime.fromisoformat(row[0]) + timedelta(hours=MATCASE_COOLDOWN_HOURS)
    except (ValueError, TypeError): return 0
    return max(0, int((end - datetime.now()).total_seconds() // 60))

def matcase_open(uid):
    user = get_user(uid)
    if not user: return False, "Сначала запусти бота через /start"
    left = matcase_mins_left(uid)
    if left > 0: return False, f"Кейс будет доступен через {left // 60} ч {left % 60} мин"
    if int(user.get("balance", 0) or 0) < MATCASE_PRICE: return False, f"Нужно {fmt_num(MATCASE_PRICE)} монет"
    update_user(uid, balance=int(user.get("balance", 0) or 0) - MATCASE_PRICE)
    conn = get_conn(); cur = conn.cursor()
    now_iso = datetime.now().isoformat()
    cur.execute("INSERT INTO matcase (uid, last) VALUES (?,?) ON CONFLICT(uid) DO UPDATE SET last=?", (uid, now_iso, now_iso))
    conn.commit(); conn.close()
    ach_bump(uid, "case")
    c_common = random.randint(5, 20); c_rare = random.randint(1, 5)
    mats_add(uid, "mat_common", c_common); mats_add(uid, "mat_rare", c_rare)
    msg = f"🧱 МАТЕРИАЛ-КЕЙС!\n🧱 Обычных: +{c_common}\n🌀 Редких: +{c_rare}"
    if random.random() < 0.03:
        crystals_add(uid, 1); msg += "\n💎 БОНУС: +1 кристалл!"
    return True, msg

@dp.callback_query(F.data == "matcase:open")
async def matcase_cb(cq: CallbackQuery):
    ok, msg = matcase_open(cq.from_user.id)
    await cq.answer(msg, show_alert=True)

BOOSTCASE_COOLDOWN_HOURS = 8
BOOSTCASE_PRICE = 5_000_000

def _boostcase_init():
    conn = get_conn(); cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS boostcase (uid INTEGER PRIMARY KEY, last TEXT)")
    conn.commit(); conn.close()
_boostcase_init()

def boostcase_mins_left(uid):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT last FROM boostcase WHERE uid=?", (uid,))
    row = cur.fetchone(); conn.close()
    if not row or not row[0]: return 0
    try: end = datetime.fromisoformat(row[0]) + timedelta(hours=BOOSTCASE_COOLDOWN_HOURS)
    except (ValueError, TypeError): return 0
    return max(0, int((end - datetime.now()).total_seconds() // 60))

BOOSTCASE_REWARDS = [
    {"name": "🔥 Буст добычи ×2 (1 ч)", "kind": "mine", "mult": 2.0, "hours": 1, "chance": 30},
    {"name": "💰 Буст монет ×2 (1 ч)", "kind": "coins", "mult": 2.0, "hours": 1, "chance": 30},
    {"name": "📈 Буст опыта ×2 (1 ч)", "kind": "xp", "mult": 2.0, "hours": 1, "chance": 30},
    {"name": "🔥 Буст добычи ×3 (2 ч)", "kind": "mine", "mult": 3.0, "hours": 2, "chance": 5},
    {"name": "💰 Буст монет ×3 (2 ч)", "kind": "coins", "mult": 3.0, "hours": 2, "chance": 5},
    {"name": "📈 Буст опыта ×3 (2 ч)", "kind": "xp", "mult": 3.0, "hours": 2, "chance": 5},
    {"name": "💎 1 кристалл", "kind": "crystal", "value": 1, "chance": 3},
]

def boostcase_open(uid):
    user = get_user(uid)
    if not user: return False, "Сначала запусти бота через /start"
    left = boostcase_mins_left(uid)
    if left > 0: return False, f"Кейс бустов через {left // 60} ч {left % 60} мин"
    if int(user.get("balance", 0) or 0) < BOOSTCASE_PRICE: return False, f"Нужно {fmt_num(BOOSTCASE_PRICE)} монет"
    update_user(uid, balance=int(user.get("balance", 0) or 0) - BOOSTCASE_PRICE)
    conn = get_conn(); cur = conn.cursor()
    now_iso = datetime.now().isoformat()
    cur.execute("INSERT INTO boostcase (uid, last) VALUES (?,?) ON CONFLICT(uid) DO UPDATE SET last=?", (uid, now_iso, now_iso))
    conn.commit(); conn.close()
    total_w = sum(r["chance"] for r in BOOSTCASE_REWARDS)
    roll = random.uniform(0, total_w); acc = 0.0; picked = BOOSTCASE_REWARDS[-1]
    for r in BOOSTCASE_REWARDS:
        acc += r["chance"]
        if roll < acc: picked = r; break
    if picked["kind"] == "crystal":
        crystals_add(uid, picked["value"])
        return True, f"🎁 КЕЙС БУСТОВ!\n💎 +{picked['value']} кристалл"
    _tempboost_set(uid, picked["kind"], picked["mult"], picked["hours"])
    return True, f"🎁 КЕЙС БУСТОВ!\n{picked['name']} — активирован!"

@dp.callback_query(F.data == "boostcase:open")
async def boostcase_cb(cq: CallbackQuery):
    ok, msg = boostcase_open(cq.from_user.id)
    await cq.answer(msg, show_alert=True)

def cases_menu_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=f"🧱 Материал-кейс ({fmt_num(MATCASE_PRICE)} монет)", callback_data="matcase:open")],
        [InlineKeyboardButton(text=f"🎁 Кейс бустов ({fmt_num(BOOSTCASE_PRICE)} монет)", callback_data="boostcase:open")],
    ])

def cases_menu_text(uid):
    m_left = matcase_mins_left(uid); b_left = boostcase_mins_left(uid)
    def fmt(left): return f"{left // 60} ч {left % 60} мин" if left > 0 else "готов!"
    return ("🎁 КЕЙСЫ\n\n"
            f"🧱 Материал-кейс: {fmt(m_left)}\n"
            f"   🧱 5–20 обычных + 🌀 1–5 редких, шанс 3% на 💎\n\n"
            f"🎁 Кейс бустов: {fmt(b_left)}\n"
            "   🔥/💰/📈 бусты ×2–×3 на 1–2 ч, редкий шанс на 💎\n\n"
            "Материалы нужны для звёзд персонажей!")

@dp.message(F.text == "🎁 Кейсы")
async def cases_menu_btn(message: Message):
    if not get_user(message.from_user.id):
        await message.answer("Сначала запусти бота через /start"); return
    await message.answer(cases_menu_text(message.from_user.id), reply_markup=cases_menu_kb())

# ---------------------------------------------------------------------
# 7. ДОСТИЖЕНИЯ
# ---------------------------------------------------------------------
from bisect import bisect_right
ACH_TIERS = 1000

ACH_CATS = [
    ("mine_ore", "⛏️", "Руда", 50, 200_000_000, "добыть {n} руды", 0),
    ("mine_cnt", "⛏️", "Копки", 20, 5_000_000, "сделать {n} копков", 0),
    ("sell", "💰", "Продажи", 3, 500_000, "продать руду {n} раз", 0),
    ("spin", "🎲", "Рулетка", 5, 1_000_000, "крутить рулетку {n} раз", 0),
    ("level", "📈", "Уровни", 3, 0, "достичь {n} уровня", 5),
    ("coins", "🪙", "Заработок", 1_000, 1_000_000_000_000, "заработать {n} монет", 0),
    ("boss", "👹", "Боссы", 500, 100_000_000_000, "нанести {n} урона боссам", 0),
    ("exp", "🧭", "Экспедиции", 1, 20_000, "завершить {n} экспедиций", 0),
    ("case", "🎁", "Кейсы", 1, 50_000, "открыть {n} кейсов", 0),
    ("harv", "🤖", "Сборщик", 1, 5_000, "улучшить сборщик {n} раз", 0),
]

ACH_BANDS = [
    (1, 600, "⚪", "обычное", 1.0),
    (601, 850, "🔵", "редкое", 3.0),
    (851, 970, "🟣", "эпическое", 10.0),
    (971, 1000, "🌟", "легендарное", 40.0),
]

ACH_STAGES = {
    "mine_ore": ["Первые глыбы", "Шахтёр", "Старатель", "Король горы", "Повелитель руды", "Абсолютная шахта"],
    "mine_cnt": ["Любитель кирки", "Работяга", "Ветеран шахт", "Мастер кирки", "Легенда копков", "Вечный рудокоп"],
    "sell": ["Первая монета", "Торговец", "Купец", "Оптовик", "Магнат рынка", "Экономика — это я"],
    "spin": ["Случайный игрок", "Игрок", "Азартный", "Крупье-магнит", "Хозяин фортуны", "Судьба в кулаке"],
    "level": ["Зелёный новичок", "Крепкий середняк", "Профи", "Ветеран", "Мастер уровня", "За гранью прокачки"],
    "coins": ["Первый заработок", "Прибавка", "Капитал", "Богач", "Миллионер", "Хозяин сокровищниц"],
    "boss": ["Первая царапина", "Дуэлянт", "Гроза боссов", "Мясник боссов", "Палач", "Смерть боссов"],
    "exp": ["Первый поход", "Ходок", "Исследователь", "Командир отряда", "Покоритель глубин", "Живая легенда походов"],
    "case": ["Любопытный", "Коллекционер", "Открыватель", "Кейс-маньяк", "Хранитель дропа", "Абсолютный дроп"],
    "harv": ["Первый помощник", "Автоматизатор", "Инженер", "Робототехник", "Повелитель сборщиков", "Фабрика руды"],
}

ACH_PER_PAGE = 8

def _ach_sig3(x):
    if x < 10_000: return int(round(x))
    e = 10 ** (len(str(int(x))) - 3)
    return int(round(x / e) * e)

def _ach_raw(cat, tier):
    key, emoji, name, base, end, tpl, lin = cat
    if lin: return base + lin * tier
    g = (end / base) ** (1.0 / (ACH_TIERS - 1))
    return base * (g ** (tier - 1))

ACH_TH = []
for _c in ACH_CATS:
    _ths, _prev = [], 0
    for _t in range(1, ACH_TIERS + 1):
        _v = max(1, max(_ach_sig3(_ach_raw(_c, _t)), _prev + 1))
        _ths.append(_v); _prev = _v
    ACH_TH.append(_ths)

def ach_rarity(tier):
    for lo, hi, emo, name, mult in ACH_BANDS:
        if lo <= tier <= hi: return emo, name, mult
    return "⚪", "обычное", 1.0

def ach_stage_title(key, tier):
    idx = min(len(ACH_STAGES[key]) - 1, (tier - 1) * len(ACH_STAGES[key]) // ACH_TIERS)
    return ACH_STAGES[key][idx]

def ach_name(cat_i, tier):
    key = ACH_CATS[cat_i][0]; tpl = ACH_CATS[cat_i][5]
    return f"{ach_stage_title(key, tier)}: {tpl.format(n=fmt_num(ACH_TH[cat_i][tier - 1]))}"

def ach_reward(tier):
    coins = 100 * tier * tier; xp = 10 * tier
    skips = 1 if (tier >= 971 and tier % 10 == 0) else 0
    crystals = 0
    if tier >= 971:
        crystals = 2
        if tier % 100 == 0: crystals += 3
    mat_common = 3 if 851 <= tier <= 970 else (5 if tier >= 971 else 0)
    mat_rare = 5 if tier >= 971 else 0
    return {"coins": coins, "xp": xp, "skips": skips, "crystals": crystals, "mat_common": mat_common, "mat_rare": mat_rare}

def ach_bump(uid, cat, amount=1):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("INSERT INTO ach_stats (uid, cat, cnt) VALUES (?,?,?) ON CONFLICT(uid, cat) DO UPDATE SET cnt = cnt + ?", (uid, cat, amount, amount))
    conn.commit(); conn.close()

def ach_max(uid, cat, value):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("INSERT INTO ach_stats (uid, cat, cnt) VALUES (?,?,?) ON CONFLICT(uid, cat) DO UPDATE SET cnt = MAX(cnt, ?)", (uid, cat, value, value))
    conn.commit(); conn.close()

def _ach_row(uid, cat):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT cnt, claimed FROM ach_stats WHERE uid=? AND cat=?", (uid, cat))
    row = cur.fetchone(); conn.close()
    return (row[0], row[1]) if row else (0, 0)

def _ach_init():
    conn = get_conn(); cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS ach_stats (uid INTEGER, cat TEXT, cnt INTEGER DEFAULT 0, claimed INTEGER DEFAULT 0, PRIMARY KEY (uid, cat))")
    conn.commit(); conn.close()
_ach_init()

def ach_summary(uid):
    unlocked_b = [0, 0, 0, 0]; claimed_b = [0, 0, 0, 0]
    total_u = total_c = 0
    for cat_i in range(len(ACH_CATS)):
        cnt, claimed = _ach_row(uid, ACH_CATS[cat_i][0])
        unlocked = bisect_right(ACH_TH[cat_i], cnt)
        total_u += unlocked; total_c += claimed
        for bi, (lo, hi, emo, nm, _m) in enumerate(ACH_BANDS):
            unlocked_b[bi] += max(0, min(unlocked, hi) - lo + 1)
            claimed_b[bi] += max(0, min(claimed, hi) - lo + 1)
    lines = ["🏆 ДОСТИЖЕНИЯ", f"Прогресс: {fmt_num(total_u)} / 10 000 · Забрано: {fmt_num(total_c)}", ""]
    for bi, (lo, hi, emo, nm, _m) in enumerate(ACH_BANDS):
        n_in_band = hi - lo + 1
        lines.append(f"{emo} {nm.capitalize()}: открыто {unlocked_b[bi]}/{n_in_band * len(ACH_CATS)}, забрано {claimed_b[bi]}")
    ready = total_u - total_c
    if ready:
        lines.append(""); lines.append(f"🎁 Готово к получению: {fmt_num(ready)} достижений!")
    return "\n".join(lines), ready

def ach_claim_all(uid):
    user = get_user(uid)
    if not user: return None, "Сначала запусти бота через /start"
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT cat, cnt, claimed FROM ach_stats WHERE uid=?", (uid,))
    rows = {r[0]: (r[1], r[2]) for r in cur.fetchall()}
    conn.close()
    coins = xp = skips = cry = mc = mr = total = 0
    details = []; updates = []
    for cat_i, (key, emoji, name, *_rest) in enumerate(ACH_CATS):
        cnt, claimed = rows.get(key, (0, 0))
        unlocked = bisect_right(ACH_TH[cat_i], cnt)
        if unlocked <= claimed: continue
        for t in range(claimed + 1, unlocked + 1):
            r = ach_reward(t)
            coins += r["coins"]; xp += r["xp"]; skips += r["skips"]; cry += r["crystals"]
            mc += r["mat_common"]; mr += r["mat_rare"]
        total += unlocked - claimed
        details.append(f"{emoji} {name}: +{unlocked - claimed}")
        updates.append((unlocked, key))
    if not total: return None, "Пока нечего забирать — выполняй достижения!"
    conn = get_conn(); cur = conn.cursor()
    for unlocked, key in updates:
        cur.execute("UPDATE ach_stats SET claimed=? WHERE uid=? AND cat=?", (unlocked, uid, key))
    conn.commit(); conn.close()
    if mc: mats_add(uid, "mat_common", mc)
    if mr: mats_add(uid, "mat_rare", mr)
    if cry: crystals_add(uid, cry)
    update_user(uid, balance=int(user.get("balance", 0) or 0) + coins, xp=int(user.get("xp", 0) or 0) + xp, time_skips=int(user.get("time_skips", 0) or 0) + skips)
    msg = f"🏆 Забрано достижений: {fmt_num(total)}\n" + "\n".join(details) + f"\n\n💰 +{fmt_num(coins)} монет\n📈 +{fmt_num(xp)} опыта"
    if skips: msg += f"\n⏩ +{skips} скипов времени"
    if cry: msg += f"\n💎 +{cry} кристаллов"
    if mc or mr: msg += f"\n🧱 Материалы: {mc} обычных, {mr} редких"
    return total, msg

def ach_claim_cat(uid, cat_i):
    user = get_user(uid)
    if not user: return None, "Сначала запусти бота через /start"
    key = ACH_CATS[cat_i][0]
    cnt, claimed = _ach_row(uid, key)
    unlocked = bisect_right(ACH_TH[cat_i], cnt)
    if unlocked <= claimed: return None, "В этой категории пока нечего забирать."
    coins = xp = skips = cry = mc = mr = 0
    for t in range(claimed + 1, unlocked + 1):
        r = ach_reward(t)
        coins += r["coins"]; xp += r["xp"]; skips += r["skips"]; cry += r["crystals"]
        mc += r["mat_common"]; mr += r["mat_rare"]
    conn = get_conn(); cur = conn.cursor()
    cur.execute("UPDATE ach_stats SET claimed=? WHERE uid=? AND cat=?", (unlocked, uid, key))
    conn.commit(); conn.close()
    if mc: mats_add(uid, "mat_common", mc)
    if mr: mats_add(uid, "mat_rare", mr)
    if cry: crystals_add(uid, cry)
    update_user(uid, balance=int(user.get("balance", 0) or 0) + coins, xp=int(user.get("xp", 0) or 0) + xp, time_skips=int(user.get("time_skips", 0) or 0) + skips)
    msg = f"🏆 Забрано {unlocked - claimed} достижений!\n💰 +{fmt_num(coins)} монет\n📈 +{fmt_num(xp)} опыта"
    if cry: msg += f"\n💎 +{cry} кристаллов"
    if mc or mr: msg += f"\n🧱 Материалы: {mc} обычных, {mr} редких"
    if skips: msg += f"\n⏩ +{skips} скипов"
    return unlocked - claimed, msg

def ach_text_cat(uid, cat_i, page):
    key, emoji, name, *_ = ACH_CATS[cat_i]
    cnt, claimed = _ach_row(uid, key)
    unlocked = bisect_right(ACH_TH[cat_i], cnt)
    ready = unlocked - claimed
    ths = ACH_TH[cat_i]
    total_pages = (ACH_TIERS + ACH_PER_PAGE - 1) // ACH_PER_PAGE
    page = max(0, min(page, total_pages - 1))
    lines = [f"{emoji} {name} — достижения", f"Прогресс: {fmt_num(cnt)} · открыто {unlocked}/1000 · забрано {claimed}", f"🎁 Готово: {ready}", ""]
    for t in range(page * ACH_PER_PAGE + 1, min(page * ACH_PER_PAGE + ACH_PER_PAGE, ACH_TIERS) + 1):
        th = ths[t - 1]
        r_emo, _r_name, _m = ach_rarity(t)
        nm = ach_name(cat_i, t)
        if t <= claimed: lines.append(f"✅ {r_emo} {nm}")
        elif t <= unlocked: lines.append(f"🎁 {r_emo} {nm} — забрать!")
        else:
            pct = min(100, int(cnt * 100 // th))
            lines.append(f"▫️ {r_emo} {nm} — {pct}% ({fmt_num(min(cnt, th))}/{fmt_num(th)})")
    lines.append(f"\nСтраница {page + 1}/{total_pages}")
    return "\n".join(lines)

def ach_main_kb(ready_total):
    rows = []
    for i in range(0, len(ACH_CATS), 2):
        rows.append([InlineKeyboardButton(text=f"{c[1]} {c[2]}", callback_data=f"ach:cat:{c[0]}:0") for c in ACH_CATS[i:i + 2]])
    if ready_total:
        rows.append([InlineKeyboardButton(text=f"✅ Забрать всё ({fmt_num(ready_total)})", callback_data="ach:all:0:0")])
    return InlineKeyboardMarkup(inline_keyboard=rows)

def ach_cat_kb(cat_i, page, ready):
    key = ACH_CATS[cat_i][0]
    total_pages = (ACH_TIERS + ACH_PER_PAGE - 1) // ACH_PER_PAGE
    nav = []
    if page > 0: nav.append(InlineKeyboardButton(text="⬅️", callback_data=f"ach:cat:{key}:{page - 1}"))
    if ready > 0: nav.append(InlineKeyboardButton(text=f"✅ Забрать ({ready})", callback_data=f"ach:claim:{key}:0"))
    if page < total_pages - 1: nav.append(InlineKeyboardButton(text="➡️", callback_data=f"ach:cat:{key}:{page + 1}"))
    return InlineKeyboardMarkup(inline_keyboard=[nav, [InlineKeyboardButton(text="« Ко всем достижениям", callback_data="ach:main:0:0")]])

@dp.message(F.text == "🏆 Достижения")
async def ach_menu_btn(message: Message):
    if not get_user(message.from_user.id):
        await message.answer("Сначала запусти бота через /start"); return
    text, ready = ach_summary(message.from_user.id)
    await message.answer(text, reply_markup=ach_main_kb(ready))

@dp.callback_query(F.data.startswith("ach:"))
async def ach_cb(cq: CallbackQuery):
    uid = cq.from_user.id
    parts = cq.data.split(":")
    act = parts[1] if len(parts) > 1 else "main"
    if act == "main":
        text, ready = ach_summary(uid); await _edit(cq, text, ach_main_kb(ready)); await cq.answer(); return
    if act == "cat":
        key = parts[2]; page = int(parts[3]) if len(parts) > 3 else 0
        cat_i = next((i for i, c in enumerate(ACH_CATS) if c[0] == key), None)
        if cat_i is None: await cq.answer(); return
        cnt, claimed = _ach_row(uid, key)
        unlocked = bisect_right(ACH_TH[cat_i], cnt)
        if page == 0: page = max(0, (unlocked - 1) // ACH_PER_PAGE)
        await _edit(cq, ach_text_cat(uid, cat_i, page), ach_cat_kb(cat_i, page, unlocked - claimed))
        await cq.answer(); return
    if act == "claim":
        key = parts[2]
        cat_i = next((i for i, c in enumerate(ACH_CATS) if c[0] == key), None)
        if cat_i is None: await cq.answer(); return
        _, msg = ach_claim_cat(uid, cat_i)
        await cq.answer(msg, show_alert=True)
        cnt, claimed = _ach_row(uid, key)
        unlocked = bisect_right(ACH_TH[cat_i], cnt)
        page = max(0, (unlocked - 1) // ACH_PER_PAGE)
        await _edit(cq, ach_text_cat(uid, cat_i, page), ach_cat_kb(cat_i, page, unlocked - claimed))
        return
    if act == "all":
        _, msg = ach_claim_all(uid)
        await cq.answer(msg, show_alert=True)
        text, ready = ach_summary(uid); await _edit(cq, text, ach_main_kb(ready))
        return
    await cq.answer()

# ---------------------------------------------------------------------
# 8. ТИТУЛЫ
# ---------------------------------------------------------------------
TITLES = [
    ("🪨 Новичок шахт", "Старт игры", lambda u, s: True),
    ("⛏️ Старатель", "Уровень 10", lambda u, s: (u.get("level") or 0) >= 10),
    ("🪣 Работяга", "50 копков", lambda u, s: s.get("mine_cnt", 0) >= 50),
    ("🪙 Первая тысяча", "Заработать 1 000 монет", lambda u, s: s.get("coins", 0) >= 1_000),
    ("💎 Алмазный магнат", "Заработать 1 млн монет", lambda u, s: s.get("coins", 0) >= 1_000_000),
    ("🧭 Первопроходец", "1 экспедиция", lambda u, s: s.get("exp", 0) >= 1),
    ("🧭 Ходок", "10 экспедиций", lambda u, s: s.get("exp", 0) >= 10),
    ("🗺️ Исследователь", "100 экспедиций", lambda u, s: s.get("exp", 0) >= 100),
    ("🎁 Открытчик", "25 кейсов", lambda u, s: s.get("case", 0) >= 25),
    ("🎲 Азартный", "100 круток рулетки", lambda u, s: s.get("spin", 0) >= 100),
    ("👹 Гроза боссов", "100 000 урона боссам", lambda u, s: s.get("boss", 0) >= 100_000),
    ("👹 Палач", "1 млн урона боссам", lambda u, s: s.get("boss", 0) >= 1_000_000),
    ("🤖 Инженер", "10 улучшений сборщика", lambda u, s: s.get("harv", 0) >= 10),
    ("👑 Король горы", "Добыть 1 млн руды", lambda u, s: s.get("mine_ore", 0) >= 1_000_000),
    ("👑 Повелитель руды", "Добыть 100 млн руды", lambda u, s: s.get("mine_ore", 0) >= 100_000_000),
    ("📈 Ветеран", "Уровень 50", lambda u, s: (u.get("level") or 0) >= 50),
    ("🏆 Легенда", "Уровень 100", lambda u, s: (u.get("level") or 0) >= 100),
    ("💎 Кристальный барон", "Накопить 50 кристаллов", lambda u, s: crystals_get(u.get("user_id", 0)) >= 50),
    ("⭐ Звёздный коллекционер", "Персонаж с 5★", lambda u, s: False),
    ("🏆 Абсолютный чемпион", "Забрать 5000 достижений", lambda u, s: False),
]

def _titles_init():
    conn = get_conn(); cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS titles_state (uid INTEGER PRIMARY KEY, owned TEXT DEFAULT '[]', active INTEGER DEFAULT 0)")
    conn.commit(); conn.close()
_titles_init()

def _titles_row(uid):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT owned, active FROM titles_state WHERE uid=?", (uid,))
    row = cur.fetchone(); conn.close()
    if not row: return [], 0
    try: return json.loads(row[0]), int(row[1] or 0)
    except Exception: return [], 0

def _titles_save(uid, owned, active):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("INSERT INTO titles_state (uid, owned, active) VALUES (?,?,?) ON CONFLICT(uid) DO UPDATE SET owned=?, active=?", (uid, json.dumps(owned), active, json.dumps(owned), active))
    conn.commit(); conn.close()

def _has_five_star(uid):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT 1 FROM char_stars WHERE uid=? AND stars>=5 LIMIT 1", (uid,))
    ok = cur.fetchone() is not None; conn.close(); return ok

def _claimed_total(uid):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT COALESCE(SUM(claimed),0) FROM ach_stats WHERE uid=?", (uid,))
    total = cur.fetchone()[0]; conn.close(); return int(total or 0)

def titles_check_all(uid):
    user = get_user(uid)
    if not user: return []
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT cat, cnt FROM ach_stats WHERE uid=?", (uid,))
    stats = {r[0]: r[1] for r in cur.fetchall()}; conn.close()
    owned, active = _titles_row(uid); fresh = []
    for i, (name, desc, check) in enumerate(TITLES):
        if i in owned: continue
        try:
            if i == 18: ok = _has_five_star(uid)
            elif i == 19: ok = _claimed_total(uid) >= 5000
            else: ok = bool(check(user, stats))
        except Exception: ok = False
        if ok: fresh.append(i)
    owned = sorted(set(owned) | set(fresh))
    _titles_save(uid, owned, active)
    return [TITLES[i][0] for i in fresh]

def titles_set_active(uid, idx):
    owned, _ = _titles_row(uid)
    if idx not in owned: return False, "Титул ещё не получен."
    _titles_save(uid, owned, idx)
    return True, f"🏅 Титул установлен: {TITLES[idx][0]}"

def titles_text(uid):
    owned, active = _titles_row(uid)
    fresh = titles_check_all(uid)
    owned, active = _titles_row(uid)
    lines = ["🏅 ТИТУЛЫ", f"Получено: {len(owned)}/{len(TITLES)}", ""]
    for i, (name, desc, _c) in enumerate(TITLES):
        mark = "✅" if i in owned else "▫️"
        act = " (активный)" if i == active else ""
        got = f" — {desc}" if i in owned else f" — как получить: {desc}"
        lines.append(f"{mark} {name}{act}{got}")
    if fresh: lines.append(""); lines.append("🎉 Новые титулы: " + ", ".join(fresh))
    return "\n".join(lines)

def titles_kb(uid):
    owned, active = _titles_row(uid)
    rows = []; row = []
    for i in owned:
        row.append(InlineKeyboardButton(text=TITLES[i][0], callback_data=f"title:set:{i}"))
        if len(row) == 2: rows.append(row); row = []
    if row: rows.append(row)
    return InlineKeyboardMarkup(inline_keyboard=rows or [[InlineKeyboardButton(text="Пока нет титулов", callback_data="noop")]])

@dp.message(F.text == "🏅 Титулы")
async def titles_menu_btn(message: Message):
    if not get_user(message.from_user.id):
        await message.answer("Сначала запусти бота через /start"); return
    await message.answer(titles_text(message.from_user.id), reply_markup=titles_kb(message.from_user.id))

@dp.callback_query(F.data.startswith("title:set:"))
async def titles_cb(cq: CallbackQuery):
    uid = cq.from_user.id; idx = int(cq.data.split(":")[2])
    ok, msg = titles_set_active(uid, idx)
    await cq.answer(msg, show_alert=True)
    if ok: await _edit(cq, titles_text(uid), titles_kb(uid))

# ---------------------------------------------------------------------
# 9. АРЕНА И БАЛАНС
# ---------------------------------------------------------------------
@dp.message(F.text == "⚔️ Арена")
async def arena_stub(message: Message):
    await message.answer("⚔️ АРЕНА\n\nВсё в разработке 🔨\nСкоро: PvP-бои между шахтёрами, рейтинги и ставки руды.\nСледи за обновлениями!")

BOSS_BASE_HP = 5_000_000
BOSS_STAGE_MULT = 1.6
BOSS_STAGE_COUNT = 6

def boss_stage_hp(stage):
    return int(BOSS_BASE_HP * (BOSS_STAGE_MULT ** stage))

ARTIFACT_PRICE_MULT = 1.5
def artifact_price(base):
    return int(base * ARTIFACT_PRICE_MULT)

TOWER_REWARD_COINS = 800
TOWER_REWARD_XP = 60
TOWER_RARE_ORE_CHANCE = 0.35
TOWER_CRYSTAL_FLOOR = 10
TOWER_CRYSTAL_CHANCE = 0.02

def tower_reward(floor):
    coins = int(TOWER_REWARD_COINS * (floor ** 1.5))
    xp = int(TOWER_REWARD_XP * floor)
    return coins, xp, random.random() < TOWER_RARE_ORE_CHANCE

# ---------------------------------------------------------------------
# 10. АВА И РУЛЕТКА
# ---------------------------------------------------------------------
AVATAR_PENDING = {}

def request_avatar_change(uid):
    AVATAR_PENDING[uid] = True

@dp.message(F.photo | F.animation | F.video | F.document)
async def media_avatar_guard(message: Message):
    uid = message.from_user.id
    if not AVATAR_PENDING.pop(uid, None):
        return  # аватар не ждём — вложение игнорируем (фикс «любая картинка = смена авы»)
    if message.document and not (message.document.mime_type or "").startswith("image/"):
        await message.answer("Пришли фото или GIF-картинку 🙂")
        return
    is_gif = bool(message.animation) or bool(
        message.document and message.document.mime_type == "image/gif")
    file_id = None
    if message.photo:
        file_id = message.photo[-1].file_id
    elif message.animation:
        file_id = message.animation.file_id
    elif message.document:
        file_id = message.document.file_id
    elif message.video:
        file_id = message.video.file_id
    if not file_id:
        await message.answer("Не понял вложение — пришли фото или GIF.")
        return
    user = get_user(uid)
    if not user:
        await message.answer("Сначала запусти бота через /start")
        return
    if is_gif and user["level"] < GIF_AVATAR_MIN_LEVEL:
        await message.answer(
            f"🔒 GIF-аватар доступен только с {GIF_AVATAR_MIN_LEVEL} уровня!\n"
            f"У тебя сейчас {user['level']} — осталось прокачать "
            f"{GIF_AVATAR_MIN_LEVEL - user['level']} уровней.\n"
            "Обычное фото можно ставить без ограничений 🖼")
        return
    dest = os.path.join(IMG_DIR, f"avatar_{uid}.gif" if is_gif else f"avatar_{uid}.jpg")
    old = os.path.join(IMG_DIR, f"avatar_{uid}.jpg" if is_gif else f"avatar_{uid}.gif")
    if os.path.exists(old):
        try:
            os.remove(old)
        except OSError:
            pass
    try:
        tgfile = await bot.get_file(file_id)
        try:
            await bot.download_file(tgfile.file_path, dest)
        except AttributeError:
            await bot.download(tgfile, dest)
    except Exception:
        pass
    try:
        from PIL import Image, ImageDraw, ImageOps
        if is_gif:
            im = Image.open(dest)
            try:
                n_frames = min(im.n_frames, 40)
            except Exception:
                n_frames = 1
            size = min(im.size)
            frames = []
            for i in range(n_frames):
                im.seek(i)
                fr = ImageOps.fit(im.convert("RGBA"), (size, size))
                mask = Image.new("L", (size, size), 0)
                ImageDraw.Draw(mask).ellipse((0, 0, size, size), fill=255)
                fr.putalpha(mask)
                frames.append(fr)
            frames[0].save(dest, save_all=True, append_images=frames[1:], loop=0, disposal=2)
            frames[0].convert("RGB").save(os.path.join(IMG_DIR, f"avatar_{uid}.jpg"))  # jpg-копия для веба
        else:
            img = Image.open(dest).convert("RGBA")
            size = min(img.size)
            img = ImageOps.fit(img, (size, size))
            mask = Image.new("L", (size, size), 0)
            ImageDraw.Draw(mask).ellipse((0, 0, size, size), fill=255)
            img.putalpha(mask)
            img.save(dest, "PNG")
    except Exception:
        pass  # нет Pillow — остаётся квадрат, всё работает
    update_user(uid, avatar_file_id=file_id)  # колонки avatar в базе НЕТ — было падение SQL
    await message.answer("🖼 Ава обновлена! Рамки для неё — в 💎 Кристальном магазине.")
@dp.message(F.text.in_({"🖼 Сменить аву", "Сменить аву"}))
async def avatar_request_btn(message: Message):
    request_avatar_change(message.from_user.id)
    await message.answer("🖼 Пришли фото или GIF — поставлю на аву.")

# =====================================================================
# 11. КНОПКИ В MAIN_KEYBOARD — УЖЕ ВСТАВЛЕНЫ В РАБОЧУЮ КЛАВИАТУРУ
# =====================================================================
# Кнопки Достижений / Кристаллов / Скипов / Кейсов / Арены / Титулов
# уже есть в последнем (рабочем) определении main_keyboard().
# Вручную ничего добавлять не нужно.

# 12. ВЕБ-РОУТЫ ДЛЯ ПАНЕЛИ (ИСПОЛЬЗУЕМ ПЕРЕМЕННУЮ app)
# =====================================================================
def register_patch_routes(app):
    async def _api_ach(request):
        data = await request.json()
        user, token = auth_body(request, data)
        if not user:
            return aio_web.json_response({"ok": False, "error": "Сессия истекла"}, status=403)
        text, ready = ach_summary(user["user_id"])
        cats = []
        for i, (key, emoji, name, *_r) in enumerate(ACH_CATS):
            cnt, claimed = _ach_row(user["user_id"], key)
            unlocked = bisect_right(ACH_TH[i], cnt)
            cats.append({"key": key, "name": f"{emoji} {name}",
                         "unlocked": unlocked, "claimed": claimed, "cnt": cnt})
        return aio_web.json_response({"ok": True, "summary": text, "cats": cats, "ready": ready})

    async def _api_ach_claim(request):
        data = await request.json()
        user, token = auth_body(request, data)
        if not user:
            return aio_web.json_response({"ok": False, "error": "Сессия истекла"}, status=403)
        total, msg = ach_claim_all(user["user_id"])
        u = get_user(user["user_id"])
        return aio_web.json_response({"ok": total is not None, "message": msg,
                                      "balance": u.get("balance", 0)})

    async def _api_crystals(request):
        data = await request.json()
        user, token = auth_body(request, data)
        if not user:
            return aio_web.json_response({"ok": False, "error": "Сессия истекла"}, status=403)
        uid = user["user_id"]
        if data.get("buy"):
            ok, msg = crystals_buy(uid, data["buy"])
            return aio_web.json_response({"ok": ok, "message": msg, "crystals": crystals_get(uid),
                                          "balance": get_user(uid).get("balance", 0)})
        owned, active = frames_get(uid)
        return aio_web.json_response({"ok": True, "crystals": crystals_get(uid),
                                      "items": CRYSTAL_SHOP,
                                      "frames": {"owned": owned, "active": active}})

    async def _api_matcase(request):
        data = await request.json()
        user, token = auth_body(request, data)
        if not user:
            return aio_web.json_response({"ok": False, "error": "Сессия истекла"}, status=403)
        ok, msg = matcase_open(user["user_id"])
        return aio_web.json_response({"ok": ok, "message": msg,
                                      "mins_left": matcase_mins_left(user["user_id"])})

    async def _api_boostcase(request):
        data = await request.json()
        user, token = auth_body(request, data)
        if not user:
            return aio_web.json_response({"ok": False, "error": "Сессия истекла"}, status=403)
        ok, msg = boostcase_open(user["user_id"])
        return aio_web.json_response({"ok": ok, "message": msg,
                                      "mins_left": boostcase_mins_left(user["user_id"])})

    async def _api_stars(request):
        data = await request.json()
        user, token = auth_body(request, data)
        if not user:
            return aio_web.json_response({"ok": False, "error": "Сессия истекла"}, status=403)
        uid = user["user_id"]
        if data.get("upgrade"):
            key = data["upgrade"]
            ch = get_char(key)
            base = ch["bonus"] if ch else 0
            ok, msg = char_star_upgrade(uid, key, base)
            return aio_web.json_response({"ok": ok, "message": msg, "stars": char_stars(uid, key)})
        return aio_web.json_response({"ok": True, "mats": mats_get(uid)})

    async def _api_titles(request):
        data = await request.json()
        user, token = auth_body(request, data)
        if not user:
            return aio_web.json_response({"ok": False, "error": "Сессия истекла"}, status=403)
        uid = user["user_id"]
        if str(data.get("set", "")) != "":
            ok, msg = titles_set_active(uid, int(data["set"]))
            return aio_web.json_response({"ok": ok, "message": msg})
        owned, active = _titles_row(uid)
        return aio_web.json_response({"ok": True,
                                      "titles": [{"i": i, "name": n, "desc": d}
                                                 for i, (n, d, _c) in enumerate(TITLES)],
                                      "owned": owned, "active": active})

    # ВАЖНО: здесь используется твоя переменная app (а не web_app)
    app.router.add_post("/api/ach", _api_ach)
    app.router.add_post("/api/ach_claim", _api_ach_claim)
    app.router.add_post("/api/crystals", _api_crystals)
    app.router.add_post("/api/matcase", _api_matcase)
    app.router.add_post("/api/boostcase", _api_boostcase)
    app.router.add_post("/api/stars", _api_stars)
    app.router.add_post("/api/titles", _api_titles)

# Роуты патча регистрируются внутри run_web() (register_patch_routes(app)),
# потому что переменная app создаётся локально в run_web(), а не на уровне модуля.

if __name__ == "__main__":
    asyncio.run(main()) 
