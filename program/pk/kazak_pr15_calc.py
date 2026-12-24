# Файл расчёта: ставки, фраза результата, история, журнал

import logging
from datetime import datetime
from pathlib import Path

DEFAULT_RATE = 80  # значение по умолчанию, если справочника нет


def _base_name():
    stem = Path(__file__).stem
    for suffix in ("_calc", "_расчёт", "_модуль"):
        if stem.endswith(suffix):
            return stem[:-len(suffix)]
    return stem


BASE_DIR = Path(__file__).resolve().parent
BASE_NAME = _base_name()

HISTORY_FILE = BASE_DIR / f"{BASE_NAME}_история.txt"
LOG_FILE = BASE_DIR / f"{BASE_NAME}_журнал.txt"
RATES_FILE = BASE_DIR / f"{BASE_NAME}_ставки.txt"


def ensure_rates_file():
    """Создать файл ставок при запуске, если его нет."""
    if not RATES_FILE.exists():
        RATES_FILE.write_text("Сутки палеты=80\n", encoding="utf-8")


def load_rates():
    """Прочитать справочник ставок. Если ключа нет — добавить 80."""
    ensure_rates_file()
    rates = {}
    try:
        text = RATES_FILE.read_text(encoding="utf-8")
    except FileNotFoundError:
        text = ""

    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if "=" in line:
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip()
            try:
                rates[key] = float(value) if "." in value else int(value)
            except ValueError:
                pass

    if "Сутки палеты" not in rates:
        rates["Сутки палеты"] = DEFAULT_RATE
        try:
            with open(RATES_FILE, "a", encoding="utf-8") as f:
                f.write("Сутки палеты=80\n")
        except Exception:
            pass

    return rates


def get_rate():
    """Цена суток одной палеты из справочника."""
    return load_rates().get("Сутки палеты", DEFAULT_RATE)


# Журнал
logger = logging.getLogger("container14_calc")
logger.setLevel(logging.INFO)
logger.propagate = False

for h in list(logger.handlers):
    logger.removeHandler(h)
    h.close()

handler = logging.FileHandler(LOG_FILE, mode="a", encoding="utf-8", delay=False)
handler.setFormatter(logging.Formatter("[%(levelname)s] %(message)s"))
logger.addHandler(handler)

history_lines = []


def load_history():
    """Прочитать историю из файла при запуске."""
    history_lines.clear()
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            for line in f:
                line = line.rstrip("\n")
                if line.strip():
                    history_lines.append(line)
    except FileNotFoundError:
        pass


def save_history():
    """Записать историю в файл."""
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        if history_lines:
            f.write("\n".join(history_lines) + "\n")


def get_history():
    """Вернуть копию истории для формы."""
    return list(history_lines)


def inputAccepted(party, pallets_raw, days_raw):
    """Ввод годен? Сотрудник не проверяется."""
    if not party or not pallets_raw or not days_raw:
        return "нет"

    rate = get_rate()
    if rate is None or rate <= 0:
        return "нет"

    try:
        pallets = int(pallets_raw)
        days = int(days_raw)
    except ValueError:
        return "нет"

    if pallets <= 0 or days <= 0:
        return "нет"

    return "да"


def lineTotal(pallets_raw, days_raw):
    """Палеты умножить на сутки и на цену из справочника."""
    rate = get_rate()
    return int(pallets_raw) * int(days_raw) * rate


def add_history(party, pallets_raw, days_raw, phrase, employee):
    """Дописать строку истории и журнала."""
    now = datetime.now().strftime("%H:%M")
    if employee == "":
        line = f"{now}, {party}, {pallets_raw}, {days_raw} — {phrase}"
    else:
        line = f"{now}, {employee}, {party}, {pallets_raw}, {days_raw} — {phrase}"
    history_lines.append(line)
    save_history()
    logger.info(line)


def calculate(party, pallets_raw, days_raw, employee):
    """
    Главная функция расчёта.
    Возвращает фразу для формы. Историю и журнал пишет сама.
    """
    if inputAccepted(party, pallets_raw, days_raw) == "да":
        total = lineTotal(pallets_raw, days_raw)
        phrase = f"Хранение начислено: {total}"
        add_history(party, pallets_raw, days_raw, phrase, employee)
        return phrase

    phrase = "Ввод не принят"
    now = datetime.now().strftime("%H:%M")
    details = ", ".join(v for v in (party, pallets_raw, days_raw) if v)
    logger.error(f"{now}, {details} — Ввод не принят")
    return phrase


def clear_history():
    """Очистить историю и файл истории. Журнал не стирается."""
    history_lines.clear()
    save_history()
    logger.info("История очищена")


# Инициализация при импорте
ensure_rates_file()
load_history()
logger.info("Программа запущена")

def get_transfer_pieces():
    """
    Собрать все строки для передачи на телефон.
    Один кусок — одна запись истории или одна строка журнала.
    """
    pieces = []
    # Сначала записи истории
    for line in history_lines:
        pieces.append(line)
    # Затем строки журнала
    try:
        if LOG_FILE.exists():
            for raw in LOG_FILE.read_text(encoding="utf-8").splitlines():
                if raw.strip():
                    pieces.append(raw)
    except Exception:
        pass
    return pieces