# Файл формы: поля, кнопки, показ истории и передача по QR

import tkinter as tk
import getpass
import kazak_pr15_calc as calc


def readFields():
    """Прочитать поля: Партия, Палеты, Сутки."""
    return (
        party_entry.get().strip(),
        pallets_entry.get().strip(),
        days_entry.get().strip(),
    )


def render_history():
    """Показать историю. (Если строк нет — текст «История пуста»)"""
    history_text.config(state="normal")
    history_text.delete("1.0", tk.END)

    lines = calc.get_history()
    if lines:
        history_text.insert(tk.END, "\n".join(lines))
    else:
        history_text.insert(tk.END, "История пуста")

    history_text.config(state="disabled")


def on_calculate():
    """Кнопка «Рассчитать»: прочитать поля и вызвать файл расчёта."""
    party, pallets_raw, days_raw = readFields()
    employee = employee_entry.get().strip()

    phrase = calc.calculate(party, pallets_raw, days_raw, employee)
    result_var.set(phrase)
    render_history()


def on_clear():
    """Кнопка «Очистить»: очистить историю через файл расчёта."""
    calc.clear_history()
    render_history()


def on_transfer():
    """Кнопка «Передать на телефон»: показать QR-коды по одному."""
    pieces = calc.get_transfer_pieces()
    if not pieces:
        from tkinter import messagebox
        messagebox.showinfo(
            "Передать на телефон",
            "Нет данных для передачи. Сделайте расчёт."
        )
        return
    show_qr_window(pieces)


def show_qr_window(pieces):
    """
    Окно с QR-кодами.
    Последовательность: Начало → Кусок 1 … Кусок N → Конец → снова Начало.
    Код меняется каждые 2 секунды.
    """
    try:
        import qrcode
        from PIL import ImageTk
    except ImportError:
        from tkinter import messagebox
        messagebox.showerror(
            "QR недоступен",
            "Установите библиотеки:\n"
            "  pip install qrcode pillow"
        )
        return

    total = len(pieces)

    # Собираем последовательность: (подпись под кодом, содержимое QR)
    sequence = [("Начало", f"START;{total}")]
    for i, text in enumerate(pieces, 1):
        sequence.append((f"Кусок {i} из {total}", f"PIECE;{i};{text}"))
    sequence.append(("Конец", "END"))

    win = tk.Toplevel(root)
    win.title("Передать на телефон")
    win.resizable(False, False)

    qr_label = tk.Label(win)
    qr_label.pack(padx=16, pady=(16, 8))

    caption_label = tk.Label(win, text="", font=("Arial", 14, "bold"))
    caption_label.pack(padx=16, pady=(0, 8))

    stop_btn = tk.Button(win, text="Остановить", command=win.destroy)
    stop_btn.pack(padx=16, pady=(0, 16))

    state = {"idx": 0, "photo": None, "after_id": None}

    def render_current():
        caption_text, content = sequence[state["idx"]]
        try:
            qr = qrcode.QRCode(
                version=None,
                error_correction=qrcode.constants.ERROR_CORRECT_M,
                box_size=8,
                border=4,
            )
            qr.add_data(content)
            qr.make(fit=True)
            img = qr.make_image(fill_color="black", back_color="white")
            photo = ImageTk.PhotoImage(img)
            state["photo"] = photo
            qr_label.config(image=photo, text="")
        except Exception as e:
            qr_label.config(image="", text=f"Ошибка QR: {e}")

        caption_label.config(text=caption_text)
        state["idx"] = (state["idx"] + 1) % len(sequence)
        state["after_id"] = win.after(2000, render_current)

    def on_close():
        if state["after_id"] is not None:
            try:
                win.after_cancel(state["after_id"])
            except Exception:
                pass
        win.destroy()

    win.protocol("WM_DELETE_WINDOW", on_close)

    render_current()


root = tk.Tk()
root.title("Хранение начислено")

tk.Label(root, text="Партия").grid(row=0, column=0, sticky="w", padx=8, pady=4)
party_entry = tk.Entry(root, width=20)
party_entry.grid(row=0, column=1, padx=8, pady=4)

tk.Label(root, text="Палеты").grid(row=1, column=0, sticky="w", padx=8, pady=4)
pallets_entry = tk.Entry(root, width=20)
pallets_entry.grid(row=1, column=1, padx=8, pady=4)

tk.Label(root, text="Сутки").grid(row=2, column=0, sticky="w", padx=8, pady=4)
days_entry = tk.Entry(root, width=20)
days_entry.grid(row=2, column=1, padx=8, pady=4)

tk.Label(root, text="Сотрудник").grid(row=3, column=0, sticky="w", padx=8, pady=4)
employee_entry = tk.Entry(root, width=20)
employee_entry.grid(row=3, column=1, padx=8, pady=4)

try:
    current_user = getpass.getuser()
except Exception:
    current_user = ""
if current_user:
    employee_entry.insert(0, current_user)

result_var = tk.StringVar(value="")

button_frame = tk.Frame(root)
button_frame.grid(row=4, column=0, columnspan=2, pady=8)

tk.Button(button_frame, text="Рассчитать", command=on_calculate).pack(side="left", padx=4)
tk.Button(button_frame, text="Очистить", command=on_clear).pack(side="left", padx=4)

tk.Button(root, text="Передать на телефон", command=on_transfer).grid(
    row=5, column=0, columnspan=2, padx=8, pady=(0, 4), sticky="ew"
)

tk.Label(root, textvariable=result_var).grid(
    row=6, column=0, columnspan=2, padx=8, pady=4
)

tk.Label(root, text="История").grid(row=7, column=0, sticky="w", padx=8, pady=(8, 0))

history_text = tk.Text(root, height=6, width=60, state="disabled")
history_text.grid(row=8, column=0, columnspan=2, padx=8, pady=4)

render_history()
root.mainloop()